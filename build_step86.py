import os
import shutil

photo = None
for name in ["samuel.jpg", "samuel.jpeg", "samuel.png", "samuel.webp"]:
    if os.path.exists("assets/images/" + name):
        photo = name
        break

if photo is None:
    print("No photo found. Put your photo in assets/images and name it samuel.jpg or samuel.png, then run this again.")
else:
    with open("js/main.js", "r", encoding="utf-8") as f:
        js_existing = f.read()

    if "13. HERO PHOTO" in js_existing:
        print("Hero photo already added (skipped)")
    else:
        shutil.copyfile("css/style.css", "css/style.css.bak4")

        css_block = r"""

/* ===================================
   38. HERO PHOTO
=================================== */
.hero-3d.has-photo {
  opacity: 1;
}

.hero-3d.has-photo .ring-b {
  inset: 7.7%;
}

.hero-3d.has-photo .ring-c {
  inset: 15.9%;
}

.hero-photo {
  position: absolute;
  inset: 20.5%;
  border-radius: 50%;
  overflow: hidden;
  border: 3px solid var(--color-gold);
  box-shadow: 0 0 0 6px rgba(212, 175, 55, 0.15), 0 0 70px rgba(91, 124, 255, 0.55), 0 20px 50px rgba(0, 0, 0, 0.45);
  animation: photoFloat 6s ease-in-out infinite;
  z-index: 2;
}

.hero-photo img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center top;
  display: block;
}

@keyframes photoFloat {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-12px); }
}

@media (max-width: 1000px) {
  .hero {
    display: flex;
    flex-direction: column;
    align-items: center;
  }

  .hero .hero-inner {
    width: 100%;
  }

  .hero-3d.has-photo {
    display: block;
    position: relative;
    right: auto;
    top: auto;
    margin: 0 auto 30px;
    width: 280px;
    height: 280px;
    order: -1;
  }
}
"""

        js_block = r"""

// ===================================
// 13. HERO PHOTO
// ===================================
(function () {
  var hero = document.querySelector('.hero');
  if (!hero) {
    return;
  }

  var scene = hero.querySelector('.hero-3d');
  if (!scene) {
    scene = document.createElement('div');
    scene.className = 'hero-3d';
    hero.appendChild(scene);
  }

  scene.classList.add('has-photo');
  scene.innerHTML = '<div class="hero-ring ring-a"></div><div class="hero-ring ring-b"></div><div class="hero-ring ring-c"></div><div class="hero-photo"><img src="assets/images/__PHOTO__" alt="Samuel Annane Mensah"></div>';
})();
"""
        js_block = js_block.replace("__PHOTO__", photo)

        with open("css/style.css", "a", encoding="utf-8") as f:
            f.write(css_block)
        with open("js/main.js", "a", encoding="utf-8") as f:
            f.write(js_block)

        print("Hero photo added using assets/images/" + photo)
