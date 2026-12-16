import os
import shutil

with open("css/style.css", "r", encoding="utf-8") as f:
    content = f.read()

if "Deep navy" not in content and os.path.exists("css/style.css.bak"):
    shutil.copyfile("css/style.css.bak", "css/style.css")
    with open("css/style.css", "r", encoding="utf-8") as f:
        content = f.read()
    print("Dark theme restored from backup first.")

layout_css = r"""

/* ===================================
   36. FRESH LAYOUT
=================================== */

/* Floating pill navbar */
.navbar {
  top: 14px;
  left: 0;
  right: 0;
  width: min(1140px, calc(100% - 32px));
  margin: 0 auto;
  border-radius: 100px;
  background: rgba(10, 15, 44, 0.55);
  border: 1px solid rgba(255, 255, 255, 0.12);
  -webkit-backdrop-filter: blur(18px);
  backdrop-filter: blur(18px);
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.35);
}

.navbar.scrolled {
  border: 1px solid rgba(255, 255, 255, 0.18);
  box-shadow: 0 14px 44px rgba(0, 0, 0, 0.45);
}

.navbar .navbar-inner {
  max-width: none;
  height: 66px;
  padding: 0 14px 0 30px;
}

.nav-cta {
  border-radius: 100px;
  padding: 11px 26px;
}

/* Split hero */
.hero {
  padding-top: 170px;
  padding-bottom: 90px;
}

.hero .hero-inner {
  max-width: 1180px;
  text-align: left;
  margin: 0 auto;
}

.hero p.eyebrow {
  position: static;
  width: auto;
  left: auto;
  right: auto;
  margin: 0 0 20px;
  padding: 0;
  max-width: 620px;
  text-align: left;
  font-size: clamp(1.5rem, 2.6vw, 2.2rem);
  line-height: 1.15;
}

.hero h1.hero-headline {
  position: static;
  width: auto;
  left: auto;
  right: auto;
  margin: 0 0 22px;
  padding: 0;
  max-width: 560px;
  text-align: left;
  font-size: clamp(1.3rem, 2.1vw, 1.75rem);
  line-height: 1.3;
}

.hero p.hero-subtext {
  position: static;
  width: auto;
  left: auto;
  right: auto;
  margin: 0 0 36px;
  padding: 0;
  max-width: 540px;
  text-align: left;
  font-size: 1.1rem;
  line-height: 1.65;
}

.hero-cta {
  justify-content: flex-start;
  margin-bottom: 70px;
}

.hero-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
  justify-content: stretch;
  padding-top: 0;
  border-top: none;
}

.stat {
  align-items: flex-start;
  padding: 24px 26px;
  border-radius: 22px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.12);
}

.stat-number {
  color: var(--color-gold-light);
}

.hero-3d {
  right: 5%;
  top: 46%;
  width: 440px;
  height: 440px;
  margin-top: -220px;
  opacity: 0.8;
}

@media (max-width: 1180px) {
  .hero-3d {
    right: 2%;
    width: 340px;
    height: 340px;
    margin-top: -170px;
    opacity: 0.55;
  }
}

/* Bento services grid */
.services-grid {
  counter-reset: svc;
  gap: 22px;
}

.service-card {
  counter-increment: svc;
  border-radius: 24px;
  padding: 34px 30px;
  min-height: 200px;
}

.service-card::before {
  content: counter(svc, decimal-leading-zero);
  display: block;
  font-family: var(--font-heading);
  font-size: 0.85rem;
  font-weight: 800;
  letter-spacing: 0.14em;
  color: var(--color-gold);
  margin-bottom: 18px;
}

@media (min-width: 1025px) {
  .service-card:nth-child(1),
  .service-card:nth-child(5),
  .service-card:nth-child(7),
  .service-card:nth-child(8) {
    grid-column: span 2;
  }

  .service-card:nth-child(1),
  .service-card:nth-child(5),
  .service-card:nth-child(8) {
    background: linear-gradient(135deg, rgba(91, 124, 255, 0.22), rgba(124, 92, 255, 0.12));
  }
}

/* Mobile */
@media (max-width: 860px) {
  .navbar {
    top: 10px;
    width: calc(100% - 20px);
    border-radius: 28px;
  }

  .navbar .navbar-inner {
    height: 60px;
    padding: 0 18px;
  }

  .nav-links {
    top: 72px;
    left: 0;
    width: 100%;
    border-radius: 22px;
    border: 1px solid rgba(255, 255, 255, 0.14);
    padding: 10px 22px 22px;
  }

  .hero {
    padding-top: 120px;
    padding-bottom: 60px;
  }

  .hero-cta {
    align-items: flex-start;
  }
}

@media (max-width: 700px) {
  .hero-stats {
    grid-template-columns: 1fr;
  }
}
"""

if "36. FRESH LAYOUT" in content:
    print("Fresh layout already added (skipped)")
else:
    shutil.copyfile("css/style.css", "css/style.css.bak2")
    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(layout_css)
    print("Fresh layout added successfully. Backup saved as css/style.css.bak2")
