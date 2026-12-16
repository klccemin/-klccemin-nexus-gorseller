# Klavye arka yüzüne Ultrax etiketi yapıştırır (gerçekçi). Kullanım: etiket_yapistir(PIL_RGB, cx, cy, w=112)
from PIL import Image, ImageFilter, ImageDraw
import numpy as np, os
ETIKET = os.path.join(os.path.dirname(__file__), "klavye-etiket.png")
def etiket_yapistir(im, cx, cy, w=112, ang=-2.5):
    e = Image.open(ETIKET).convert("L"); h = round(w*e.height/e.width); S = 4
    a = np.asarray(e.resize((w*S, h*S), Image.LANCZOS)).astype(float)/255
    yy = np.linspace(0, 1, h*S)[:, None]; xx = np.linspace(0, 1, w*S)[None, :]
    base = 22+10*(1-yy)+6*np.exp(-((xx-0.3)**2)/0.05)*(1-yy)
    st = Image.fromarray(np.clip(base*(1-a)+228*a, 0, 255).astype("uint8")).convert("RGB")
    m = Image.new("L", st.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w*S-1, h*S-1), radius=5*S, fill=255)
    st = st.rotate(ang, Image.BICUBIC, expand=True); m = m.rotate(ang, Image.BICUBIC, expand=True)
    st = st.resize((st.width//S, st.height//S), Image.LANCZOS); m = m.resize((m.width//S, m.height//S), Image.LANCZOS)
    x, y = cx-st.width//2, cy-st.height//2
    lum = np.asarray(im.crop((x, y, x+st.width, y+st.height)).convert("L")).astype(float)
    s = np.asarray(st).astype(float)+((lum-lum.mean())*0.06)[:, :, None]+np.random.normal(0, 1.2, (st.height, st.width, 3))
    st = Image.fromarray(np.clip(s, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.5))
    sh = Image.new("L", im.size, 0); sh.paste(m.point(lambda v: v*0.5), (x+1, y+2)); sh = sh.filter(ImageFilter.GaussianBlur(1.8))
    im = Image.composite(Image.new("RGB", im.size, (55, 55, 55)), im, sh); im.paste(st, (x, y), m)
    return im
