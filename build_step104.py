import os
import urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

cache = "../fonts-cache"
os.makedirs(cache, exist_ok=True)

font_files = {
    "bricolage": ("BricolageGrotesque.ttf", "https://github.com/google/fonts/raw/main/ofl/bricolagegrotesque/BricolageGrotesque%5Bopsz%2Cwdth%2Cwght%5D.ttf"),
    "instrument": ("InstrumentSans.ttf", "https://github.com/google/fonts/raw/main/ofl/instrumentsans/InstrumentSans%5Bwdth%2Cwght%5D.ttf"),
}

for key, (filename, url) in font_files.items():
    path = cache + "/" + filename
    if os.path.exists(path):
        continue
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as response:
            data = response.read()
        with open(path, "wb") as f:
            f.write(data)
        print("Downloaded " + filename)
    except Exception as e:
        print("Could not download " + filename + ": " + str(e))

def load_variable(path, size, weight):
    font = ImageFont.truetype(path, size)
    axes = font.get_variation_axes()
    values = []
    for axis in axes:
        name = axis["name"]
        if isinstance(name, bytes):
            name = name.decode("utf-8", "ignore")
        name = name.lower()
        if "weight" in name:
            values.append(max(axis["minimum"], min(axis["maximum"], weight)))
        elif "width" in name:
            values.append(max(axis["minimum"], min(axis["maximum"], 100)))
        elif "optical" in name:
            values.append(max(axis["minimum"], min(axis["maximum"], 72)))
        else:
            values.append(axis["default"])
    font.set_variation_by_axes(values)
    return font

fallback_bold = "C:/Windows/Fonts/segoeuib.ttf"
fallback_regular = "C:/Windows/Fonts/segoeui.ttf"

def get_font(key, size, weight, fallback):
    path = cache + "/" + font_files[key][0]
    try:
        font = load_variable(path, size, weight)
        return font, True
    except Exception:
        try:
            return ImageFont.truetype(fallback, size), False
        except Exception:
            return ImageFont.load_default(), False

logo_font, ok1 = get_font("bricolage", 88, 800, fallback_bold)
tag_font, ok2 = get_font("bricolage", 40, 700, fallback_bold)
sub_font, ok3 = get_font("instrument", 27, 500, fallback_regular)
fav_font, ok4 = get_font("bricolage", 230, 800, fallback_bold)

print("Bricolage Grotesque used: " + str(ok1 and ok2 and ok4))
print("Instrument Sans used: " + str(ok3))

NAVY = (10, 15, 44)
BLUE = (91, 124, 255)
LIGHT_BLUE = (125, 155, 255)
GOLD = (212, 175, 55)
MUTED = (190, 198, 233)
WHITE = (238, 241, 255)

W, H = 1200, 630
base = Image.new("RGBA", (W, H), NAVY + (255,))

glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse((-200, -250, 600, 450), fill=(47, 91, 255, 110))
gd.ellipse((650, 250, 1450, 950), fill=(139, 61, 255, 90))
glow = glow.filter(ImageFilter.GaussianBlur(110))
base = Image.alpha_composite(base, glow)

draw = ImageDraw.Draw(base)

x = 80
draw.text((x, 140), "A. Mensah", font=logo_font, fill=WHITE)
logo_w = draw.textlength("A. Mensah ", font=logo_font)
draw.text((x + logo_w, 140), "Tech", font=logo_font, fill=BLUE)

draw.rectangle((x, 268, x + 70, 272), fill=GOLD)

draw.text((x, 305), "Software Developer &", font=tag_font, fill=LIGHT_BLUE)
draw.text((x, 358), "Digital Growth Specialist", font=tag_font, fill=LIGHT_BLUE)
draw.text((x, 445), "Websites, Mobile Apps & Social Media Growth", font=sub_font, fill=MUTED)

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

S = 512
fav = Image.new("RGBA", (S, S), (0, 0, 0, 0))
fd = ImageDraw.Draw(fav)
fd.rounded_rectangle((0, 0, S, S), radius=110, fill=NAVY)
fd.rounded_rectangle((0, 0, S, S), radius=110, outline=GOLD, width=10)

text = "AM"
bbox = fd.textbbox((0, 0), text, font=fav_font)
tw = bbox[2] - bbox[0]
th = bbox[3] - bbox[1]
fd.text(((S - tw) / 2 - bbox[0], (S - th) / 2 - bbox[1] - 18), text, font=fav_font, fill=WHITE)
fd.rectangle((S / 2 - 60, 400, S / 2 + 60, 410), fill=GOLD)

fav.save("assets/images/favicon.png")
print("assets/images/favicon.png created")
