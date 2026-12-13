"""Offline transcript, edit decisions, audiovisual conform and delivery copy."""
import argparse
from collections import Counter
import json
import re
import uuid
from pathlib import Path
import numpy as np
from process import captions, ff, probe, run


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2))


def norm(text):
    return ' '.join(re.findall(r'\w+', text.casefold()))


def analyze(words):
    flags = []
    tokens = [norm(w['text']) for w in words]
    for i, (word, token) in enumerate(zip(words, tokens)):
        if token in {'eee','ee','eh','emm','em','hmm','anu','umm','uh'}:
            flags.append(['filler?',i,i])
        if token in {'maksudku','maksudnya','ralat','maaf','koreksi'}:
            flags.append(['self-correction?',max(0,i-6),i])
        if i and word['start']-words[i-1]['end']>.85:
            flags.append(['pause',i-1,i])
        for size in range(min(6,i,len(words)-i),0,-1):
            if tokens[i-size:i] == tokens[i:i+size]:
                flags.append(['repeat or emphasis?',i-size,i+size-1])
                break
    return flags


def scan(source):
    job=Path('input')/('edit-'+uuid.uuid4().hex[:10])
    job.mkdir(mode=0o700)
    # Normalize both streams on one timeline. Never feed untrusted subtitles to a shell.
    streams=probe(source)
    video,audio=[next(s for s in streams if s['codec_type']==k) for k in ('video','audio')]
    offset=float(audio.get('start_time',0))-float(video.get('start_time',0))
    delay=f'adelay={round(offset*1000)}:all=1' if offset>=0 else f'atrim=start={-offset}'
    ff('-i',source,'-map','0:v:0','-map','0:a:0','-vf','setpts=PTS-STARTPTS,fps=30',
       '-af',delay+',asetpts=PTS-STARTPTS,aresample=48000,apad','-shortest',
       '-c:v','libx264','-preset','veryfast','-crf',14,'-c:a','pcm_s16le',job/'normalized.mkv')
    ff('-i',job/'normalized.mkv','-vn','-ar',16000,'-ac',1,job/'speech.wav')
    words=captions(job/'speech.wav',None)
    save(job/'transcript.json',words)
    save(job/'review.json',dict(words=words,flags=analyze(words),keep=[],assets=[],
                               editorial_notes=[],music=True,zoom=True))
    print(job, len(words),'words')


def timeline(words, keep, audio, duration):
    if not words:
        raise ValueError('No speech detected. Review audio and transcript.')
    if not keep:
        keep=[[0,len(words)-1]]
    used=set()
    spans=[]
    for first,last in keep:
        if not 0<=first<=last<len(words) or used.intersection(range(first,last+1)):
            raise ValueError('Invalid or repeated source range')
        used.update(range(first,last+1))
        left=words[first-1]['end'] if first else 0
        right=words[last+1]['start'] if last+1<len(words) else duration
        start=max(0,words[first]['start']-.18,(left+words[first]['start'])/2)
        end=min(duration,words[last]['end']+.22,(right+words[last]['end'])/2)
        if first==0 and (start<.9 or np.max(np.abs(audio[:int(start*16000)]),initial=0)>.012): start=0
        if last==len(words)-1: end=duration
        a=first
        for i in range(first,last):
            x,y=words[i]['end'],words[i+1]['start']
            if y-x<.9:
                continue
            samples=audio[int((x+.18)*16000):int((y-.18)*16000)]
            if len(samples) and np.max(np.abs(samples))<.012:
                spans.append((a,i,start,x+.18))
                start,a=y-.18,i+1
        spans.append((a,last,start,end))
    edits=[]
    out=[]
    cursor=0
    for first,last,start,end in spans:
        lo,hi=round(start*30),round(end*30)
        if hi-lo<3:
            raise ValueError('Cut too short')
        edits.append(dict(first=first,last=last,start=lo,end=hi,at=cursor))
        for j in range(first,last+1):
            w=words[j]
            if not lo/30-.04<=w['start']<w['end']<=hi/30+.04:
                raise ValueError(f'Check word boundary {j}')
            out.append(dict(text=w['text'],source_index=j,start=(cursor+max(0,w['start']*30-lo))/30,
                            end=(cursor+min(hi-lo,w['end']*30-lo))/30))
        cursor+=hi-lo
    return edits,out


def placements(words, assets, duration):
    shots=[]
    for asset in assets:
        file=Path(asset['file']).resolve(strict=True)
        if file.suffix.lower() not in {'.png','.webp','.jpg','.jpeg','.mp4','.mov'}:
            raise ValueError('Unsupported B-roll')
        for w in words:
            if norm(w['text']) not in {norm(t) for t in asset['keywords']}:
                continue
            start=max(0,round(w['start']*30)-6)
            length=min(66,duration-start-3)
            if file.suffix.lower() in {'.mp4','.mov'}:
                v=next(s for s in probe(file) if s['codec_type']=='video')
                length=min(length,int(float(v.get('duration',0))*30))
            if length>=20 and all(abs(start-s['at'])>=150 for s in shots):
                shots.append(dict(file=str(file),at=start,length=length,keyword=w['text']))
                break
    return sorted(shots,key=lambda s:s['at'])


def social(words):
    # Extractive defaults only. The skill reviews these against the complete transcript.
    text=' '.join(w['text'] for w in words)
    sentences=re.split(r'(?<=[.!?])\s+',text)
    tags=Counter(t for t in norm(text).split() if len(t)>4 and t not in
                 {'untuk','dengan','karena','kalau','tetapi','adalah','sudah','tidak','sangat'})
    topical=' '.join('#'+k for k,_ in tags.most_common(3))
    title=sentences[0]
    if len(title)>85:
        title=title[:84].rsplit(' ',1)[0]+'…'
    return {name:dict(title=title,caption=' '.join(sentences[:limit]),
                      hashtags=(topical+' '+tag).strip())
            for name,limit,tag in [('TikTok',1,'#TikTokIndonesia'),('Reels',3,'#ReelsIndonesia'),
                                   ('YouTube Shorts',2,'#Shorts')]}


def conform(job):
    import wave
    plan=json.loads((job/'review.json').read_text())
    raw=json.loads((job/'transcript.json').read_text())
    if (plan['words']!=raw or plan['keep']) and not plan['editorial_notes']:
        raise ValueError('Record the source and rationale for changes in editorial_notes')
    if any(w['end']<=w['start'] or w['start']<0 or not w['text'].strip()
           for w in plan['words']):
        raise ValueError('Review empty words or invalid timings')
    if any(b['start']<a['end']-.04 for a,b in zip(plan['words'],plan['words'][1:])):
        raise ValueError('Overlapping transcript words')
    with wave.open(str(job/'speech.wav')) as wav:
        audio=np.frombuffer(wav.readframes(wav.getnframes()),'<i2').astype('float32')/32768
    edits,words=timeline(plan['words'],plan['keep'],audio,len(audio)/16000)
    filters=[]
    for i,e in enumerate(edits):
        a,b=e['start'],e['end']
        filters += [f'[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}]',
                    f'[0:a]atrim=start_sample={a*1600}:end_sample={b*1600},asetpts=PTS-STARTPTS,'
                    f'afade=t=in:d=0.004,afade=t=out:st={(b-a)/30-.004}:d=0.004[a{i}]']
    filters.append(''.join(f'[v{i}][a{i}]' for i in range(len(edits)))+
                   f'concat=n={len(edits)}:v=1:a=1[v][a]')
    (job/'graph.txt').write_text(';'.join(filters))
    ff('-i',job/'normalized.mkv','-filter_complex_script',job/'graph.txt',
       '-map','[v]','-map','[a]','-c:v','libx264','-crf',14,'-preset','veryfast',
       '-c:a','pcm_s16le',job/'cut.mkv')
    n=sum(e['end']-e['start'] for e in edits)
    import cv2
    cap=cv2.VideoCapture(str(job/'cut.mkv'))
    measured=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cap.release()
    if abs(measured-n)>1 or words[-1]['end']>n/30+.001:
        raise ValueError('Conform duration mismatch')
    save(job/'words.json',words)
    save(job/'design.json',dict(edits=edits,shots=placements(words,plan['assets'],n),
                                music=plan['music'],zoom=plan['zoom']))
    save(job/'social.json',social(words))
    print(job,n,'frames',len(edits),'spans')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('step',choices=['scan','conform','preview','final'])
    parser.add_argument('path',type=Path)
    args,extra=parser.parse_known_args()
    job=args.path
    if args.step=='scan':
        scan(job)
    elif args.step=='conform':
        conform(job)
    else:
        if ('--preview-ok' in extra)!=(args.step=='final'):
            parser.error('Use --preview-ok REPORT only with final')
        import sys
        run(sys.executable,'studio/process.py',job/'cut.mkv','--words',job/'words.json',
            '--design',job/'design.json',*extra)
