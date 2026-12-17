import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

def load_font(paths, size):
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()

bold_paths = ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"]
regular_paths = ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf"]

NAVY = (10, 15, 44)
BLUE = (91, 124, 255)
LIGHT_BLUE = (125, 155, 255)
GOLD = (212, 175, 55)
MUTED = (170, 178, 213)
WHITE = (238, 241, 255)

# ===== Social preview image (1200 x 630) =====
W, H = 1200, 630
base = Image.new("RGBA", (W, H), NAVY + (255,))

glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse((-200, -250, 600, 450), fill=(47, 91, 255, 110))
gd.ellipse((650, 250, 1450, 950), fill=(139, 61, 255, 90))
glow = glow.filter(ImageFilter.GaussianBlur(110))
base = Image.alpha_composite(base, glow)

draw = ImageDraw.Draw(base)

logo_font = load_font(bold_paths, 84)
tag_font = load_font(bold_paths, 38)
sub_font = load_font(regular_paths, 26)

x = 80
draw.text((x, 150), "A. Mensah", font=logo_font, fill=WHITE)
logo_w = draw.textlength("A. Mensah ", font=logo_font)
draw.text((x + logo_w, 150), "Tech", font=logo_font, fill=BLUE)

draw.rectangle((x, 268, x + 70, 272), fill=GOLD)

draw.text((x, 305), "Software Developer &", font=tag_font, fill=LIGHT_BLUE)
draw.text((x, 355), "Digital Growth Specialist", font=tag_font, fill=LIGHT_BLUE)
draw.text((x, 440), "Websites, Mobile Apps & Social Media Growth", font=sub_font, fill=MUTED)

photo_path = None
for name in ["samuel.jpg", "samuel.jpeg", "samuel.png", "samuel.webp"]:
    candidate = "assets/images/" + name
    if os.path.exists(candidate):
        photo_path = candidate
        break

if photo_path:
    pw, ph = 360, 450
    px, py = 780, 90
    photo = Image.open(photo_path).convert("RGB")
    photo = ImageOps.fit(photo, (pw, ph), centering=(0.5, 0.2))
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw, ph), radius=28, fill=255)
    draw.rounded_rectangle((px - 5, py - 5, px + pw + 5, py + ph + 5), radius=32, outline=GOLD, width=4)
    base.paste(photo, (px, py), mask)
    print("Photo added to the preview image.")
else:
    print("No photo found, preview image made without it.")

base.convert("RGB").save("assets/images/og-image.png")
print("assets/images/og-image.png created")

# ===== Favicon (512 x 512) =====
S = 512
fav = Image.new("RGBA", (S, S), (0, 0, 0, 0))
fd = ImageDraw.Draw(fav)
fd.rounded_rectangle((0, 0, S, S), radius=110, fill=NAVY)
fd.rounded_rectangle((0, 0, S, S), radius=110, outline=GOLD, width=10)

f_font = load_font(bold_paths, 230)
text = "AM"
bbox = fd.textbbox((0, 0), text, font=f_font)
tw = bbox[2] - bbox[0]
th = bbox[3] - bbox[1]
fd.text(((S - tw) / 2 - bbox[0], (S - th) / 2 - bbox[1] - 18), text, font=f_font, fill=WHITE)
fd.rectangle((S / 2 - 60, 400, S / 2 + 60, 410), fill=GOLD)

fav.save("assets/images/favicon.png")
print("assets/images/favicon.png created")
