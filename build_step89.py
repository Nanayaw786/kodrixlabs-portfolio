import shutil

with open("css/style.css", "r", encoding="utf-8") as f:
    existing = f.read()

if "41. PHOTO SPACING" in existing:
    print("Photo spacing already applied (skipped)")
else:
    shutil.copyfile("css/style.css", "css/style.css.bak7")

    spacing_css = r"""

/* ===================================
   41. PHOTO SPACING
=================================== */
.hero-stats {
  position: relative;
  z-index: 3;
}

@media (min-width: 1001px) {
  .hero-cta {
    margin-bottom: 150px;
  }
}
"""

    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(spacing_css)

    print("Photo spacing added. Backup saved as css/style.css.bak7")
