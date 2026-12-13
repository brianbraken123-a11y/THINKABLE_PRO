"""Local portrait pipeline. Run from the repository root."""
import argparse, json, os, shutil, subprocess as sp, tempfile, uuid
from pathlib import Path
import cv2 as cv
import numpy as np
import onnxruntime as ort

MODELS = Path('.models/studio')
cv.setNumThreads(2)


def run(*cmd):
    sp.run(list(map(str, cmd)), check=True)


def ff(*args):
    run('ffmpeg', '-nostdin', '-v', 'error', '-xerror', '-y', *args)


def probe(path):
    return json.loads(sp.check_output(['ffprobe', '-v', 'error', '-show_streams',
                                       '-of', 'json', str(path)]))['streams']


def session(name):
    opt = ort.SessionOptions()
    opt.intra_op_num_threads = 2
    return ort.InferenceSession(str(MODELS / name), opt, providers=['CPUExecutionProvider'])


def gpu():
    if not shutil.which('nvidia-smi'):
        return 0
    try:
        return int(sp.check_output(['nvidia-smi', '--query-gpu=memory.free',
                                    '--format=csv,noheader,nounits'], text=True).splitlines()[0])
    except (sp.CalledProcessError, ValueError, IndexError):
        return 0


class Matte:
    def __init__(self):
        self.net = session('rvm.onnx')
        self.state = [np.zeros((1, 1, 1, 1), np.float32)] * 4

    def __call__(self, frame):
        x = cv.dnn.blobFromImage(frame, 1/255, (360, 640), swapRB=True)
        inputs = [x, *self.state, np.array([0.5], np.float32)]
        _, alpha, *self.state = self.net.run(None, dict(zip(
            ['src', 'r1i', 'r2i', 'r3i', 'r4i', 'downsample_ratio'], inputs)))
        return cv.resize(alpha[0, 0], frame.shape[1::-1]).clip(0, 1)


def garment(net, frame):
    x = cv.resize(frame, (512, 512))[:, :, ::-1] / 255.
    x = (x - [.485, .456, .406]) / [.229, .224, .225]
    logits = net.run(None, {'pixel_values': x.transpose(2, 0, 1)[None].astype('float32')})[0][0]
    # Exclude face, hair, arms and other labels. Require a confident upper garment.
    p = np.exp(logits - logits.max(axis=0))
    m = (p[4] / p.sum(axis=0) > .78).astype('uint8') * 255
    return cv.erode(cv.resize(m, frame.shape[1::-1]), np.ones((13, 13), np.uint8))


def backdrop():
    # Defocused acoustic wood panels, shelf and warm practical light.
    y, x = np.mgrid[:960, :540]
    glow = np.exp(-((x-455)**2+(y-312)**2)/33000)
    fill = np.exp(-((x-35)**2+(y-420)**2)/90000)
    b = np.full((960, 540, 3), [24., 19., 18.])
    b += glow[..., None]*[41, 94, 151] + fill[..., None]*[85, 48, 15]
    b[:, :200] *= (.54+.46*((x[:, :200] % 15)>4))[..., None]
    for h in [395, 660]:
        cv.rectangle(b, (340, h), (539, h+15), (12, 15, 23), -1)
    cv.line(b, (455, 314), (455, 395), (46, 60, 88), 5)
    cv.ellipse(b, (455, 312), (39, 31), 0, 180, 360, (160, 220, 255), -1)
    return cv.resize(cv.GaussianBlur(b, (0, 0), 10), (1080, 1920)).astype('uint8')


def composite(frame, alpha, studio):
    # Normalized convolution prevents foreground colors bleeding into the blur.
    small = cv.resize(frame, (270, 480)).astype('float32')
    if studio is None:
        weight = (1-cv.resize(alpha, (270, 480)))**2 + .0001
        small = cv.GaussianBlur(small*weight[..., None], (0, 0), 6)
        small /= cv.GaussianBlur(weight, (0, 0), 6)[..., None]
        studio = cv.resize(small, (1080, 1920))
    graded = np.clip(studio * np.array([1.03, .975, .95], np.float32) - 3, 0, 255)
    a = np.clip((alpha-.02)/.86, 0, 1)[..., None]
    return np.rint(frame*a + graded*(1-a)).astype('uint8')


def frames(path):
    cap = cv.VideoCapture(str(path))
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            yield frame
    finally:
        cap.release()


def prepare(src, work, seconds):
    streams = probe(src)
    v, a = [next(s for s in streams if s['codec_type'] == kind) for kind in ('video','audio')]
    offset = float(a.get('start_time', 0)) - float(v.get('start_time', 0))
    # Keep the full field of view on wide footage, padding with a blurred copy.
    graph = ('[0:v:0]setpts=PTS-STARTPTS,fps=30,split=2[fg][bg];'
             '[bg]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,'
             'gblur=sigma=14,scale=1080:1920,setsar=1[b];'
             '[fg]scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2,setsar=1[f];'
             '[b][f]overlay=(W-w)/2:(H-h)/2,format=yuv420p[out]')
    limit = ['-t', seconds] if seconds else []
    ff('-i', src, '-filter_complex', graph, '-map', '[out]', *limit, '-an',
       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', 15, work/'source.mp4')
    n = int(probe(work/'source.mp4')[0]['nb_frames'])
    delay = f'adelay={round(offset*1000)}:all=1' if offset >= 0 else f'atrim=start={-offset}'
    ff('-i', src, '-map', '0:a:0', '-af', delay+',aresample=48000,asetpts=PTS-STARTPTS,highpass=f=65,'
       'afftdn=nr=7:nf=-42:tn=1,equalizer=f=3100:t=q:w=1:g=1.3,alimiter=limit=0.94:level=0:latency=1,atrim=start_sample=1200,asetpts=PTS-STARTPTS,apad',
       '-t', n/30, '-ar', '48000', work/'voice.wav')
    return n


def captions(wav, provided):
    if provided:
        words = json.loads(provided.read_text())
    else:
        from faster_whisper import WhisperModel
        model = WhisperModel(str(MODELS/'tiny'), device='cpu', compute_type='int8', cpu_threads=2)
        pcm = sp.check_output(['ffmpeg','-v','error','-i',str(wav),'-ar','16000','-ac','1','-f','f32le','-'])
        segments, _ = model.transcribe(np.frombuffer(pcm, dtype=np.float32).copy(), word_timestamps=True, condition_on_previous_text=False,
                                       language='id', beam_size=3)
        words = [dict(start=w.start, end=w.end, text=w.word.strip()) for s in segments for w in s.words]
    group = chars = count = 0
    last = 0
    for w in words:
        if w['start'] < last-.05 or w['end'] < w['start']:
            raise ValueError('Timestamps out of order')
        if count >= 4 or chars+len(w['text']) > 23 or w['start']-last > .45:
            group, chars, count = group+1, 0, 0
        w['group'] = group
        count += 1
        chars += len(w['text'])+1
        last = w['end']
    return words


def render(args, work, n, words, mode, edits):
    (work/'media').mkdir(exist_ok=True)
    target = work/'media/processed.mp4'
    writer = sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24',
                       '-s','1080x1920','-r','30','-i','pipe:0','-c:v','libx264','-preset','veryfast',
                       '-pix_fmt','yuv420p','-crf','15',str(target)], stdin=sp.PIPE)
    matte = Matte()
    bg = backdrop() if mode == 'studio' else None
    prev = None
    try:
        for i, frame in enumerate(frames(work/'source.mp4')):
            alpha = matte(frame)
            area = float(alpha.mean())
            if area < .015 or (prev is not None and abs(area-prev) > .28):
                raise ValueError(f'Unstable matte at frame {i}. Review source before continuing.')
            prev = area
            if edits:
                frame = edits(i, frame, alpha)
            writer.stdin.write(composite(frame, alpha, bg).tobytes())
    finally:
        writer.stdin.close()
        writer.wait()
    if writer.returncode or int(probe(target)[0]['nb_frames']) != n:
        raise RuntimeError('Incomplete foreground pass')
    props = dict(file=target.name, words=words, frames=n, title=args.title)
    mix=work/'voice.wav'
    if args.design:
        design=json.loads(args.design.read_text())
        props['zoom']=design['zoom']
        props['cuts']=[e['at'] for e in design['edits']]
        props['shots']=[]
        for i,shot in enumerate(design['shots']):
            if shot['at']>=n:
                continue
            src=Path(shot['file'])
            name=f'insert-{i}'+src.suffix.lower()
            shutil.copyfile(src,work/'media'/name)
            props['shots'].append(dict(shot,file=name))
        if design['music']:
            from mix import score
            score(work/'bed.wav',design,words,n)
            mix=work/'mix.wav'
            ff('-i',work/'voice.wav','-i',work/'bed.wav','-filter_complex',
               'amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=0:latency=1',mix)

    propsfile = work/'props.json'
    propsfile.write_text(json.dumps(props))
    run('node_modules/.bin/remotion', 'render', 'studio/index.jsx', 'TalkingHead', work/'visual.mp4',
        '--props='+str(propsfile), '--public-dir='+str(work/'media'), '--muted', '--concurrency=2')
    ff('-i', work/'visual.mp4', '-i', mix, '-map','0:v','-map','1:a',
       '-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart', work/'final.mp4')
    v,a = probe(work/'final.mp4')[:2]
    if (v['width'],v['height'],int(v['nb_frames'])) != (1080,1920,n) or abs(float(a['duration'])-n/30)>.05:
        raise ValueError('Invalid video length or audio drift')
    ff('-i',work/'final.mp4','-f','null','-')
    return work/'final.mp4'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('source',type=Path)
    parser.add_argument('--background',choices=['blur','studio'],default='blur')
    parser.add_argument('--uniform',action='store_true')
    parser.add_argument('--title',default='')
    parser.add_argument('--words',type=Path)
    parser.add_argument('--design',type=Path)
    parser.add_argument('--preview-ok',type=Path)
    args=parser.parse_args()
    mem=gpu()
    print('CUDA free MiB',mem,flush=True)
    info=args.source.stat()
    identity=[str(args.source.resolve()),info.st_size,info.st_mtime_ns,args.background,args.uniform,args.title]
    if args.design:
        import hashlib
        identity.append(hashlib.sha256(args.design.read_bytes()+args.words.read_bytes()).hexdigest())
    if args.preview_ok:
        prior=json.loads(args.preview_ok.read_text())
        if prior['source']!=identity or not args.preview_ok.with_suffix('.mp4').is_file():
            raise ValueError('Preview does not match this job')
    out=Path('output')/('talk-'+uuid.uuid4().hex[:10]+('-final' if args.preview_ok else '-preview'))
    with tempfile.TemporaryDirectory(dir='input') as tmp:
        work=Path(tmp)
        n=prepare(args.source,work,None if args.preview_ok else 4)
        words=captions(work/'voice.wav',args.words)
        words=[dict(w,end=min(n/30,w['end'])) for w in words if w['start']<n/30]
        mode=args.background
        edits=None
        reason=None
        net=session('model_quantized.onnx')
        sample=next(frames(work/'source.mp4'))
        area=round(float(garment(net,sample).mean()/255),4)
        if args.uniform:
            try:
                if args.preview_ok and not prior['inpainted']:
                    raise RuntimeError('Preview used original clothing')
                if mem<16000:
                    raise RuntimeError('Insufficient CUDA memory')
                from wardrobe import inpaint
                edits=inpaint(frames(work/'source.mp4'),lambda f:garment(net,f),work,n)
            except Exception as e:
                reason=str(e)[:250]
                mode='blur'
        try:
            result=render(args,work,n,words,mode,edits)
        except Exception as e:
            if not edits:
                raise
            edits,mode,reason=None,'blur',str(e)[:250]
            result=render(args,work,n,words,mode,None)
        from check_audio import check
        offsets = check(args.source, result)
        report=dict(source=identity,audio_lag_ms_and_similarity=offsets,frames=n,background=mode,inpainted=bool(edits),fallback=reason,
                    upper_clothes_fraction=area,words=words)
        shutil.move(result,out.with_suffix('.mp4'))
        out.with_suffix('.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
        print(out,mode,reason,len(words),'words',flush=True)


if __name__=='__main__':
    main()
