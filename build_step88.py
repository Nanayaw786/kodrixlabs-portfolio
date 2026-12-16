import shutil

with open("js/main.js", "r", encoding="utf-8") as f:
    js_existing = f.read()

with open("css/style.css", "r", encoding="utf-8") as f:
    css_existing = f.read()

if "13. HERO PHOTO" not in js_existing:
    print("The hero photo isn't added yet. Run python build_step86.py first, then run this again.")
elif "40. BIG PHOTO" in css_existing:
    print("Big photo already applied (skipped)")
else:
    shutil.copyfile("css/style.css", "css/style.css.bak6")

    big_css = r"""

/* ===================================
   40. BIG PHOTO, NO RINGS
=================================== */
.hero-3d.has-photo .hero-ring {
  display: none;
}

.hero-photo {
  inset: 0;
  border-radius: 28px;
}

@media (min-width: 1001px) {
  .hero-3d.has-photo {
    width: 460px;
    height: 580px;
    top: 120px;
    right: 4%;
    margin-top: 0;
    opacity: 1;
  }
}

@media (min-width: 1001px) and (max-width: 1180px) {
  .hero-3d.has-photo {
    width: 380px;
    height: 480px;
    right: 2%;
  }
}

@media (max-width: 1000px) {
  .hero-3d.has-photo {
    width: min(340px, 82vw);
    height: 430px;
  }
}
"""

    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(big_css)

    print("Photo is now big and the rings are removed. Backup saved as css/style.css.bak6")
