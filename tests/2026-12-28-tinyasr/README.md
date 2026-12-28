# TinyASR 中文离线语音转文字实测（2026-12-28）

对应博文：https://laoliushice.blogspot.com/2026/12/tinyasr-vs-whisper-chinese-test.html （发布后核对）

## 用途
在同一批 60 句中文朗读录音上，对比 TinyASR（中文包 zh）与 Whisper tiny/base/small（faster-whisper，int8）的字错误率（CER）、速度和峰值内存；另测了加 10dB 白噪声后的 CER，以及 Whisper 加提示词后繁体输出的变化。

## 环境
ARM Linux 云主机（aarch64）、2 核 CPU、7GB 内存、无显卡；Rust 1.101；Python 3.12；faster-whisper 1.2.1、ctranslate2 4.9.5、opencc-python-reimplemented、jiwer、soundfile。
TinyASR 源码：https://github.com/dkaraush/tinyasr （提交 39021c5，2026-12-23），许可证 GPL-3.0-or-later。

## 数据
Google FLEURS 简体中文测试集（CC BY 4.0），随机种子 7 抽 60 句，列表见 cases.json（本仓库不含音频，请自行从 FLEURS 下载 cmn_hans_cn/audio/test.tar.gz 并按 cases.json 的文件名取出，转成 16kHz、16-bit wav）。

## 怎么运行
1. 编译：把 zh_batch.rs 放进 tinyasr 仓库的 examples/ 目录，`cargo build --release --example zh_batch`；把 models/zh.tzf.gz 与 silero_vad.onnx.gz 解压到 m/ 目录。
2. `bash run_tinyasr.sh` 跑 TinyASR（输出到 out/）。
3. `python3 run_whisper.py tiny|base|small` 跑 Whisper（输出到 out/）；`run_whisper_prompt.py` 是加 initial_prompt 的版本。
4. `python3 score.py` 计算 CER（先去标点、转小写、繁转简）。
results/ 是我这次跑出来的原始输出和汇总。

## 注意
faster-whisper 1.2.1 配 av 19.1.0 直接传文件路径会报 TypeError，脚本里改为用 soundfile 读成数组再传入。
