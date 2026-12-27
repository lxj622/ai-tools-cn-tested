# MinerU 4.5.6 PDF 转 Markdown 实测脚本（2026-12-27）

对应博文：https://laoliushice.blogspot.com/2026/12/mineru-pdf-to-markdown-test.html 

## 用途
自己生成 3 页中文测试 PDF（标题+正文、表格、双栏），再做成 3 种“扫描件”（清晰/中等/很差），用 MinerU 的 flash / basic / standard 三档解析，和标准答案比字符相似度。

## 环境
2 核 ARM 云主机、8GB 内存、无显卡、Debian 13、Python 3.12；mineru 4.5.6（PyPI 2026-12-26 上架）。

## 怎么运行
```
pip install uv
uv venv .mineru --python 3.12 && source .mineru/bin/activate
uv pip install -U "mineru>=4.0,<5" reportlab
# 需要一个带中文的 .ttf 字体（reportlab 不支持 .otf），如 DroidSansFallbackFull.ttf
python make_pdfs.py /path/to/font.ttf      # 生成 text.pdf 和 scan.pdf
python make_hard.py; python make_mid.py    # 生成 scan_hard.pdf / scan_mid.pdf
mineru-kit parse scan.pdf -o out_scan_basic.md --tier basic
python score.py out_*.md                   # 注意：score.py 的标准答案只对应这份测试文档
```
results/ 里是我们当时跑出来的输出。MinerU 首次运行会自动下载模型（basic 约 230MB，standard 总共约 1.4GB）。
