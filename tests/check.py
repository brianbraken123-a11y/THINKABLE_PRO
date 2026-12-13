"""Check the timing contract for either voice, including quiet gaps and phrase grouping."""
import json
from pathlib import Path
import sys
import subprocess
import numpy as np

for name in sys.argv[1:]:
    data=json.loads(Path(name).read_text())
    words=data['captions']
    assert len(words)==len(data['script'].split()), 'Check abbreviations and tokenization'
    assert all(w['text'].casefold().strip('.,?!')==token.casefold().strip('.,?!') for w,token in zip(words,data['script'].split()))
    assert all(0<=w['stress']<=1 and w['startMs']<w['endMs'] for w in words)
    assert len(data['beats'])==5 and min(np.diff(data['beats']))>=22
    assert all(any(round(.03*w['startMs'])==f for w in words) for f in data['beats'][1:])
    assert all(sum(x['group']==w['group'] for x in words)<=4 for w in words)
    pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','public/'+data['voice'],'-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4')
    levels=[np.sqrt(np.mean(pcm[round(16*w['startMs']):round(16*w['endMs'])]**2)) for w in words]
    assert min(levels)>.001 and max(abs(pcm))<1
    print(name, 'PASS',len(words),'words',len(pcm)/16000,'seconds', 'peak dB',round(float(20*np.log10(max(abs(pcm)))),2))
