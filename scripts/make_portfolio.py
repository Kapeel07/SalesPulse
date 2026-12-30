"""Create original SalesPulse portfolio artwork and an animated workflow illustration."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1] / "docs" / "media"
ROOT.mkdir(parents=True, exist_ok=True)
W, H = 1200, 680


def font(size, bold=False):
    try:
        return ImageFont.truetype("arialbd.ttf" if bold else "arial.ttf", size)
    except OSError:
        return ImageFont.load_default(size=size)


def frame(progress=0):
    im = Image.new("RGB", (W, H), "#e9f3ff")
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line((0, y, W, y), fill=tuple(int(a+(b-a)*t) for a,b in zip((239,247,255),(150,201,255))))
    for x in range(0,W,40):
        d.line((x,0,x,H), fill="#c8dff5")
    d.rounded_rectangle((42,30,1158,86), radius=14, fill="#ffffff")
    d.rounded_rectangle((56,40,94,76), radius=10, fill="#076be9")
    d.line([(62,61),(69,61),(74,49),(80,69),(86,56),(90,56)], fill="white", width=3)
    d.text((106,43),"SalesPulse",font=font(25,True),fill="#102b4b")
    d.text((1070,48),"KKM",font=font(16,True),fill="#526781")
    d.text((54,126),"ANALYTICS WORKSPACE",font=font(15,True),fill="#0969da")
    d.text((50,160),"Data in motion.",font=font(49,True),fill="#102b4b")
    d.text((50,218),"Clarity out.",font=font(49,True),fill="#102b4b")
    d.text((54,292),"Explore, clean and visualize",font=font(21),fill="#365779")
    d.text((54,321),"CSV and Excel datasets.",font=font(21),fill="#365779")
    d.rounded_rectangle((505,132,1145,560),radius=24,fill="#77ade9")
    d.rounded_rectangle((500,124,1140,552),radius=24,fill="#ffffff",outline="#c1d9f4",width=2)
    d.text((530,148),"Revenue distribution",font=font(25,True),fill="#102b4b")
    d.text((530,185),"Illustrative dashboard",font=font(15),fill="#526781")
    for y in range(240,491,50):
        d.line((532,y,1106,y),fill="#e1ebf7",width=2)
    for i,h in enumerate([85,120,100,170,150,206,185,235,210,250]):
        h *= .88 + .12 * ((progress+i*3)%20)/19
        x=540+i*56
        d.rounded_rectangle((x,490-h,x+32,490),radius=6,fill=("#1677ff" if i%3 else "#65adff"))
    for i,label in enumerate(["01  Upload","02  Review","03  Explore","04  Export"]):
        x=52+i*281
        d.rounded_rectangle((x,594,x+255,650),radius=12,fill="#ffffff" if i<=progress//5 else "#d9ebff")
        d.text((x+16,610),label,font=font(18,True),fill="#1756a0")
    return im


frame(19).save(ROOT / "salespulse-cover.png", optimize=True)
frames = [frame(i) for i in range(20)]
frames[0].save(ROOT / "salespulse-workflow.gif", save_all=True, append_images=frames[1:], duration=180, loop=0, optimize=True)
