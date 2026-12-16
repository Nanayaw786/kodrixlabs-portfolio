css_block = r"""

/* ===================================
   32. EXTRA ANIMATIONS
=================================== */

/* Page fade-in and navbar drop */
body {
  animation: pageFade 0.5s ease;
}

@keyframes pageFade {
  from { opacity: 0; }
  to { opacity: 1; }
}

.navbar {
  animation: navDrop 0.6s ease backwards;
}

@keyframes navDrop {
  from { transform: translateY(-100%); }
  to { transform: translateY(0); }
}

/* Scroll progress bar */
.scroll-progress {
  position: fixed;
  top: 0;
  left: 0;
  height: 3px;
  width: 0;
  background: linear-gradient(90deg, var(--color-primary), var(--color-accent));
  z-index: 1100;
  transition: width 0.1s linear;
}

/* Floating hero blobs */
.hero::before,
.hero::after {
  content: '';
  position: absolute;
  border-radius: 50%;
  filter: blur(60px);
  pointer-events: none;
  z-index: 0;
}

.hero::before {
  width: 360px;
  height: 360px;
  background: rgba(47, 91, 255, 0.14);
  top: -80px;
  left: -80px;
  animation: floatBlob 12s ease-in-out infinite;
}

.hero::after {
  width: 300px;
  height: 300px;
  background: rgba(16, 185, 129, 0.14);
  bottom: -60px;
  right: -60px;
  animation: floatBlob 14s ease-in-out infinite reverse;
}

.hero-inner {
  position: relative;
  z-index: 1;
}

@keyframes floatBlob {
  0%, 100% { transform: translate(0, 0) scale(1); }
  50% { transform: translate(40px, 30px) scale(1.15); }
}

/* Shimmering headline highlight */
.hero h1.hero-headline .highlight {
  background: linear-gradient(90deg, var(--color-primary), var(--color-accent), var(--color-primary));
  background-size: 200% auto;
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
  color: transparent;
  animation: shimmerText 5s linear infinite;
}

@keyframes shimmerText {
  to { background-position: 200% center; }
}

/* Button shine on hover */
.btn-primary {
  position: relative;
  overflow: hidden;
}

.btn-primary::after {
  content: '';
  position: absolute;
  top: 0;
  left: -75%;
  width: 50%;
  height: 100%;
  background: linear-gradient(120deg, transparent, rgba(255, 255, 255, 0.35), transparent);
  transform: skewX(-20deg);
  pointer-events: none;
}

.btn-primary:hover::after {
  animation: btnShine 0.8s ease;
}

@keyframes btnShine {
  to { left: 130%; }
}

/* Nav underline (desktop only) */
@media (min-width: 861px) {
  .nav-links a:not(.nav-cta)::after {
    content: '';
    position: absolute;
    left: 0;
    bottom: -6px;
    width: 0;
    height: 2px;
    background: var(--color-primary);
    transition: width 0.3s ease;
  }

  .nav-links a:not(.nav-cta):hover::after {
    width: 100%;
  }
}

/* Floating contact button pulse */
.contact-fab-main {
  animation: fabPulse 2.6s infinite;
}

@keyframes fabPulse {
  0% { box-shadow: 0 0 0 0 rgba(47, 91, 255, 0.45); }
  70% { box-shadow: 0 0 0 16px rgba(47, 91, 255, 0); }
  100% { box-shadow: 0 0 0 0 rgba(47, 91, 255, 0); }
}

/* Scroll reveal */
.reveal {
  opacity: 0;
  transform: translateY(30px);
  transition: opacity 0.7s ease, transform 0.7s cubic-bezier(0.22, 1, 0.36, 1);
}

.reveal.in-view {
  opacity: 1;
  transform: translateY(0);
}

/* Respect reduced-motion settings */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }

  .reveal {
    opacity: 1;
    transform: none;
  }
}
"""

js_block = r"""

// ===================================
// 11. EXTRA ANIMATIONS
// ===================================
(function () {
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Scroll progress bar
  var bar = document.createElement('div');
  bar.className = 'scroll-progress';
  document.body.appendChild(bar);

  function updateProgress() {
    var scrollTop = window.scrollY || document.documentElement.scrollTop;
    var height = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.width = (height > 0 ? (scrollTop / height) * 100 : 0) + '%';
  }

  window.addEventListener('scroll', updateProgress);
  updateProgress();

  if (!('IntersectionObserver' in window) || reduceMotion) {
    return;
  }

  // Scroll reveal with stagger
  var revealSelector = '.section-tag, section h2, .section-subtext, .pricing-why, .pricing-block-title, .price-card, .easy-list li, .price-note, .price-disclaimer, .contact-form-card, .contact-details, .about-inner > p, .case-study-header, .lessons-block';

  var targets = Array.prototype.filter.call(document.querySelectorAll(revealSelector), function (el) {
    return !el.closest('.hero');
  });

  targets.forEach(function (el) {
    el.classList.add('reveal');
  });

  var revealObserver = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;

      var el = entry.target;
      var index = Array.prototype.indexOf.call(el.parentNode.children, el);
      el.style.transitionDelay = Math.min(index, 6) * 80 + 'ms';
      el.classList.add('in-view');
      revealObserver.unobserve(el);

      // Clean up so hover effects behave normally afterwards
      setTimeout(function () {
        el.classList.remove('reveal');
        el.classList.remove('in-view');
        el.style.transitionDelay = '';
      }, 1300);
    });
  }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

  targets.forEach(function (el) {
    revealObserver.observe(el);
  });

  // Count-up numbers
  function animateCounter(el) {
    var original = el.textContent.trim();
    var match = original.match(/^([0-9.]+)(.*)$/);
    if (!match) return;

    var target = parseFloat(match[1]);
    var suffix = match[2];
    var decimals = (match[1].split('.')[1] || '').length;
    var duration = 1800;
    var startTime = null;

    function step(timestamp) {
      if (!startTime) startTime = timestamp;
      var progress = Math.min((timestamp - startTime) / duration, 1);
      var eased = 1 - Math.pow(1 - progress, 3);
      el.textContent = (target * eased).toFixed(decimals) + suffix;

      if (progress < 1) {
        requestAnimationFrame(step);
      } else {
        el.textContent = original;
      }
    }

    requestAnimationFrame(step);
  }

  var counterObserver = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;

      var el = entry.target;
      counterObserver.unobserve(el);
      var delay = el.classList.contains('stat-number') ? 700 : 0;
      setTimeout(function () {
        animateCounter(el);
      }, delay);
    });
  }, { threshold: 0.5 });

  document.querySelectorAll('.stat-number, .metric-number').forEach(function (el) {
    counterObserver.observe(el);
  });
})();
"""

with open("css/style.css", "r", encoding="utf-8") as f:
    css_existing = f.read()

if "scroll-progress" in css_existing:
    print("Animations already added (skipped)")
else:
    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(css_block)
    with open("js/main.js", "a", encoding="utf-8") as f:
        f.write(js_block)
    print("Extra animations added to css/style.css and js/main.js successfully")
