import numpy as np
from wardrobe import blend
from process import composite, backdrop

image = np.full((1920,1080,3), 148, np.uint8)
alpha = np.ones(image.shape[:2], np.float32)
mask = np.zeros_like(alpha, np.uint8)
mask[800:1350,200:800] = 255
alpha[915:1015,300:650] = 0
candidate = np.zeros_like(image)
out = blend(image, candidate, mask, alpha)
assert np.array_equal(out[mask==0],image[mask==0])
assert np.array_equal(out[alpha==0],image[alpha==0])
assert not out[1120,500].any()
for bg in [None,backdrop()]:
    rendered = composite(image, alpha, bg)
    assert np.array_equal(rendered[alpha==1],image[alpha==1])
try:
    blend(image,candidate,mask*0,alpha)
except ValueError:
    print('PASS protected pixels, empty mask, blur and studio')
else:
    raise AssertionError('Missing failure for invalid mask')
