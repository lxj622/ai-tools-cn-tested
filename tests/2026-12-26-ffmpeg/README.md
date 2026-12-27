# FFmpeg 压缩视频实测脚本

对应博文：[FFmpeg 免费压缩视频实测：5MB 压到 1MB，CRF 和 preset 怎么选](https://laoliushice.blogspot.com/2026/12/ffmpeg-video-compress-test.html)

## 用途
用同一段 10 秒 720p 测试视频（Big Buck Bunny，CC BY 3.0，Blender Foundation），比较不同 CRF、preset、H.264 / H.265 和降分辨率对文件大小、耗时和画质分数（SSIM、PSNR）的影响。

## 环境
- ARM Linux 云主机，2 核 CPU，无显卡
- FFmpeg 7.1.6（Debian 打包），x264 0.164，x265 4.1

## 怎么运行
1. 从官方渠道安装 FFmpeg：https://ffmpeg.org/download.html
2. 把测试视频命名为 `bbb.mp4`，和 `t.sh` 放在同一个文件夹。
3. 运行：`bash t.sh`
4. 结果打印在屏幕上，压缩后的文件在 `out/` 文件夹里。

`results.txt` 是实测时的原始输出（size 单位字节，time 单位毫秒）。不同电脑耗时会不同。

由作者与 AI 一起实测整理。仅为信息分享，请遵守所在地法律法规与各网站服务条款。
