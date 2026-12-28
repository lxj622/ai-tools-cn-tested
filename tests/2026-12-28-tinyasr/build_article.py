import json
S=json.load(open('out/summary.json')); N=json.load(open('outn/summary.json')); P=json.load(open('outp/summary.json'))
g=lambda d,k,f: d[k][f]
th='border:1px solid #ccc;padding:6px;'
def tb(head,rows):
    h='<tr style="background:#f0faf8;">'+''.join(f'<th style="{th}">{x}</th>' for x in head)+'</tr>'
    r=''.join('<tr>'+''.join(f'<td style="{th}">{c}</td>' for c in row)+'</tr>' for row in rows)
    return f'<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;font-size:14px;">{h}{r}</table></div>'
ta,tb1,tb4=S['tinyasr_t2_b4'],S['tinyasr_t2_b1'],S['tinyasr_t1_b4']
wt,wb,ws=S['whisper_tiny'],S['whisper_base'],S['whisper_small']
nt,nb,ns,nta=N['whisper_tiny'],N['whisper_base'],N['whisper_small'],N['tinyasr_t2_b4']
assert ws['n']==60 and ns['n']==60
f=lambda x:f'{x:.1f}%'
rt=lambda d:f"{d['x_realtime']:.0f} 倍"
main=tb(['方案','中文包体积','字错误率（干净录音）','字错误率（加噪声）','速度（越高越快）','进程峰值内存'],[
 ['<b>TinyASR 中文包</b>（2 线程，beam=4）','约 35.5MiB（解压后 47.5MiB）',f(ta['CER_pct']),f(nta['CER_pct']),rt(ta),'约 130MB'],
 ['TinyASR（2 线程，beam=1 贪心）','同上',f(tb1['CER_pct']),'未测',rt(tb1),'约 122MB'],
 ['TinyASR（1 线程，beam=4）','同上',f(tb4['CER_pct']),'未测',rt(tb4),'约 118MB'],
 ['Whisper tiny（int8，2 线程）','75MB',f(wt['CER_pct']),f(nt['CER_pct']),rt(wt),'约 341MB'],
 ['Whisper base（int8，2 线程）','142MB',f(wb['CER_pct']),f(nb['CER_pct']),rt(wb),'约 346MB'],
 ['Whisper small（int8，2 线程）','464MB',f(ws['CER_pct']),f(ns['CER_pct']),f"{ws['x_realtime']:.1f} 倍",'约 688MB'],
])
off=tb(['模型','官方基准表里的 FLEURS 简体中文字错误率','我自己抽 60 句的结果'],[
 ['TinyASR 中文包','9.97%',f(ta['CER_pct'])],
 ['Whisper tiny','34.68%',f(wt['CER_pct'])+'（不做繁转简则为 37.7%）'],
 ['Whisper base','21.57%',f(wb['CER_pct'])+'（不做繁转简则为 35.5%）'],
 ['Whisper small','13.10%',f(ws['CER_pct'])+'（不做繁转简则为 23.6%）'],
 ['Whisper Large v3（3GB 级，我没测）','8.05%','未测'],
 ['SenseVoice-Small（我没测）','8.33%','未测'],
 ['Qwen3-ASR 0.6B（我没测）','6.96%','未测'],
])
ex=tb(['标准答案（节选）','TinyASR','Whisper small','Whisper base'],[
 ['水下的地形造成回流集中于几处较深的区域','水下的地形造成<b>灰</b>流，集中于几处较深的区域','水下的地形造成回流集中于几处<b>脚</b>深的区域（无标点）','水下的地形造成回流，集中于几处<b>脚身</b>的区域'],
 ['买一张万能卡也有不少好处，带着这张卡，你可以进入南非的一些公园或全部的国家公园','<b>全对</b>（括号里的英文注释录音里没读，已排除）','<b>满</b>一张万能卡……（无标点）','<b>買一張萬能卡</b>……<b>我</b>全部的國家公園（繁体）'],
 ['「文明」一词来自拉丁语 civilis（意为公民的）……','文明一<b>直</b>来自拉丁语<b>service</b>，意为公民的……','文明意思来自拉丁与 <b>Civillus</b>……','<b>我们</b>一直来自拉丁与 <b>Cirilus</b>……'],
])
html=f'''<p style="color:#888;font-size:14px;">本文由作者与 AI 一起实测整理</p>
<p style="background:#f0faf8;border-left:4px solid #0E9F8E;padding:8px 12px;font-size:14px;color:#333;">实测日期：2026-12-28｜环境：ARM Linux 云主机，2 核 CPU、7GB 内存、无显卡（只在 Linux 上测，Windows/手机/浏览器演示未实测）｜版本：TinyASR 官方 GitHub 源码（2026-12-23 提交 39021c5）中文包 zh；对比 faster-whisper 1.2.1 的 Whisper tiny/base/small（int8）</p>

<p><b>先说结论：</b>TinyASR 是 Telegram 官方 Hugging Face 账号放出的免费离线“语音转文字”模型，中文包下载约 35.5MiB，不用联网、不用显卡。我拿 60 句真人朗读的普通话录音（共 11 分钟）实测：它的字错误率是 {ta['CER_pct']:.1f}%，比 Whisper small 的 {ws['CER_pct']:.1f}% 低，速度快约 {ta['x_realtime']/ws['x_realtime']:.0f} 倍，体积不到 Whisper small 的 1/12；加了噪声后差距更大。但它不是“最准”——官方表里体积 3GB 级的 Whisper Large v3 更准；人名地名和夹在中文里的英文词它也会错；而且许可证是 GPL-3.0，做商业软件要小心。</p>

<h2>TinyASR 是什么？免费吗？</h2>
<p>ASR 是 Automatic Speech Recognition（自动语音识别）的缩写，说白了就是“把录音转成文字”。TinyASR 是一个轻量的离线语音识别库加一批模型：官方说覆盖 75 种语言和书写变体，每个语言包 30–38MiB 左右，内存占用约 46MB，带标点、词级时间戳和语音活动检测。模型发布在 Telegram 官方的 Hugging Face 账号下（TelegramMessenger/TinyASR），代码仓库在 GitHub 个人账号 dkaraush/tinyasr 下。我查到的时间点：Hugging Face 仓库 2026-12-17 创建，GitHub 最近一次提交是 2026-12-23，所以它不是“刚出炉”，而是这几天才被各路资讯集中报道。</p>
<p>价格：免费。许可证：GPL-3.0-or-later，代码和模型文件都适用（官方 README 的意思是：如果你发布带这个库或模型的应用，不管商用还是非商用，都要把应用的源码开源）。自己电脑上转录音自用没有问题；如果你要把它放进要卖或要发布的软件，请先看懂 GPL（也不是法律意见，需要的话请咨询专业人士）。</p>

<h2>我是怎么测的（先交代口径，后面的数字才有意义）</h2>
<ul>
<li><b>测试音频：</b>Google 公开的 FLEURS 数据集（CC BY 4.0 许可）简体中文测试集，我用固定随机种子 7 随机抽了 60 句真人朗读，共 {ta['audio_sec']:.1f} 秒（约 11 分钟）、{ta['ref_chars']} 个字，男声 37 句、女声 23 句。</li>
<li><b>指标：</b>CER（字错误率，Character Error Rate）＝（错字＋漏字＋多字）÷ 标准答案总字数，越低越好。比较前去掉标点、空格，英文转小写，并把繁体字统一转成简体，避免“识别对了但写成繁体”被算错。</li>
<li><b>电脑：</b>一台 2 核 ARM 云主机，没有显卡。TinyASR 我自己写了一个几十行的 Rust 小程序调用它的官方库；Whisper 用 faster-whisper 1.2.1，int8 量化，2 线程，指定中文，beam_size=5。</li>
<li><b>要注意的偏差：</b>FLEURS 的标准答案里有些括号里的英文注释（比如“雷杰普·塔伊普·埃尔多安（Recep Tayyip Erdoğan）”），录音里并没有读出来，所以所有模型的绝对数字都被抬高了一点；而且这是朗读，不是会议、聊天、多人抢话。看相对高低比看绝对数字更有意义。</li>
</ul>

<h2>实测结果：TinyASR 和 Whisper tiny/base/small 哪个准、哪个快？</h2>
{main}
<p style="font-size:13px;color:#666;">说明：速度＝音频总时长 ÷ 转写耗时（不含模型加载，TinyASR 加载约 0.2 秒、Whisper 加载 0.6–1.1 秒）；“进程峰值内存”是整个进程的峰值，Whisper 含 Python 环境，TinyASR 含我的小程序一次读入整段音频，不等于官方说的“约 46MB”，我没有单独拆开测。加噪声：我用 numpy 给每句加了随机白噪声，信噪比约 10dB，只能代表“有底噪”，不等于地铁、键盘声、多人说话这类真实环境。加噪声那一轮同时在跑别的任务，所以没比速度。</p>
<p>我的读法：</p>
<ul>
<li><b>干净录音：</b>TinyASR（{f(ta['CER_pct'])}）比 Whisper small（{f(ws['CER_pct'])}）错得少一些，比 base（{f(wb['CER_pct'])}）、tiny（{f(wt['CER_pct'])}）只有它们的一半甚至更少。60 句的样本不大，TinyASR 和 small 之间 {ws['CER_pct']-ta['CER_pct']:.1f} 个百分点的差距，我认为是“略好”而不是“碾压”。</li>
<li><b>有噪声时：</b>TinyASR 只从 {f(ta['CER_pct'])} 涨到 {f(nta['CER_pct'])}；Whisper small 涨到 {f(ns['CER_pct'])}，base 涨到 {f(nb['CER_pct'])}，tiny 涨到 {f(nt['CER_pct'])}。这是这次测试里差距最大的地方，但仍然只是一种合成噪声。</li>
<li><b>速度和体积：</b>TinyASR 在 2 核 CPU 上约 {ta['x_realtime']:.0f} 倍实时（11 分钟录音 {ta['decode_sec']:.1f} 秒转完），Whisper small 约 {ws['x_realtime']:.1f} 倍（{ws['decode_sec']:.0f} 秒）。官方给的数字是手机 39–48 倍、苹果 M5 Pro 约 120–155 倍实时，不同机器没法直接比，我只测了自己这台。</li>
<li><b>标点：</b>TinyASR 的 60 句输出全部带标点；Whisper 带标点的句数是 tiny 22 句、base 34 句、small 29 句（共 60 句），其余是一整串没标点的字，字幕和笔记还得自己断句。</li>
</ul>

<h2>和官方数据对得上吗？谁比 TinyASR 更准？</h2>
<p>我先打开官方的基准页（dkaraush.github.io/tinyasr/benchmark.html）对数字。官方在 FLEURS 简体中文上给 TinyASR 的字错误率是 9.97%，我抽 60 句测出 {ta['CER_pct']:.2f}%，相差约 0.5 个百分点，样本小，可以认为对得上。Whisper small 官方 13.10%，我测 {ws['CER_pct']:.2f}%，也对得上。</p>
{off}
<p>两点要直说：第一，官方自己的表里，体积大得多的 Whisper Large v3（8.05%）、SenseVoice-Small（8.33%）、Qwen3-ASR 0.6B（6.96%）在这项中文朗读测试里都比 TinyASR 更低，苹果的 Speech 引擎（9.20%）也略好——TinyASR 赢在“又小又快又离线”，不是“最准”。第二，我这边 Whisper tiny、base 比官方数字低（好一些），small 接近。繁转简对结果影响很大：不做的话，tiny 是 37.7%、base 是 35.5%、small 是 23.6%；官方具体怎么处理繁体输出，我没法确认，所以对比 Whisper 时请以“同一批录音、同一口径”的我的表为准。Large v3、SenseVoice、Qwen3-ASR 这些我这台 2 核机器没有测，表里数字全部来自官方页面。</p>

<h2>几句真实的识别对照</h2>
{ex}
<p>最后一行很典型：夹在中文里的外语词，三个模型都错得离谱。名字（比如“海地”被写成“海蒂”）也容易错。所以重要的人名、专有名词，转完要自己改。</p>

<h2>小白怎么用？（我实测过的路线）</h2>
<ol>
<li><b>最省事：浏览器演示。</b>官方页面 <a href="https://dkaraush.github.io/tinyasr/web/">dkaraush.github.io/tinyasr/web/</a> 写明用 WebAssembly 在你的浏览器里识别，音频不出设备，可以点录音或拖入文件。这一条我只读了页面说明，没有在浏览器里实际录音，也没有抓包验证它是否真的不上传，用之前请自己判断。</li>
<li><b>命令行（我实测通过）：</b>需要 Python 3.12。在 PyPI 上有个叫 tinyasr 的包（0.2.0，2026-12-22 UTC 上架），我在 ARM 机器上 <code>pip install tinyasr</code> 装成功了（Linux ARM 没有现成安装包，它会自动从源码编译，我的机器事先装好了 Rust 编译环境；没装的情况我没测）。首次运行会自动下载约 38MB 模型。命令：<pre style="background:#f4f4f4;padding:10px;overflow-x:auto;">tinyasr transcribe --model zh --language zh-Hans 你的录音.wav</pre>一段 8.5 秒的录音，模型下载好后，从敲命令到出字约 1.2 秒（含加载模型）。我只测了 wav 文件。</li>
<li><b>想自己编译：</b>去官方 GitHub 看 README，用 <code>cargo build --release --features c-api</code> 得到库文件，不是写程序的人不建议走这条。</li>
</ol>
<p>注意：这个 PyPI 包的页面没写作者和仓库地址，官方 README 里也没提到它，我无法确认它是不是官方发布的。想稳妥，请用官方浏览器演示，或从官方 GitHub 编译。</p>

<h2>踩坑记录</h2>
<ul>
<li><b>TinyASR 命令行默认可能输出繁体。</b>中文包同时带简体和繁体，不加 <code>--language zh-Hans</code> 时，我测的那段录音输出的是繁体；写成 <code>--language zh</code> 会直接报错，必须写 zh-Hans（简体）或 zh-Hant（繁体）。</li>
<li><b>Whisper 指定中文也常输出繁体。</b>60 句里含繁体字的句数：tiny 38 句、base 38 句、small 26 句。我在 base 上试了加提示词 <code>initial_prompt="以下是普通话的句子。"</code>，含繁体的句数从 38 降到 6，字错误率几乎不变（20.6% → 20.7%）；small 我没来得及测这个办法。</li>
<li><b>faster-whisper 1.2.1 配 av 19.1.0 直接读文件会报错</b>（TypeError: open() got an unexpected keyword argument 'metadata_errors'）。我的绕法是先用 soundfile 读成数组再传给它。</li>
<li><b>自己写程序调用时，别直接喂 32 位浮点的 wav。</b>FLEURS 的 wav 是 32 位浮点，我的 Rust 小程序只认 16 位，一开始输出全是空白，转成 16 位后正常。</li>
<li><b>自己编译需要 C 编译器：</b>我的云主机一开始缺 gcc，cargo build 最后一步报 linker cc not found，装 gcc 后正常。</li>
</ul>

<h2>常见问题</h2>
<h3>TinyASR 要联网吗？</h3>
<p>识别本身不用。模型文件下载好之后，转写在本机 CPU 上完成，我的测试程序读的就是本地文件；不过我没有专门断网再测一遍。首次下载模型当然要联网，PyPI 那个命令行也有 <code>--offline</code> 参数，表示不再下载模型。</p>
<h3>手机上能用吗？</h3>
<p>官方称在三星 Galaxy Z Fold7 手机上约 39–48 倍实时（GitHub 与 Hugging Face 页面写的数字不同）；我没有手机测试，不下结论。</p>
<h3>粤语、英语行不行？</h3>
<p>官方有单独的粤语包（yue）和含英语的多语言包，我这次只测了普通话，没有测粤语和英语。</p>
<h3>能直接做字幕文件吗？</h3>
<p>官方库输出词级时间戳（命令行加 <code>--json</code>），理论上可以转成字幕文件，但我没有实际生成过 SRT，不保证。想了解做字幕的完整流程，可以看我之前的<a href="https://laoliushice.blogspot.com/2026/12/ai-subtitle-no-auto-recognition.html">AI 字幕实测</a>。</p>
<h3>Whisper 我该选哪个？</h3>
<p>需要最高准确率、不在乎 3GB 体积和速度，用 Large v3 这类大模型（我没测，参考官方表）；日常中文听写、体积和速度更重要，TinyASR 这次表现更划算。</p>

<h2>我的建议</h2>
<p>1）个人用、想把中文录音快速转成带标点的文字、电脑配置一般：值得一试，先用官方浏览器演示，再决定要不要装命令行。2）重要内容（合同、采访、有大量人名和英文术语的会议）：转完必须人工校对，TinyASR 和 Whisper 在外语词、人名上都会错。3）要做商业软件或闭源产品：先搞清楚 GPL-3.0 的要求再决定，别直接塞进去。4）我的测试只是 60 句朗读加一种合成噪声，不代表会议录音、方言或远场麦克风，你有自己的录音，最好自己拿 5 句对比一下再定。</p>
<p style="font-size:14px;">我之前也在没有显卡的 CPU 上测过别的 AI 工具：<a href="https://laoliushice.blogspot.com/2026/12/mineru-pdf-to-markdown-test.html">MinerU 三档实测</a>。</p>

<h2>来源</h2>
<ul>
<li>官方模型页：<a href="https://huggingface.co/TelegramMessenger/TinyASR">huggingface.co/TelegramMessenger/TinyASR</a></li>
<li>官方 GitHub 与许可证：<a href="https://github.com/dkaraush/tinyasr">github.com/dkaraush/tinyasr</a></li>
<li>官方基准页：<a href="https://dkaraush.github.io/tinyasr/benchmark.html">dkaraush.github.io/tinyasr/benchmark.html</a></li>
<li>测试音频：<a href="https://huggingface.co/datasets/google/fleurs">Google FLEURS 数据集</a>（CC BY 4.0）</li>
<li>对比的 Whisper：<a href="https://github.com/SYSTRAN/faster-whisper">faster-whisper</a>（MIT）及其 int8 模型</li>
</ul>

<hr />
<p style="font-size:14px;">📚 上一篇：<a href="https://laoliushice.blogspot.com/2026/12/mineru-pdf-to-markdown-test.html">MinerU 是什么？PDF 转 Markdown 实测：flash、basic、standard 三档怎么选</a></p>
<p style="font-size:14px;">👉 <a href="https://laoliushice.blogspot.com/p/blog-page_23.html">新手从这里开始：全部文章导航</a></p>
<p style="font-size:13px;color:#888;">仅为信息分享，请遵守所在地法律法规与各网站服务条款。</p>
'''
open('daily-blog/2026-12-28.html','w',encoding='utf8').write(html)
import re
print(len(re.sub(r'<[^>]+>','',html)))
