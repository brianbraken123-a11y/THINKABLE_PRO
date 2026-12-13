"""Measure speech in 40 ms windows. Keep word times in the original audio clock."""
import json, pathlib, subprocess, sys
import numpy as np

def sync(path):
    data=json.loads(path.read_text())
    words=data['captions']
    raw=subprocess.check_output(['ffmpeg','-v','error','-i','public/'+data['voice'],'-ar','16000','-ac','1','-f','f32le','-'])
    x=np.frombuffer(raw,dtype='<f4')
    if not words or np.max(abs(x))<.01 or words[-1]['endMs']>len(x)/16+120:
        raise ValueError('Audio kosong atau waktu subtitle tidak sesuai')
    levels=[]; pitches=[]
    for w in words:
        a,b=round(w['startMs']*16),round(w['endMs']*16)
        if b<=a or a<0: raise ValueError('Waktu kata tidak valid')
        seg=x[a:b]
        levels.append(float(np.sqrt(np.mean(seg**2))))
        hz=[]
        for i in range(a,b-639,320):
            s=x[i:i+640]*np.hanning(640)
            corr=np.correlate(s,s,'full')[639:]
            lag=42+np.argmax(corr[42:210])
            if corr[0]>.02 and corr[lag]>.35*corr[0]: hz.append(16000/lag)
        pitches.append(float(np.median(hz)) if hz else 0)
    base=np.median([p for p in pitches if p] or [150])
    group=-1
    for i,w in enumerate(words):
        gap=w['startMs']-words[i-1]['endMs'] if i else 999
        if gap>240 or count>=4 or chars+len(w['text'])>21:
            group+=1; count=chars=0
        count+=1; chars+=len(w['text'])+1
        strength=.52*levels[i]/max(.001,np.percentile(levels,90))+.27*min(1,abs(pitches[i]/base-1)*3 if pitches[i] else 0)+.21*min(1,(w['endMs']-w['startMs'])/420)
        w.update(group=group,hz=round(pitches[i]),stress=round(float(min(1,strength)),3))
    # Prefer phrase starts near the desired editorial beats.
    end=words[-1]['endMs']
    cuts=[0]
    for target in [.13,.42,.7,.91]:
        candidates=[w for i,w in enumerate(words) if i and words[i-1]['group']!=w['group'] and abs(w['startMs']/end-target)<.095]
        best=min(candidates,key=lambda w:abs(w['startMs']/end-target)-.044*w['stress']) if candidates else None
        cuts.append(round(.03*(best['startMs'] if best else end*target)))
    if end>=9000 and min(np.diff(cuts))>=22: data['beats']=cuts
    print(path,len(words),'words',cuts,'median Hz',base,'rms',round(float(np.sqrt(np.mean(x*x))),4))
    path.write_text(json.dumps(data,ensure_ascii=False))
if __name__=='__main__':sync(pathlib.Path(sys.argv[1]))
