#!/bin/bash
mkdir -p out   # 在放测试视频 bbb.mp4 的文件夹里运行
src=bbb.mp4
q(){ # file -> ssim psnr vs src
  ffmpeg -hide_banner -nostats -i "$1" -i $src -lavfi "[0:v]scale=1280:720:flags=bicubic[a];[a][1:v]ssim;" -f null - 2>&1 | grep -o 'All:[0-9.]*' | tail -1
}
psnr(){ ffmpeg -hide_banner -nostats -i "$1" -i $src -lavfi "[0:v]scale=1280:720:flags=bicubic[a];[a][1:v]psnr" -f null - 2>&1 | grep -o 'average:[0-9.]*' | tail -1; }
run(){ # name cmd...
  n=$1; shift; s=$(date +%s%N); "$@" 2> out/$n.err; e=$(date +%s%N)
  f=$(ls out/$n.* | grep -v err | head -1)
  sz=$(stat -c %s $f); printf "%s\tsize=%s\ttime=%sms\t" $n $sz $(( (e-s)/1000000 )); }
echo "source size=$(stat -c %s $src)"
for c in 18 23 28 32; do
 run x264_crf$c ffmpeg -y -i $src -c:v libx264 -preset veryfast -crf $c -pix_fmt yuv420p -movflags +faststart out/x264_crf$c.mp4
 echo "ssim=$(q out/x264_crf$c.mp4) psnr=$(psnr out/x264_crf$c.mp4)"
done
for p in ultrafast veryfast medium slow; do
 run preset_$p ffmpeg -y -i $src -c:v libx264 -preset $p -crf 23 -pix_fmt yuv420p out/preset_$p.mp4
 echo "ssim=$(q out/preset_$p.mp4)"
done
for c in 23 28; do
 run x265_crf$c ffmpeg -y -i $src -c:v libx265 -preset veryfast -crf $c -pix_fmt yuv420p -tag:v hvc1 -x265-params log-level=error out/x265_crf$c.mp4
 echo "ssim=$(q out/x265_crf$c.mp4)"
done
run scale480_crf28 ffmpeg -y -i $src -vf scale=-2:480 -c:v libx264 -preset veryfast -crf 28 -pix_fmt yuv420p out/scale480_crf28.mp4
echo "ssim=$(q out/scale480_crf28.mp4)"
