"""Fail QC if the expected voice is missing, shifted, or truncated in the MP4."""
import json, sys, subprocess
import numpy as np
from pathlib import Path
props=json.loads(Path(sys.argv[1]).read_text())
movie=sys.argv[2]
meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',movie]))
v=next(s for s in meta['streams'] if s['codec_type']=='video')
a=next(s for s in meta['streams'] if s['codec_type']=='audio')
assert (v['width'],v['height'],v['codec_name'],v['r_frame_rate'],a['codec_name'])==(1080,1920,'h264','30/1','aac')
assert int(v['nb_frames'])==30*props['seconds']
assert abs(float(a['duration'])-float(v['duration']))<.055
def pcm(file):
    return np.frombuffer(subprocess.check_output(['ffmpeg','-xerror','-v','error','-i',file,'-ac','1','-ar','8000','-f','f32le','-']),dtype='<f4')
x=pcm('public/'+props['voice'])
y=pcm(movie)
words=props['captions']
assert len(words)>0 and words[-1]['endMs']<=len(x)/8+120
assert all(0<=w['startMs']<w['endMs'] for w in words)
assert all(i['startMs']<j['startMs'] for i,j in zip(words,words[1:]))
assert np.sqrt(np.mean(x*x))>.005
# Normalized cross-correlation over three independent regions, +/- 200 ms.
for lo,hi in zip(np.linspace(0,len(x),4,dtype=int)[:-1],np.linspace(0,len(x),4,dtype=int)[1:]):
    src=x[lo:hi]
    mix=np.pad(y,1600)[lo:hi+3200]
    size=1<<(len(mix)+len(src)-1).bit_length()
    corr=np.fft.irfft(np.fft.rfft(mix,size)*np.fft.rfft(src[::-1],size),size)[len(src)-1:len(src)+3200]
    k=np.argmax(corr)
    score=corr[k]/(np.linalg.norm(src)*np.linalg.norm(mix[k:k+len(src)]))
    print('Offset ms', (k-1600)/8, 'similarity',round(float(score),3))
    assert abs(k-1600)<=267 and score>.55
print('PASS',len(words),'words',v['duration'],'s',v['nb_frames'],'frames')
