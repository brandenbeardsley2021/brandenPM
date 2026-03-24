#!/usr/bin/env python3
"""Generate OG image for brandenPM.cellix.ai"""
from PIL import Image, ImageDraw, ImageFont
import math, random

W, H = 1200, 630
img = Image.new("RGBA", (W, H), (255, 255, 255, 255))
draw = ImageDraw.Draw(img, "RGBA")

def get_font(size):
    for name in ["/System/Library/Fonts/Helvetica.ttc", "/System/Library/Fonts/HelveticaNeue.ttc"]:
        try: return ImageFont.truetype(name, size)
        except: continue
    return ImageFont.load_default()

font_sm, font_md, font_lg = get_font(14), get_font(18), get_font(44)
font_tag, font_url = get_font(13), get_font(16)

# --- RIGHT SIDE: Starburst ---
cx, cy = 920, H + 30
random.seed(42)
burst = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(burst, "RGBA")

for r_val in range(400, 0, -1):
    t = r_val / 400
    alpha = int(45 * (1 - t) ** 1.5)
    if alpha > 0:
        bd.ellipse([cx - r_val, cy - r_val, cx + r_val, cy + r_val], fill=(245, 170, 50, alpha))

rays = []
for i in range(200):
    angle_deg = -92 + (i * 184 / 199) + random.uniform(-0.8, 0.8)
    angle_rad = math.radians(angle_deg - 90)
    base_len = random.uniform(280, 520)
    t = abs(angle_deg) / 92.0
    if t < 0.3:
        r, g, b = int(245 + random.uniform(-10, 5)), int(166 + random.uniform(-20, 20)), int(35 + random.uniform(-10, 20))
        opacity = random.uniform(0.45, 0.7)
    elif t < 0.55:
        tt = (t - 0.3) / 0.25
        r, g, b = int(230 - tt*50 + random.uniform(-10,10)), int(155 - tt*45 + random.uniform(-10,10)), int(45 + tt*80 + random.uniform(-10,10))
        opacity = random.uniform(0.3, 0.55)
    elif t < 0.75:
        tt = (t - 0.55) / 0.2
        r, g, b = int(170 - tt*60 + random.uniform(-10,10)), int(110 - tt*40 + random.uniform(-10,10)), int(140 + tt*70 + random.uniform(-10,10))
        opacity = random.uniform(0.25, 0.45)
    else:
        tt = (t - 0.75) / 0.25
        r, g, b = int(100 - tt*20 + random.uniform(-10,10)), int(65 - tt*15 + random.uniform(-5,5)), int(220 + tt*25 + random.uniform(-10,10))
        opacity = random.uniform(0.2, 0.4)
    r, g, b = max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b))
    ex = cx + base_len * math.cos(angle_rad)
    ey = cy + base_len * math.sin(angle_rad)
    alpha_val = int(255 * opacity)
    width = max(1, int(random.uniform(0.8, 2.5) * (1 - t * 0.4)))
    rays.append((ex, ey, (r, g, b, alpha_val), width, t))

for (ex, ey, color, width, t) in rays:
    bd.line([(cx, cy), (ex, ey)], fill=color, width=width)
for (ex, ey, color, width, t) in rays:
    x, y = int(ex), int(ey)
    if 620 < x < W and 4 < y < H:
        r_dot = random.uniform(1.5, 3.5) * (1 - t * 0.3)
        bd.ellipse([x - r_dot, y - r_dot, x + r_dot, y + r_dot],
                   fill=(min(255, color[0]+20), min(255, color[1]+15), min(255, color[2]+10), min(255, color[3]+40)))

clip = Image.new("RGBA", (W, H), (0, 0, 0, 0))
clip.paste(burst.crop((621, 0, W, H)), (621, 0))

wash = Image.new("RGBA", (W, H), (0, 0, 0, 0))
wd = ImageDraw.Draw(wash, "RGBA")
for y in range(4, H):
    prog = y / H
    wd.line([621, y, W, y], fill=(int(240 + 12*prog), int(242 + 6*prog), int(255 - 10*prog), 25))

img = Image.alpha_composite(img, wash)
img = Image.alpha_composite(img, clip)
draw = ImageDraw.Draw(img, "RGBA")

# --- LEFT SIDE ---
draw.rectangle([0, 4, 619, H], fill=(255, 255, 255, 255))
draw.rectangle([0, 0, W, 4], fill="#533AF5")

# Tag pill - updated text
draw.rounded_rectangle([60, 80, 310, 116], radius=18, fill="#EEEDFF")
draw.text((185, 89), "Pursuing PM · Payments", fill="#533AF5", font=font_sm, anchor="mm")

draw.text((60, 140), "Branden Beardsley", fill="#061B31", font=font_lg)
draw.rectangle([60, 200, 110, 203], fill="#533AF5")
draw.text((60, 225), "Payments Performance Manager, Adyen", fill="#64788D", font=font_md)
draw.text((60, 253), "Chicago, IL  ·  MS Data Science", fill="#64788D", font=font_md)

tags = ["Adyen", "Paze", "PayPal", "Chime"]
tx = 60
for tag in tags:
    bbox = draw.textbbox((0, 0), tag, font=font_tag)
    pw = (bbox[2] - bbox[0]) + 24
    draw.rounded_rectangle([tx, 310, tx + pw, 342], radius=6, fill=(255,255,255,255), outline="#C8CCD4", width=1)
    draw.text((tx + pw // 2, 326), tag, fill="#3A3F47", font=font_tag, anchor="mm")
    tx += pw + 12

draw.text((60, 440), "brandenPM.cellix.ai", fill="#533AF5", font=font_url)
draw.line([620, 60, 620, 570], fill="#E5E7EB", width=1)

final = img.convert("RGB")
final.save("/Users/brandenbeardsley/Downloads/brandenPM/assets/og-image.png", "PNG")
print("Generated og-image.png for brandenPM.cellix.ai")
