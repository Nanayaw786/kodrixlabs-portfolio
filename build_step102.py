import os
import shutil

pages = [
    "index.html",
    "about.html",
    "services.html",
    "pricing.html",
    "skills.html",
    "case-studies.html",
    "portfolio.html",
    "contact.html",
]

backup = "../backup-before-fonts"
if os.path.exists(backup):
    print("Backup folder already exists, keeping the original backup.")
else:
    os.makedirs(backup + "/css")
    for p in pages:
        shutil.copyfile(p, backup + "/" + p)
    shutil.copyfile("css/style.css", backup + "/css/style.css")
    print("Backup saved in " + backup)

old_link = "family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap"
new_link = "family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;0,800;0,900;1,600;1,700&display=swap"

for page in pages:
    with open(page, "r", encoding="utf-8") as f:
        content = f.read()

    if "Playfair" in content:
        print(page + ": font already linked (skipped)")
        continue

    if old_link in content:
        content = content.replace(old_link, new_link, 1)
        with open(page, "w", encoding="utf-8") as f:
            f.write(content)
        print(page + ": Playfair Display linked")
    else:
        print("WARNING: font link not found in " + page)

css_block = r"""

/* ===================================
   45. LUXURY FONTS
=================================== */
:root {
  --font-display: 'Playfair Display', Georgia, 'Times New Roman', serif;
}

h1, h2,
.logo,
.hero p.eyebrow,
.hero h1.hero-headline,
.pricing-block-title,
.case-study-header h3,
#quoteModalTitle {
  font-family: var(--font-display);
}

h1, h2 {
  letter-spacing: -0.01em;
  font-weight: 800;
}

.logo {
  font-size: 1.45rem;
  font-weight: 800;
  letter-spacing: 0;
}

.hero p.eyebrow {
  font-size: clamp(1.4rem, 2.4vw, 2rem);
  font-weight: 900;
  letter-spacing: 0.02em;
  line-height: 1.2;
}

.hero h1.hero-headline {
  font-weight: 700;
  letter-spacing: -0.005em;
}

.hero h1.hero-headline .highlight {
  font-style: italic;
}

.stat-number,
.metric-number,
.price-amount {
  font-family: var(--font-display);
  font-variant-numeric: lining-nums;
  font-weight: 800;
  letter-spacing: 0;
}

.pricing-block-title,
.case-study-header h3 {
  font-weight: 700;
  letter-spacing: 0;
}

@media (max-width: 480px) {
  .hero p.eyebrow {
    font-size: 1.15rem;
  }
}
"""

with open("css/style.css", "r", encoding="utf-8") as f:
    css_existing = f.read()

if "45. LUXURY FONTS" in css_existing:
    print("Luxury fonts CSS already added (skipped)")
else:
    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(css_block)
    print("Luxury fonts CSS added")
