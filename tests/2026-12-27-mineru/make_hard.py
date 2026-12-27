# 生成"更差"的扫描件：72dpi、旋转2度、更强模糊和噪点
import pypdfium2 as pdfium, random
from PIL import ImageFilter
random.seed(7)
pdf=pdfium.PdfDocument('text.pdf'); imgs=[]
for p in pdf:
    im=p.render(scale=75/72).to_pil().convert('L')
    im=im.rotate(random.choice([-2,2]),fillcolor=255).filter(ImageFilter.GaussianBlur(1.2))
    px=im.load()
    for _ in range(30000):
        x=random.randrange(im.width);y=random.randrange(im.height);px[x,y]=random.randint(90,255)
    imgs.append(im.convert('RGB'))
imgs[0].save('scan_hard.pdf',save_all=True,append_images=imgs[1:],resolution=75)
