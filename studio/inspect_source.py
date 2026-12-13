"""Extract a private contact sheet for uniform and identity checks by the skill."""
import sys
from pathlib import Path
import uuid
import cv2 as cv
import numpy as np
from process import gpu, session, garment, probe

source = Path(sys.argv[1])
print('Free GPU memory MiB:', gpu())
print([(s['codec_type'], s.get('duration'), s.get('start_time')) for s in probe(source)])
net = session('model_quantized.onnx')
cap = cv.VideoCapture(str(source))
n = int(cap.get(cv.CAP_PROP_FRAME_COUNT))
tiles = []
for fraction in [.03,.25,.5,.75,.96]:
    cap.set(cv.CAP_PROP_POS_FRAMES, max(0, int(n*fraction)))
    ok, image = cap.read()
    if not ok:
        continue
    h, w = image.shape[:2]
    image = cv.resize(image, (360, max(1,round(360*h/w))))
    mask = garment(net, image)
    marked = image.copy()
    marked[mask>245] = marked[mask>245]*.6 + np.array([90,85,4])
    tiles.append(np.vstack([image, marked]))
cap.release()
if not tiles:
    raise ValueError('No readable video frames')
dest = Path('input')/('inspect-'+uuid.uuid4().hex[:10]+'.jpg')
if not cv.imwrite(str(dest), np.hstack(tiles)):
    raise OSError(dest)
print(dest)
