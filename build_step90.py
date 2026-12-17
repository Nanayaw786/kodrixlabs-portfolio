import shutil

css_block = r"""

/* ===================================
   42. MOBILE POLISH
=================================== */
html, body {
  overflow-x: hidden;
  max-width: 100%;
}

img, video {
  max-width: 100%;
}

a, button {
  -webkit-tap-highlight-color: transparent;
  touch-action: manipulation;
}

.btn-secondary {
  background: rgba(255, 255, 255, 0.06);
  border-color: rgba(255, 255, 255, 0.28);
  color: #ffffff;
}

.btn-secondary:hover {
  background: rgba(255, 255, 255, 0.12);
}

/* Tablet and below */
@media (max-width: 1000px) {
  .hero-3d.has-photo {
    width: min(320px, 78vw);
    height: auto;
    aspect-ratio: 4 / 5;
    margin: 0 auto 28px;
  }
}

@media (max-width: 860px) {
  .nav-links {
    max-height: calc(100vh - 100px);
    overflow-y: auto;
  }

  .nav-links a {
    padding: 16px 0;
    font-size: 1.05rem;
  }

  .nav-toggle {
    width: 44px;
    height: 44px;
    padding: 0 9px;
    justify-content: center;
  }

  .nav-toggle.active span:nth-child(1) {
    transform: translateY(7px) rotate(45deg);
  }

  .nav-toggle.active span:nth-child(2) {
    opacity: 0;
  }

  .nav-toggle.active span:nth-child(3) {
    transform: translateY(-7px) rotate(-45deg);
  }

  .hero {
    padding-top: 104px;
    padding-bottom: 56px;
  }

  .hero-cta {
    flex-direction: column;
    align-items: stretch;
    gap: 12px;
    margin-bottom: 40px;
  }

  .hero-cta .btn {
    width: 100%;
    max-width: none;
    padding: 17px 24px;
  }

  .hero::before {
    width: 240px;
    height: 240px;
    filter: blur(45px);
  }

  .hero::after {
    width: 200px;
    height: 200px;
    filter: blur(45px);
  }
}

@media (max-width: 768px) {
  :root {
    --section-padding: 64px;
  }

  .section-subtext {
    margin-bottom: 32px;
  }

  .service-card {
    min-height: 0;
    padding: 26px 22px;
    border-radius: 20px;
  }

  .price-card {
    padding: 28px 22px;
  }

  .price-amount {
    font-size: 1.45rem;
  }
}

/* Phones */
@media (max-width: 700px) {
  .hero-stats {
    grid-template-columns: 1fr;
    gap: 12px;
  }

  .stat {
    flex-direction: row;
    align-items: center;
    justify-content: space-between;
    padding: 18px 20px;
    border-radius: 18px;
  }

  .stat-number {
    font-size: 1.6rem;
    margin-bottom: 0;
  }

  .stat-label {
    font-size: 0.9rem;
    text-align: right;
  }

  .footer {
    padding-bottom: 96px;
  }

  .contact-fab-wrapper {
    right: 16px;
    bottom: 16px;
  }

  .lightbox-image {
    max-width: 94vw;
    max-height: 78vh;
  }

  .lightbox-prev,
  .lightbox-next {
    width: 44px;
    height: 44px;
    padding: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2rem;
    line-height: 1;
    background: rgba(0, 0, 0, 0.45);
    border-radius: 50%;
  }

  .lightbox-prev {
    left: 8px;
  }

  .lightbox-next {
    right: 8px;
  }

  .lightbox-close {
    top: 10px;
    right: 12px;
    width: 44px;
    height: 44px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2rem;
    background: rgba(0, 0, 0, 0.45);
    border-radius: 50%;
  }
}

@media (max-width: 600px) {
  .case-study-card {
    padding: 22px 16px;
    border-radius: 20px;
  }

  .case-study-header h3 {
    font-size: 1.25rem;
  }

  .metrics-grid {
    gap: 10px;
  }

  .metric {
    padding: 16px 8px;
  }

  .metric-number {
    font-size: 1.35rem;
  }

  .metric-label {
    font-size: 0.76rem;
  }

  .screenshot-placeholders {
    grid-template-columns: repeat(2, 1fr);
    gap: 10px;
  }

  .lessons-block {
    padding: 20px 18px;
  }

  .top-content-list li {
    padding: 14px 16px;
  }

  .contact-form-card {
    padding: 26px 18px;
    border-radius: 20px;
  }

  .quote-modal {
    align-items: flex-end;
    padding: 0;
  }

  .quote-modal-inner {
    max-width: none;
    border-radius: 24px 24px 0 0;
    padding: 30px 20px 34px;
    max-height: 92vh;
  }

  .quote-modal.active .quote-modal-inner {
    animation: sheetUp 0.3s ease;
  }

  .quote-modal-close {
    top: 10px;
    right: 12px;
    width: 44px;
    height: 44px;
    font-size: 2rem;
  }
}

@keyframes sheetUp {
  from {
    transform: translateY(60px);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

@media (max-width: 560px) {
  .portfolio-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
  }
}

@media (max-width: 480px) {
  .hero p.eyebrow {
    font-size: 1.3rem;
  }

  .hero h1.hero-headline {
    font-size: 1.2rem;
  }

  .hero p.hero-subtext {
    font-size: 1rem;
  }

  .hero-3d.has-photo {
    width: min(270px, 74vw);
    margin-bottom: 22px;
  }

  h2 {
    font-size: 1.6rem;
  }
}

@media (max-width: 340px) {
  .portfolio-grid {
    grid-template-columns: 1fr;
  }
}

/* No sticky hover effects on touch screens */
@media (hover: none) {
  .price-card:hover,
  .service-card:hover,
  .highlight-card:hover,
  .metric:hover,
  .tool-item:hover,
  .portfolio-item:hover,
  .screenshot-box:hover,
  .skill-pill:hover {
    transform: none;
  }

  .portfolio-item:hover .portfolio-image img {
    transform: none;
  }
}
"""

js_block = r"""

// ===================================
// 14. MOBILE POLISH
// ===================================
(function () {
  // Close the mobile menu when tapping outside it
  var navLinksEl = document.getElementById('navLinks');
  var navToggleEl = document.getElementById('navToggle');

  if (navLinksEl && navToggleEl) {
    document.addEventListener('click', function (e) {
      if (
        navLinksEl.classList.contains('open') &&
        !navLinksEl.contains(e.target) &&
        !navToggleEl.contains(e.target)
      ) {
        navLinksEl.classList.remove('open');
        navToggleEl.classList.remove('active');
      }
    });
  }

  // Swipe left or right in the image viewer
  var lightboxEl = document.getElementById('lightbox');

  if (lightboxEl) {
    var startX = 0;
    var startY = 0;

    lightboxEl.addEventListener('touchstart', function (e) {
      startX = e.changedTouches[0].clientX;
      startY = e.changedTouches[0].clientY;
    }, { passive: true });

    lightboxEl.addEventListener('touchend', function (e) {
      var dx = e.changedTouches[0].clientX - startX;
      var dy = e.changedTouches[0].clientY - startY;

      if (Math.abs(dx) < 50 || Math.abs(dx) < Math.abs(dy)) {
        return;
      }

      var btn = document.getElementById(dx < 0 ? 'lightboxNext' : 'lightboxPrev');
      if (btn) {
        btn.click();
      }
    }, { passive: true });
  }
})();
"""

with open("css/style.css", "r", encoding="utf-8") as f:
    css_existing = f.read()

if "42. MOBILE POLISH" in css_existing:
    print("Mobile polish already added (skipped)")
else:
    shutil.copyfile("css/style.css", "css/style.css.bak8")
    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(css_block)
    with open("js/main.js", "a", encoding="utf-8") as f:
        f.write(js_block)
    print("Mobile CSS and JavaScript added. Backup saved as css/style.css.bak8")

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

viewport = '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
theme_color = '<meta name="theme-color" content="#0a0f2c">'

for page in pages:
    with open(page, "r", encoding="utf-8") as f:
        content = f.read()

    if "theme-color" in content:
        print(page + ": theme color already set (skipped)")
        continue

    if viewport in content:
        content = content.replace(viewport, viewport + "\n" + theme_color, 1)
        with open(page, "w", encoding="utf-8") as f:
            f.write(content)
        print(page + ": theme color added")
    else:
        print("WARNING: viewport tag not found in " + page)
