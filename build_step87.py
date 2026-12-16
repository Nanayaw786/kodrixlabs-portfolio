import shutil

with open("js/main.js", "r", encoding="utf-8") as f:
    js_existing = f.read()

with open("css/style.css", "r", encoding="utf-8") as f:
    css_existing = f.read()

if "13. HERO PHOTO" not in js_existing:
    print("The hero photo isn't added yet. Run python build_step86.py first, then run this again.")
elif "39. HERO PHOTO BOX" in css_existing:
    print("Box shape already applied (skipped)")
else:
    shutil.copyfile("css/style.css", "css/style.css.bak5")

    box_css = r"""

/* ===================================
   39. HERO PHOTO BOX
=================================== */
.hero-photo {
  inset: 7% 21%;
  border-radius: 26px;
  border: 3px solid var(--color-gold);
  box-shadow: 0 0 0 8px rgba(212, 175, 55, 0.12), 0 0 70px rgba(91, 124, 255, 0.5), 0 24px 60px rgba(0, 0, 0, 0.5);
}

.hero-photo img {
  object-position: center 20%;
}

@media (max-width: 1000px) {
  .hero-3d.has-photo {
    width: 270px;
    height: 340px;
  }
}
"""

    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(box_css)

    print("Photo is now a box. Backup saved as css/style.css.bak5")
