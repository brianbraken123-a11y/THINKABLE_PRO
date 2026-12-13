"""Synthesize script only. Never forward a reference recording to Edge."""
import os, argparse, asyncio, json, pathlib, subprocess, time
from direction import plan

async def generate(props,voice):
    import edge_tts
    # Include trusted Cloud proxy roots while retaining TLS verification.
    from edge_tts.network import SSL_CTX
    SSL_CTX.load_default_certs()
    data=json.loads(props.read_text())
    wav=pathlib.Path('public/audio')/(props.stem+'-voice.wav')
    if wav.exists():raise FileExistsError('Gunakan ID produksi baru')
    words=[];pcm=bytearray();cues=[]
    for segment in plan(data):
        audio=bytearray();markers=[]
        talk=edge_tts.Communicate(segment['text'],voice,rate=f"{segment['rate']:+d}%",pitch=f"{segment['pitch']:+d}Hz",volume=f"{segment['volume']:+d}%",proxy=os.getenv('HTTPS_PROXY') or None,boundary='WordBoundary')
        async for part in talk.stream():
            if part['type']=='audio':audio.extend(part['data'])
            if part['type']=='WordBoundary':
                start=part['offset']/10000
                markers.append(dict(text=part['text'],startMs=start,endMs=start+part['duration']/10000,timestampMs=None,confidence=None))
        if not markers:raise ValueError('Timestamp tidak tersedia')
        raw=subprocess.check_output(['ffmpeg','-v','error','-i','pipe:0','-ar','24000','-ac','1','-f','s16le','-'],input=audio)
        # Retain consonants after the last word, replace excessive trailing silence.
        offset=len(pcm)/48
        pcm.extend(raw[:int(markers[-1]['endMs']+160)*48])
        pcm.extend(bytes(48*max(0,min(500,segment['pause']))))
        for w in markers:
            w['startMs']+=offset;w['endMs']+=offset
        cues.append(dict(role=segment['role'],frame=round(markers[0]['startMs']*.03)))
        words.extend(markers)
        if len(pcm)>35*48000:raise ValueError('Narasi melebihi 35 detik')
    subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar','24000','-ac','1','-i','pipe:0','-af','highpass=f=65,loudnorm=I=-17:TP=-2:LRA=8','-ar','48000',str(wav)],input=pcm,check=True)
    data.update(voice=str(wav.relative_to('public')),captions=words,cues=cues,seconds=max(20,min(35,max(data.get('seconds',25),int(len(pcm)/48000)+2))))
    out=props.with_suffix('.vo.json')
    out.write_text(json.dumps(data,ensure_ascii=False))
    from sync import sync
    sync(out)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('props',type=pathlib.Path)
    parser.add_argument('--send-script-to-microsoft',action='store_true',required=True)
    parser.add_argument('--voice',choices=['id-ID-GadisNeural','id-ID-ArdiNeural'],default='id-ID-GadisNeural')
    args=parser.parse_args()
    asyncio.run(generate(args.props,args.voice))
