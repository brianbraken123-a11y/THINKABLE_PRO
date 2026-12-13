set -eu
ffmpeg -y -v error -i output/raw.mp4 -i public/audio/pulse.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart output/final.mp4
ffmpeg -v error -xerror -i output/final.mp4 -f null -
ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,duration,nb_frames,sample_rate,channels:format=size,duration -of json output/final.mp4 >output/probe.json
mv output/final.mp4 output/demo.mp4
sha256sum output/demo.mp4 >output/decode.txt
