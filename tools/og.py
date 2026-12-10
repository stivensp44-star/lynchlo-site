# Builds site/images/og.jpg, the 1200x630 picture shown when a page is shared
# (Facebook, WhatsApp, LinkedIn, X, iMessage). Run: python3 tools/og.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "site", "images")
F = "/usr/share/fonts/opentype/inter/"
W, H = 1200, 630

c = Image.new("RGB", (W, H), "#1E0710")
# photo on the right, fading into the wine background
ph = Image.open(os.path.join(IMG, "outreach-elder-volunteers.webp")).convert("RGB")
ph = ph.resize((int(ph.width * H / ph.height), H), Image.LANCZOS)
x0 = 470
mask = Image.new("L", ph.size, 255)
md = ImageDraw.Draw(mask)
for i in range(480):
    md.line([(i, 0), (i, H)], fill=int(255 * (i / 480) ** 1.6))
# soft red glow behind the text
glow = Image.new("RGB", (W, H), "#1E0710")
gd = ImageDraw.Draw(glow)
gd.ellipse((-260, 260, 420, 900), fill="#E0344B")
glow = glow.filter(ImageFilter.GaussianBlur(140))
base = Image.new("RGB", (W, H), "#1E0710")
base = Image.blend(base, glow, 0.55)
base.paste(ph, (x0, 0), mask)
c = base
d = ImageDraw.Draw(c)
# logo in a white circle
logo = Image.open(os.path.join(IMG, "logo.png")).convert("RGBA")
s = 132
circ = Image.new("L", (s, s), 0); ImageDraw.Draw(circ).ellipse((0, 0, s - 1, s - 1), fill=255)
badge = Image.new("RGB", (s, s), "white")
lg = logo.copy(); lg.thumbnail((s - 26, s - 26), Image.LANCZOS)
badge.paste(lg, ((s - lg.width) // 2, (s - lg.height) // 2), lg)
c.paste(badge, (72, 70), circ)
big = ImageFont.truetype(F + "Inter-ExtraBold.otf", 74)
mid = ImageFont.truetype(F + "Inter-SemiBold.otf", 30)
small = ImageFont.truetype(F + "Inter-Medium.otf", 26)
d.text((72, 240), "Lynchlo Charity", font=big, fill="white")
d.text((72, 322), "Foundation", font=big, fill="white")
d.rounded_rectangle((72, 432, 72 + 300, 432 + 56), radius=28, fill="#E0344B")
d.text((72 + 150, 460), "Delivering Hope", font=mid, fill="white", anchor="mm")
d.text((72, 530), "Resources, education and skills for underserved families", font=small, fill=(255, 255, 255, 200))
c.save(os.path.join(IMG, "og.jpg"), quality=86, optimize=True, progressive=True)
print("wrote site/images/og.jpg")
