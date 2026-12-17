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

# ---------- Backup (outside the project so it never goes live) ----------
backup = "../backup-before-we"
if os.path.exists(backup):
    print("Backup folder already exists, keeping the original backup.")
else:
    os.makedirs(backup + "/js")
    os.makedirs(backup + "/css")
    for p in pages:
        shutil.copyfile(p, backup + "/" + p)
    shutil.copyfile("js/main.js", backup + "/js/main.js")
    shutil.copyfile("css/style.css", backup + "/css/style.css")
    print("Backup saved in " + backup)

# ---------- "We" wording ----------
def flex(phrase):
    words = phrase.split()
    body = r"\s+".join(re.escape(w) for w in words)
    start = r"\b" if phrase[0].isalnum() else ""
    end = r"\b" if phrase[-1].isalnum() else ""
    return start + body + end

replacements = [
    ("I build the product. Then I build the audience for it.",
     "We build the product. Then we build the audience for it."),
    ("I'm Samuel Annane Mensah, a Ghana-based Software Developer and Digital Growth Specialist working remotely with clients across the globe. I design and build websites and mobile apps from the ground up,",
     "We're A. Mensah Tech, a Ghana-based team of software developers and digital growth specialists, led by Samuel Annane Mensah, working remotely with clients across the globe. We design and build websites and mobile apps from the ground up,"),
    ("I'm Samuel Annane Mensah. I design and build websites and mobile apps,",
     "We're A. Mensah Tech, led by Samuel Annane Mensah. We design and build websites and mobile apps,"),
    ("I do both, so nothing gets lost in translation",
     "we do both, so nothing gets lost in translation"),
    ("I build the", "We build the"),
    ("I remove that handoff entirely", "we remove that handoff entirely"),
    ("On the technical side, I build web platforms,", "On the technical side, we build web platforms,"),
    ("I've taken accounts from zero", "we've taken accounts from zero"),
    ("I also bring graphic design into everything I make,", "We also bring graphic design into everything we make,"),
    ("I develop the product and grow its audience", "We develop the product and grow its audience"),
    ("one person, full ownership", "one team, full ownership"),
    ("What I bring to the table", "What we bring to the table"),
    ("Tools I Use", "Tools We Use"),
    ("My toolkit", "Our toolkit"),
    ("A look at my work", "A look at our work"),
    ("Tell me about your project", "Tell us about your project"),
    ("View My Results", "View Our Results"),
    ("Hire Me", "Hire Us"),
    ("the person building your website is the same person running your ads",
     "the team building your website is the same team running your ads"),
    ("built and marketed by one developer at", "built and marketed by one team at"),
]

for page in pages:
    with open(page, "r", encoding="utf-8") as f:
        content = f.read()
    total = 0
    for old, new in replacements:
        content, n = re.subn(flex(old), lambda m, new=new: new, content)
        total += n
    with open(page, "w", encoding="utf-8") as f:
        f.write(content)
    print(page + ": " + str(total) + " change(s)")

# ---------- Messages inside main.js ----------
with open("js/main.js", "r", encoding="utf-8") as f:
    js = f.read()

for old, new in [("I'll get back to you soon", "we'll get back to you soon"),
                 ("email me directly", "email us directly")]:
    n = js.count(old)
    js = js.replace(old, new)
    print("main.js: " + str(n) + " change(s) for: " + old)

with open("js/main.js", "w", encoding="utf-8") as f:
    f.write(js)

# ---------- Portfolio grid + mobile menu animation ----------
css_block = r"""

/* ===================================
   43. MOBILE MENU ANIMATION + 4 COLUMN PORTFOLIO
=================================== */
.portfolio-grid {
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
}

@media (max-width: 1100px) {
  .portfolio-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 800px) {
  .portfolio-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
  }
}

@media (max-width: 340px) {
  .portfolio-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 860px) {
  .nav-links {
    transform: translateX(112%);
    opacity: 0;
    visibility: hidden;
    transition: transform 0.5s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.3s ease, visibility 0s linear 0.5s;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.5);
  }

  .nav-links.open {
    transform: translateX(0);
    opacity: 1;
    visibility: visible;
    transition: transform 0.5s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.3s ease, visibility 0s;
  }

  .nav-links a {
    opacity: 0;
    transform: translateX(28px);
    transition: opacity 0.35s ease, transform 0.35s ease, color 0.2s ease, background-color 0.2s ease;
  }

  .nav-links.open a {
    opacity: 1;
    transform: translateX(0);
  }

  .nav-links.open a:nth-child(1) { transition-delay: 0.12s; }
  .nav-links.open a:nth-child(2) { transition-delay: 0.17s; }
  .nav-links.open a:nth-child(3) { transition-delay: 0.22s; }
  .nav-links.open a:nth-child(4) { transition-delay: 0.27s; }
  .nav-links.open a:nth-child(5) { transition-delay: 0.32s; }
  .nav-links.open a:nth-child(6) { transition-delay: 0.37s; }
  .nav-links.open a:nth-child(7) { transition-delay: 0.42s; }
  .nav-links.open a:nth-child(8) { transition-delay: 0.47s; }
}
"""

with open("css/style.css", "r", encoding="utf-8") as f:
    css_existing = f.read()

if "43. MOBILE MENU ANIMATION" in css_existing:
    print("Grid and menu CSS already added (skipped)")
else:
    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(css_block)
    print("Grid and menu CSS added")

# ---------- Check for any first-person wording left ----------
pattern = re.compile(r"\b(I|my|My|me|Me)\b")
found = False
for page in pages:
    with open(page, "r", encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"<script.*?</script>", "", text, flags=re.S)
    hits = list(pattern.finditer(text))[:10]
    for m in hits:
        found = True
        snippet = " ".join(text[max(0, m.start() - 35):m.end() + 35].split())
        print("LEFT OVER in " + page + ": " + snippet.encode("ascii", "replace").decode())

if not found:
    print("No first-person wording left on any page.")
