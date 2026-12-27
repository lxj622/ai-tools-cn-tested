# 生成"更差"的扫描件：72dpi、旋转2度、更强模糊和噪点
import pypdfium2 as pdfium, random
from PIL import ImageFilter
random.seed(7)
pdf=pdfium.PdfDocument('text.pdf'); imgs=[]
for p in pdf:
    im=p.render(scale=110/72).to_pil().convert('L')
    im=im.rotate(random.choice([-1.5,1.5]),fillcolor=255).filter(ImageFilter.GaussianBlur(0.9))
    px=im.load()
    for _ in range(10000):
        x=random.randrange(im.width);y=random.randrange(im.height);px[x,y]=random.randint(110,255)
    imgs.append(im.convert('RGB'))
imgs[0].save('scan_mid.pdf',save_all=True,append_images=imgs[1:],resolution=110)
