import os
"""Optional online speech synthesis. Only run with consent to send the script."""
import argparse, asyncio, json, pathlib, subprocess
parser=argparse.ArgumentParser()
parser.add_argument("props",type=pathlib.Path)
parser.add_argument("--send-script-to-microsoft",action="store_true",required=True)
parser.add_argument("--voice",choices=["id-ID-GadisNeural","id-ID-ArdiNeural"],default="id-ID-GadisNeural")
args=parser.parse_args()
import edge_tts
data=json.loads(args.props.read_text())
path=pathlib.Path("public/audio")/(args.props.stem+"-voice.mp3")
async def run():
    words=[]
    talk=edge_tts.Communicate(data["script"],args.voice,rate="+9%" if "Ardi" in args.voice else "+7%",proxy=os.getenv("HTTPS_PROXY") or None,boundary="WordBoundary")
    with path.open("xb") as out:
        async for part in talk.stream():
            if part["type"]=="audio":out.write(part["data"])
            if part["type"]=="WordBoundary":
                start=part["offset"]/10000
                words.append(dict(text=part["text"],startMs=start,endMs=start+part["duration"]/10000,timestampMs=None,confidence=None))
    length=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(path)]))
    if length>35 or not words:raise ValueError("Cek durasi dan waktu subtitle sebelum render")
    wav=path.with_suffix(".wav")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(path),"-af","highpass=f=65,loudnorm=I=-17:TP=-2:LRA=8","-ar","48000",str(wav)],check=True)
    data.update(voice=str(wav.relative_to("public")),captions=words,seconds=max(20,min(35,max(data.get("seconds",25),int(length)+2))))
    args.props.with_suffix(".vo.json").write_text(json.dumps(data,ensure_ascii=False))
    from sync import sync
    sync(args.props.with_suffix(".vo.json"))
asyncio.run(run())
