# 生成测试 PDF：文字版 + 扫描版（图片 PDF）
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import pypdfium2 as pdfium, random
from PIL import Image, ImageFilter
import sys
font=sys.argv[1]
pdfmetrics.registerFont(TTFont('CJK',font))
W,H=A4
c=canvas.Canvas('text.pdf',pagesize=A4)
def para(c,x,y,lines,size=12,lead=20):
    c.setFont('CJK',size)
    for l in lines:
        c.drawString(x,y,l); y-=lead
    return y
# 第1页：标题+正文
c.setFont('CJK',22); c.drawString(60,H-80,'2026年第四季度办公用品采购报告')
y=para(c,60,H-130,[
 '一、采购概况',
 '本季度共采购办公用品 128 件，总金额为 5,386.50 元，比第三季度减少 12.4%。',
 '其中打印纸占比最高，共 40 箱，每箱 62.5 元；其次是签字笔，共 300 支。',
 '二、供应商说明',
 '全部订单均通过公司指定平台下单，发票已于 12 月 20 日前收齐。',
 '三、下季度计划',
 '计划把打印纸采购量降到 35 箱，并试用双面打印以减少浪费。'])
c.showPage()
# 第2页：表格
c.setFont('CJK',16); c.drawString(60,H-80,'表1 各类办公用品采购明细')
rows=[['品名','数量','单价(元)','金额(元)'],['打印纸(箱)','40','62.50','2500.00'],['签字笔(支)','300','1.20','360.00'],['文件夹(个)','88','4.50','396.00'],['墨盒(个)','12','180.00','2130.50']]
y=H-130
for i,r in enumerate(rows):
    for j,v in enumerate(r):
        x=60+j*110
        c.rect(x,y-6,110,24); c.setFont('CJK',12); c.drawString(x+6,y,v)
    y-=24
c.setFont('CJK',12); c.drawString(60,y-30,'合计：5386.50 元（含税）。')
c.showPage()
# 第3页：双栏
c.setFont('CJK',16); c.drawString(60,H-80,'四、使用反馈（双栏排版）')
para(c,60,H-120,['左栏第一句：打印纸质量稳定。','左栏第二句：签字笔偶尔断墨。','左栏第三句：文件夹颜色偏深。'])
para(c,320,H-120,['右栏第一句：墨盒价格偏高。','右栏第二句：建议比价后再买。','右栏第三句：下季度统一采购。'])
c.showPage(); c.save()
# 扫描版：渲染成图片，轻微旋转+模糊+噪点，再合成图片 PDF
pdf=pdfium.PdfDocument('text.pdf'); imgs=[]
random.seed(1)
for p in pdf:
    im=p.render(scale=150/72).to_pil().convert('L')
    im=im.rotate(random.uniform(-0.8,0.8),expand=False,fillcolor=255).filter(ImageFilter.GaussianBlur(0.8))
    px=im.load()
    for _ in range(20000):
        x=random.randrange(im.width);y=random.randrange(im.height);px[x,y]=random.randint(120,255)
    imgs.append(im.convert('RGB'))
imgs[0].save('scan.pdf',save_all=True,append_images=imgs[1:],resolution=150)
