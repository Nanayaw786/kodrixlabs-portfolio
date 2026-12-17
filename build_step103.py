import os
import re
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

backup = "../backup-before-new-fonts"
if os.path.exists(backup):
    print("Backup folder already exists, keeping the original backup.")
else:
    os.makedirs(backup + "/css")
    for p in pages:
        shutil.copyfile(p, backup + "/" + p)
    shutil.copyfile("css/style.css", backup + "/css/style.css")
    print("Backup saved in " + backup)

new_link = '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'
link_pattern = re.compile(r'<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">')

for page in pages:
    with open(page, "r", encoding="utf-8") as f:
        content = f.read()

    if "Bricolage" in content:
        print(page + ": new fonts already linked (skipped)")
        continue

    content, n = link_pattern.subn(lambda m: new_link, content, count=1)
    if n == 1:
        with open(page, "w", encoding="utf-8") as f:
            f.write(content)
        print(page + ": new fonts linked")
    else:
        print("WARNING: font link not found in " + page)

css_block = r"""

/* ===================================
   46. NEW FONTS + SPACIOUS LAYOUT
=================================== */
:root {
  --font-display: 'Bricolage Grotesque', 'Segoe UI', Arial, sans-serif;
  --font-heading: 'Instrument Sans', 'Segoe UI', Arial, sans-serif;
  --font-body: 'Instrument Sans', 'Segoe UI', Arial, sans-serif;
  --color-text-muted: #c5cbec;
}

body {
  font-family: var(--font-body);
  line-height: 1.75;
}

h1, h2, h3 {
  font-family: var(--font-display);
}

.price-card h4 {
  font-family: var(--font-display);
  font-size: 1.3rem;
  font-weight: 700;
}

h2 {
  font-size: clamp(1.85rem, 4.2vw, 3.5rem);
  font-weight: 800;
  line-height: 1.12;
  letter-spacing: -0.02em;
  margin-bottom: 28px;
}

h3 {
  font-weight: 700;
  letter-spacing: -0.01em;
}

p {
  font-size: 1.1rem;
  line-height: 1.8;
}

.logo {
  font-weight: 800;
  letter-spacing: -0.01em;
}

.hero p.eyebrow {
  font-size: clamp(1.45rem, 2.7vw, 2.35rem);
  font-weight: 800;
  letter-spacing: 0;
  line-height: 1.12;
  max-width: 680px;
}

.hero h1.hero-headline {
  font-size: clamp(1.3rem, 2.3vw, 2rem);
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: -0.01em;
  max-width: 640px;
}

.hero h1.hero-headline .highlight {
  font-style: normal;
  font-weight: 800;
}

.hero p.hero-subtext {
  font-size: 1.15rem;
  line-height: 1.85;
  max-width: 610px;
}

.stat-number,
.metric-number,
.price-amount {
  font-weight: 800;
}

.nav-links a {
  font-weight: 500;
  letter-spacing: 0.01em;
}

.btn {
  font-weight: 600;
  font-size: 1rem;
  letter-spacing: 0.01em;
  padding: 17px 34px;
}

.section-tag {
  font-weight: 700;
  letter-spacing: 0.14em;
  font-size: 0.8rem;
}

.section-subtext {
  font-size: 1.2rem;
  line-height: 1.8;
  margin-bottom: 52px;
}

.about-inner p,
.case-study-block p,
.pricing-why p,
.price-note {
  line-height: 1.85;
}

.service-card p,
.highlight-card p,
.bundle-desc {
  font-size: 1.02rem;
  line-height: 1.75;
}

.price-features li,
.easy-list li,
.case-study-block ul li {
  font-size: 1rem;
  line-height: 1.7;
}

.price-features {
  gap: 13px;
}

.form-group label {
  font-weight: 600;
  letter-spacing: 0.06em;
}

@media (min-width: 769px) {
  :root {
    --section-padding: 130px;
  }

  .services-grid {
    gap: 26px;
  }

  .service-card {
    padding: 42px 36px;
  }

  .highlight-card {
    padding: 34px 30px;
  }

  .price-card {
    padding: 38px 32px;
  }

  .pricing-block {
    margin-bottom: 96px;
  }

  .pricing-grid {
    gap: 28px;
  }

  .case-study-card {
    padding: 60px;
  }

  .case-study-block {
    margin-bottom: 52px;
  }
}

@media (max-width: 768px) {
  :root {
    --section-padding: 76px;
  }
}
"""

with open("css/style.css", "r", encoding="utf-8") as f:
    css_existing = f.read()

if "46. NEW FONTS" in css_existing:
    print("New fonts CSS already added (skipped)")
else:
    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(css_block)
    print("New fonts and spacing CSS added")

leftover = False
for page in pages:
    with open(page, "r", encoding="utf-8") as f:
        text = f.read()
    for word in ["Playfair", "Plus+Jakarta", "family=Inter"]:
        if word in text:
            leftover = True
            print("LEFT OVER in " + page + ": " + word)

if not leftover:
    print("No old font links left on any page.")
