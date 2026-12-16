css_block = r"""

/* ===================================
   34. 3D EFFECTS + LUXURY POLISH
=================================== */
:root {
  --color-gold: #d4af37;
  --color-gold-light: #f1d98a;
}

/* Gold line under section headings */
section h2::after {
  content: '';
  display: block;
  width: 56px;
  height: 3px;
  margin-top: 14px;
  border-radius: 3px;
  background: linear-gradient(90deg, var(--color-gold), var(--color-gold-light));
}

.skills h2::after,
.tools h2::after,
.contact h2::after {
  margin-left: auto;
  margin-right: auto;
}

/* Gold badges */
.price-badge {
  background: linear-gradient(135deg, var(--color-gold), var(--color-gold-light));
  color: #1a1405;
  box-shadow: 0 4px 14px rgba(212, 175, 55, 0.35);
}

/* 3D tilt cards */
.tilt-card {
  position: relative;
  transform-style: preserve-3d;
  will-change: transform;
}

.tilt-card::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: inherit;
  pointer-events: none;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: radial-gradient(circle at var(--mx, 50%) var(--my, 50%), rgba(255, 255, 255, 0.22), transparent 55%);
  z-index: 2;
}

.tilt-card:hover::after {
  opacity: 1;
}

/* 3D hero scene */
.hero-3d {
  position: absolute;
  right: 7%;
  top: 50%;
  width: 340px;
  height: 340px;
  margin-top: -170px;
  perspective: 1100px;
  pointer-events: none;
  z-index: 0;
  opacity: 0.38;
  transform: translate3d(var(--px, 0px), var(--py, 0px), 0);
  transition: transform 0.4s ease-out;
}

.hero-3d-core {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 90px;
  height: 90px;
  margin: -45px 0 0 -45px;
  border-radius: 50%;
  background: radial-gradient(circle at 30% 30%, #ffffff, #7d9bff 40%, #2f5bff 75%);
  box-shadow: 0 0 60px rgba(125, 155, 255, 0.8);
  animation: corePulse 4s ease-in-out infinite;
}

.hero-ring {
  position: absolute;
  inset: 0;
  border-radius: 50%;
  border: 2px solid rgba(125, 155, 255, 0.7);
}

.hero-ring.ring-a {
  animation: ringSpinA 16s linear infinite;
}

.hero-ring.ring-b {
  inset: 34px;
  border-color: rgba(52, 211, 153, 0.65);
  animation: ringSpinB 20s linear infinite;
}

.hero-ring.ring-c {
  inset: 70px;
  border-color: rgba(212, 175, 55, 0.8);
  animation: ringSpinC 12s linear infinite;
}

@keyframes ringSpinA {
  from { transform: rotateY(25deg) rotateX(0deg); }
  to { transform: rotateY(25deg) rotateX(360deg); }
}

@keyframes ringSpinB {
  from { transform: rotateX(25deg) rotateY(360deg); }
  to { transform: rotateX(25deg) rotateY(0deg); }
}

@keyframes ringSpinC {
  from { transform: rotateZ(60deg) rotateX(0deg); }
  to { transform: rotateZ(60deg) rotateX(360deg); }
}

@keyframes corePulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.12); }
}

@media (max-width: 1000px) {
  .hero-3d {
    display: none;
  }
}
"""

js_block = r"""

// ===================================
// 12. 3D EFFECTS
// ===================================
(function () {
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var canHover = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  if (reduceMotion) {
    return;
  }

  // 3D hero scene
  var hero = document.querySelector('.hero');
  if (hero) {
    var scene = document.createElement('div');
    scene.className = 'hero-3d';
    scene.innerHTML = '<div class="hero-3d-core"></div><div class="hero-ring ring-a"></div><div class="hero-ring ring-b"></div><div class="hero-ring ring-c"></div>';
    hero.appendChild(scene);

    if (canHover) {
      hero.addEventListener('mousemove', function (e) {
        var rect = hero.getBoundingClientRect();
        var px = ((e.clientX - rect.left) / rect.width - 0.5) * 40;
        var py = ((e.clientY - rect.top) / rect.height - 0.5) * 40;
        scene.style.setProperty('--px', px.toFixed(1) + 'px');
        scene.style.setProperty('--py', py.toFixed(1) + 'px');
      });
    }
  }

  // 3D tilt cards
  if (!canHover) {
    return;
  }

  var cardSelector = '.price-card, .service-card, .highlight-card, .metric, .tool-item, .portfolio-item, .screenshot-box';

  document.querySelectorAll(cardSelector).forEach(function (card) {
    card.classList.add('tilt-card');

    card.addEventListener('mouseenter', function () {
      card.style.transition = 'transform 0.12s ease-out, box-shadow 0.3s ease, opacity 0.6s ease';
    });

    card.addEventListener('mousemove', function (e) {
      var rect = card.getBoundingClientRect();
      var x = (e.clientX - rect.left) / rect.width;
      var y = (e.clientY - rect.top) / rect.height;
      var rotY = (x - 0.5) * 14;
      var rotX = (0.5 - y) * 14;

      card.style.transform = 'perspective(900px) rotateX(' + rotX.toFixed(2) + 'deg) rotateY(' + rotY.toFixed(2) + 'deg) translateY(-6px) scale(1.02)';
      card.style.setProperty('--mx', (x * 100).toFixed(1) + '%');
      card.style.setProperty('--my', (y * 100).toFixed(1) + '%');
    });

    card.addEventListener('mouseleave', function () {
      card.style.transition = 'transform 0.6s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.3s ease, opacity 0.6s ease';
      card.style.transform = '';
    });
  });
})();
"""

with open("css/style.css", "r", encoding="utf-8") as f:
    css_existing = f.read()

if "3D EFFECTS + LUXURY POLISH" in css_existing:
    print("3D effects already added (skipped)")
else:
    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(css_block)
    with open("js/main.js", "a", encoding="utf-8") as f:
        f.write(js_block)
    print("3D effects and luxury polish added successfully")
