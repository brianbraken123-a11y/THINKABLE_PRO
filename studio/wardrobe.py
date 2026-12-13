"""Optional Wan video inpainting. Never return any generated background or face."""
from pathlib import Path
from itertools import islice
import cv2 as cv
import numpy as np


def blend(original, proposal, mask, alpha):
    safe = (mask > 245) & (alpha > .98)
    if safe.mean() < .015:
        raise ValueError('Insufficient garment mask')
    # Feather only inward. Leave all non-garment pixels byte-identical.
    w = np.minimum(cv.distanceTransform(safe.astype('uint8'), cv.DIST_L2, 3)/9, 1)
    result = original.copy()
    weight = w[safe, None]
    result[safe] = np.rint(original[safe]*(1-weight)+proposal[safe]*weight)
    return result


def inpaint(stream, segment, work, total):
    import torch
    from PIL import Image
    from diffusers import WanVACEPipeline, UniPCMultistepScheduler
    if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
        raise RuntimeError('CUDA BF16 not available')
    checkpoint = Path('.models/studio/wan')
    if not (checkpoint/'model_index.json').exists():
        raise RuntimeError('Local Wan VACE checkpoint missing')
    pipe = WanVACEPipeline.from_pretrained(str(checkpoint), local_files_only=True, torch_dtype=torch.bfloat16)
    pipe.scheduler = UniPCMultistepScheduler.from_config(pipe.scheduler.config, flow_shift=3.)
    pipe.enable_model_cpu_offload()
    pipe.vae.enable_tiling()
    size = (480, 832)
    index = 0
    anchors = []
    last_level = last_area = None
    while index < total:
        raw = list(islice(stream, 81-len(anchors)))
        if not raw:
            raise RuntimeError('Truncated source')
        masks = [segment(frame) for frame in raw]
        images = anchors + [cv.resize(frame, size) for frame in raw]
        controls = [np.zeros(size[::-1], np.uint8) for _ in anchors]
        controls += [cv.resize(mask, size, interpolation=cv.INTER_NEAREST) for mask in masks]
        padded = max(5, ((len(images)-1+3)//4)*4+1)
        images += [images[-1]]*(padded-len(images))
        controls += [controls[-1]]*(padded-len(controls))
        result = pipe(prompt='Same person wearing a plain matte black cotton crew neck T-shirt, natural fabric folds, stable lighting',
                      negative_prompt='logos, collar, buttons, patches, lettering, badges, patterns, flicker',
                      video=[Image.fromarray(x[:,:,::-1]) for x in images],
                      mask=[Image.fromarray(x).convert('RGB') for x in controls],
                      width=size[0], height=size[1], num_frames=padded, num_inference_steps=30,
                      generator=torch.Generator(device='cpu').manual_seed(723), output_type='np').frames[0]
        history = anchors.copy()
        for mask, image, gen in zip(controls[len(anchors):],images[len(anchors):],
                                    result[len(anchors):len(anchors)+len(raw)],strict=False):
            candidate = (gen[:,:,::-1]*255).clip(0,255).astype('uint8')
            pixels = candidate[mask>245]
            area = len(pixels)/mask.size
            if area < .015:
                raise ValueError('Lost garment')
            level = float(np.median(pixels))
            if level>85 or np.percentile(pixels,90)>135 or (last_level is not None and
                    (abs(level-last_level)>17 or abs(area-last_area)>.10)):
                raise ValueError('Inconsistent black shirt')
            last_level, last_area = level, area
            history.append(np.where((mask>245)[...,None], candidate, image))
            if not cv.imwrite(str(work/f'cloth{index}.png'),candidate):
                raise OSError('Could not cache inpainted frame')
            index += 1
        anchors = history[-5:]
    def apply(i, frame, alpha):
        generated = cv.imread(str(work/f'cloth{i}.png'))
        return blend(frame,cv.resize(generated,frame.shape[1::-1]),segment(frame),alpha)
    return apply
