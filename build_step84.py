import shutil

shutil.copyfile("css/style.css", "css/style.css.bak3")

full_width_css = r"""

/* ===================================
   37. FULL WIDTH LAYOUT
=================================== */
.container {
  max-width: none;
  padding-left: clamp(20px, 4vw, 64px);
  padding-right: clamp(20px, 4vw, 64px);
}

.navbar {
  width: calc(100% - 48px);
}

.hero .hero-inner {
  max-width: none;
}

.about-inner {
  max-width: none;
  display: grid;
  grid-template-columns: 1fr 1fr;
  column-gap: 64px;
}

.about-inner > .section-tag {
  grid-column: 1 / -1;
  justify-self: start;
}

.about-inner > h2,
.about-inner > .about-highlights {
  grid-column: 1 / -1;
}

.services h2 {
  max-width: none;
}

.section-subtext {
  max-width: 900px;
}

.contact-inner {
  max-width: 900px;
}

.contact-form-card {
  max-width: 760px;
}

@media (max-width: 860px) {
  .navbar {
    width: calc(100% - 20px);
  }

  .about-inner {
    grid-template-columns: 1fr;
  }
}
"""

with open("css/style.css", "r", encoding="utf-8") as f:
    existing = f.read()

if "37. FULL WIDTH LAYOUT" in existing:
    print("Full width layout already added (skipped)")
else:
    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(full_width_css)
    print("Full width layout added successfully. Backup saved as css/style.css.bak3")
