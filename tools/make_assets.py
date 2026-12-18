#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif with PIL (deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PAL = "#38bdf8"
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
ACC = rgb(PAL)
def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()
def motif(d, cx, cy, s, phase):
    n = 2082
    if n == 2080:
        pts = [(cx-190*s, cy-40*s), (cx-70*s, cy-130*s), (cx+110*s, cy-105*s), (cx+185*s, cy-5*s), (cx+110*s, cy+115*s), (cx-80*s, cy+130*s), (cx-180*s, cy+65*s)]
        d.polygon(pts, fill=(18, 36, 29), outline=ACC, width=max(2, int(4*s)))
        vein = [(cx-160*s, cy+10*s), (cx-40*s, cy-30*s), (cx+45*s, cy+25*s), (cx+170*s, cy-20*s)]
        d.line(vein, fill=ACC, width=max(2, int(6*s)))
        d.line([(cx-40*s, cy-30*s), (cx+5*s, cy+95*s), (cx+120*s, cy+105*s)], fill=(167, 243, 208), width=max(2, int(3*s)))
        for i, (x, y) in enumerate(vein[1:]):
            r = (7 + 4*math.sin(phase + i)) * s
            d.ellipse([x-r, y-r, x+r, y+r], fill=(236, 253, 245))
    elif n == 2081:
        R = 150*s
        d.ellipse([cx-R, cy-R, cx+R, cy+R], outline=ACC, width=max(3, int(26*s)))
        d.ellipse([cx-R*0.72, cy-R*0.72, cx+R*0.72, cy+R*0.72], outline=(253, 186, 116), width=max(2, int(3*s)))
        for k in range(3):
            ang = phase + k * 2.094
            x, y = cx + R*math.cos(ang), cy + R*math.sin(ang)
            d.line([(cx, cy), (x, y)], fill=(255, 237, 213), width=max(2, int(5*s)))
            d.ellipse([x-14*s, y-14*s, x+14*s, y+14*s], fill=(255, 247, 237))
        d.ellipse([cx-28*s, cy-28*s, cx+28*s, cy+28*s], fill=(42, 22, 8), outline=ACC, width=max(2, int(4*s)))
    else:
        hull = [(cx-230*s, cy), (cx-130*s, cy-95*s), (cx+140*s, cy-95*s), (cx+235*s, cy), (cx+140*s, cy+98*s), (cx-130*s, cy+98*s)]
        d.polygon(hull, fill=(10, 28, 43), outline=ACC, width=max(2, int(4*s)))
        for dy in (-45, 0, 45):
            d.line([(cx-180*s, cy+dy*s), (cx+190*s, cy+dy*s)], fill=ACC, width=max(2, int(3*s)))
        for i in range(5):
            x = cx + (-140 + i*62)*s; y = cy - 45*s
            sway = 6*s*math.sin(phase + i)
            d.arc([x, y-30*s, x+44*s, y+8*s], 180, 360, fill=(74, 222, 128), width=max(2, int(5*s)))
            d.line([(x+22*s, y), (x+22*s+sway, y-26*s)], fill=(74, 222, 128), width=max(2, int(4*s)))
        wave = [(cx + (-170+i*34)*s, cy + (12*math.sin(phase+i))*s) for i in range(11)]
        d.line(wave, fill=(125, 211, 252), width=max(2, int(5*s)))
def frame(phase, big=True):
    W, H = (1280, 720) if big else (720, 405)
    img = Image.new("RGB", (W, H), (7, 11, 18)); d = ImageDraw.Draw(img)
    for i in range(60):
        x = (i*197) % W; y = (i*131) % H
        d.ellipse([x, y, x+3, y+3], fill=(70, 90, 120))
    s = 1.0 if big else 0.56
    d.rounded_rectangle([40*s, 40*s, W-40*s, H-40*s], radius=int(28*s), fill=(13, 22, 37), outline=(34, 52, 77), width=2)
    d.text((70*s, 66*s), "ARA 2082", font=font(int(30*s)), fill=ACC)
    d.text((70*s, 108*s), "Generation Ship Notebook", font=font(int(44*s)), fill=(232, 238, 247))
    d.text((70*s, 168*s), "A world that must outlive its builders.", font=font(int(26*s)), fill=(159, 178, 200))
    motif(d, W//2, int(H*0.62), s, phase)
    d.text((70*s, H-84*s), "127.0.0.1:20820  ·  EN / PT / ES  ·  local-first", font=font(int(24*s)), fill=(143, 164, 189))
    return img
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.6).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i*0.55, big=False) for i in range(18)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=110, loop=0)
    print("assets ok")
if __name__ == "__main__": main()
