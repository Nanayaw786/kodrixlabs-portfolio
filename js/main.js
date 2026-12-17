// ===================================
// 1. STICKY NAVBAR ON SCROLL
// ===================================
const navbar = document.getElementById('navbar');

function handleNavbarScroll() {
  if (window.scrollY > 20) {
    navbar.classList.add('scrolled');
  } else {
    navbar.classList.remove('scrolled');
  }
}

window.addEventListener('scroll', handleNavbarScroll);
handleNavbarScroll();

// ===================================
// 2. MOBILE NAV TOGGLE
// ===================================
const navToggle = document.getElementById('navToggle');
const navLinks = document.getElementById('navLinks');

navToggle.addEventListener('click', function () {
  navLinks.classList.toggle('open');
  navToggle.classList.toggle('active');
});

// Close mobile menu when a link is clicked
document.querySelectorAll('.nav-links a').forEach(function (link) {
  link.addEventListener('click', function () {
    navLinks.classList.remove('open');
    navToggle.classList.remove('active');
  });
});

// ===================================
// 3. PORTFOLIO FILTERING
// ===================================
const filterButtons = document.querySelectorAll('.filter-btn');
const portfolioItems = document.querySelectorAll('.portfolio-item');

filterButtons.forEach(function (button) {
  button.addEventListener('click', function () {
    // Update active button state
    filterButtons.forEach(function (btn) {
      btn.classList.remove('active');
    });
    button.classList.add('active');

    const selectedFilter = button.getAttribute('data-filter');

    portfolioItems.forEach(function (item) {
      const itemCategory = item.getAttribute('data-category');

      if (selectedFilter === 'all' || selectedFilter === itemCategory) {
        item.classList.remove('hidden');
      } else {
        item.classList.add('hidden');
      }
    });
  });
});

// ===================================
// 4. SCROLL REVEAL ANIMATIONS
// ===================================
const revealTargets = document.querySelectorAll(
  '.highlight-card, .service-card, .skill-pill, .tool-item, .case-study-card, .portfolio-item, .metric, .top-content-list li'
);

revealTargets.forEach(function (el) {
  el.style.opacity = '0';
  el.style.transform = 'translateY(24px)';
  el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
});

const observer = new IntersectionObserver(
  function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1';
        entry.target.style.transform = 'translateY(0)';
        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.15 }
);

revealTargets.forEach(function (el) {
  observer.observe(el);
});


// ===================================
// 5. LIGHTBOX (SCREENSHOT VIEWER)
// ===================================
const lightbox = document.getElementById('lightbox');
const lightboxImage = document.getElementById('lightboxImage');
const lightboxClose = document.getElementById('lightboxClose');
const lightboxPrev = document.getElementById('lightboxPrev');
const lightboxNext = document.getElementById('lightboxNext');
const lightboxCounter = document.getElementById('lightboxCounter');

if (lightbox) {
  const screenshotBoxes = document.querySelectorAll('.screenshot-box img');
  const imageSources = Array.from(screenshotBoxes).map(function (img) {
    return img.getAttribute('src');
  });

  let currentIndex = 0;

  function openLightbox(index) {
    currentIndex = index;
    showImage(currentIndex);
    lightbox.classList.add('active');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    lightbox.classList.remove('active');
    document.body.style.overflow = '';
  }

  function showImage(index) {
    lightboxImage.classList.remove('loaded');
    lightboxImage.src = imageSources[index];
    lightboxCounter.textContent = (index + 1) + ' / ' + imageSources.length;

    lightboxImage.onload = function () {
      lightboxImage.classList.add('loaded');
    };
  }

  function showNext() {
    currentIndex = (currentIndex + 1) % imageSources.length;
    showImage(currentIndex);
  }

  function showPrev() {
    currentIndex = (currentIndex - 1 + imageSources.length) % imageSources.length;
    showImage(currentIndex);
  }

  screenshotBoxes.forEach(function (img, index) {
    img.parentElement.addEventListener('click', function () {
      openLightbox(index);
    });
  });

  lightboxClose.addEventListener('click', closeLightbox);
  lightboxNext.addEventListener('click', showNext);
  lightboxPrev.addEventListener('click', showPrev);

  // Close when clicking the dark background (not the image itself)
  lightbox.addEventListener('click', function (event) {
    if (event.target === lightbox) {
      closeLightbox();
    }
  });

  // Keyboard navigation
  document.addEventListener('keydown', function (event) {
    if (!lightbox.classList.contains('active')) return;

    if (event.key === 'Escape') closeLightbox();
    if (event.key === 'ArrowRight') showNext();
    if (event.key === 'ArrowLeft') showPrev();
  });
}


// ===================================
// 6. LIGHTBOX FOR PORTFOLIO GRID (FILTER-AWARE)
// ===================================
const portfolioLightbox = document.getElementById('lightbox');
const portfolioGridEl = document.getElementById('portfolioGrid');

if (portfolioLightbox && portfolioGridEl && !lightboxImage) {
  // Guard: only runs on pages where the case-study lightbox script above did NOT already initialize.
}

if (portfolioGridEl) {
  const pfLightboxImage = document.getElementById('lightboxImage');
  const pfLightboxClose = document.getElementById('lightboxClose');
  const pfLightboxPrev = document.getElementById('lightboxPrev');
  const pfLightboxNext = document.getElementById('lightboxNext');
  const pfLightboxCounter = document.getElementById('lightboxCounter');

  let pfCurrentIndex = 0;
  let pfVisibleImages = [];

  function getVisiblePortfolioImages() {
    const visibleItems = Array.from(portfolioGridEl.querySelectorAll('.portfolio-item:not(.hidden) .portfolio-image img'));
    return visibleItems.map(function (img) {
      return img.getAttribute('src');
    });
  }

  function openPortfolioLightbox(clickedImg) {
    pfVisibleImages = getVisiblePortfolioImages();
    const clickedSrc = clickedImg.getAttribute('src');
    pfCurrentIndex = pfVisibleImages.indexOf(clickedSrc);
    if (pfCurrentIndex === -1) pfCurrentIndex = 0;

    showPortfolioImage(pfCurrentIndex);
    portfolioLightbox.classList.add('active');
    document.body.style.overflow = 'hidden';
  }

  function closePortfolioLightbox() {
    portfolioLightbox.classList.remove('active');
    document.body.style.overflow = '';
  }

  function showPortfolioImage(index) {
    pfLightboxImage.classList.remove('loaded');
    pfLightboxImage.src = pfVisibleImages[index];
    pfLightboxCounter.textContent = (index + 1) + ' / ' + pfVisibleImages.length;

    pfLightboxImage.onload = function () {
      pfLightboxImage.classList.add('loaded');
    };
  }

  function showPortfolioNext() {
    pfCurrentIndex = (pfCurrentIndex + 1) % pfVisibleImages.length;
    showPortfolioImage(pfCurrentIndex);
  }

  function showPortfolioPrev() {
    pfCurrentIndex = (pfCurrentIndex - 1 + pfVisibleImages.length) % pfVisibleImages.length;
    showPortfolioImage(pfCurrentIndex);
  }

  portfolioGridEl.addEventListener('click', function (event) {
    const clickedImage = event.target.closest('.portfolio-image img');
    if (clickedImage) {
      openPortfolioLightbox(clickedImage);
    }
  });

  pfLightboxClose.addEventListener('click', closePortfolioLightbox);
  pfLightboxNext.addEventListener('click', showPortfolioNext);
  pfLightboxPrev.addEventListener('click', showPortfolioPrev);

  portfolioLightbox.addEventListener('click', function (event) {
    if (event.target === portfolioLightbox) {
      closePortfolioLightbox();
    }
  });

  document.addEventListener('keydown', function (event) {
    if (!portfolioLightbox.classList.contains('active')) return;

    if (event.key === 'Escape') closePortfolioLightbox();
    if (event.key === 'ArrowRight') showPortfolioNext();
    if (event.key === 'ArrowLeft') showPortfolioPrev();
  });
}


// ===================================
// 7. CONTACT FORM SUBMISSION (FORMSPREE)
// ===================================
const contactForm = document.getElementById('contactForm');

if (contactForm) {
  const formSubmitBtn = document.getElementById('formSubmitBtn');
  const formStatus = document.getElementById('formStatus');

  contactForm.addEventListener('submit', function (event) {
    event.preventDefault();

    formSubmitBtn.disabled = true;
    formSubmitBtn.textContent = 'Sending...';
    formStatus.textContent = '';
    formStatus.className = 'form-status';

    const formData = new FormData(contactForm);

    fetch(contactForm.action, {
      method: 'POST',
      body: formData,
      headers: {
        Accept: 'application/json'
      }
    })
      .then(function (response) {
        if (response.ok) {
          formStatus.textContent = "Thanks! Your message has been sent — we'll get back to you soon.";
          formStatus.classList.add('success');
          contactForm.reset();
        } else {
          formStatus.textContent = 'Something went wrong. Please try again or email us directly.';
          formStatus.classList.add('error');
        }
      })
      .catch(function () {
        formStatus.textContent = 'Something went wrong. Please try again or email us directly.';
        formStatus.classList.add('error');
      })
      .finally(function () {
        formSubmitBtn.disabled = false;
        formSubmitBtn.textContent = 'Send Message';
      });
  });
}


// ===================================
// 8. COMBINED CONTACT FAB (AI + WHATSAPP)
// ===================================
const contactFabMain = document.getElementById('contactFabMain');
const contactFabMenu = document.getElementById('contactFabMenu');
const fabIconOpen = document.getElementById('fabIconOpen');
const fabIconClose = document.getElementById('fabIconClose');
const openAiChatBtn = document.getElementById('openAiChatBtn');

if (contactFabMain && contactFabMenu) {
  contactFabMain.addEventListener('click', function () {
    const isOpen = contactFabMenu.classList.toggle('open');
    fabIconOpen.style.display = isOpen ? 'none' : 'block';
    fabIconClose.style.display = isOpen ? 'block' : 'none';
  });

  document.addEventListener('click', function (event) {
    const wrapper = document.getElementById('contactFabWrapper');
    if (wrapper && !wrapper.contains(event.target)) {
      contactFabMenu.classList.remove('open');
      fabIconOpen.style.display = 'block';
      fabIconClose.style.display = 'none';
    }
  });
}

if (openAiChatBtn) {
  openAiChatBtn.addEventListener('click', function () {
    const aiWidget = document.querySelector('elevenlabs-convai');
    if (aiWidget) {
      aiWidget.classList.add('visible');
    }
    contactFabMenu.classList.remove('open');
    fabIconOpen.style.display = 'block';
    fabIconClose.style.display = 'none';
  });
}


// ===================================
// 9. LIVE CURRENCY CONVERTER (PRICING PAGE)
// ===================================
const currencySelect = document.getElementById('currencySelect');

if (currencySelect) {
  const rateNote = document.getElementById('rateNote');
  const priceElements = document.querySelectorAll('.price-amount[data-ghs]');

  let exchangeRates = null;

  function formatCurrency(amount, currency) {
    const symbols = { USD: '$', GBP: '\u00a3', EUR: '\u20ac', CAD: 'CA$' };
    const rounded = Math.round(amount);
    return (symbols[currency] || currency + ' ') + rounded.toLocaleString();
  }

  function applyCurrency(currency) {
    priceElements.forEach(function (el) {
      const ghsValue = parseFloat(el.getAttribute('data-ghs'));
      const suffixSpan = el.querySelector('span');
      const suffixText = suffixSpan ? suffixSpan.outerHTML : '';

      if (currency === 'GHS' || !exchangeRates) {
        const displayText = el.getAttribute('data-original') || el.textContent;
        return;
      }

      const rate = exchangeRates[currency];
      if (!rate) return;

      const converted = ghsValue * rate;
      const isRange = el.textContent.includes('-') || el.textContent.includes('From');
      const prefix = el.textContent.includes('From') ? 'From ' : '';

      el.innerHTML = prefix + formatCurrency(converted, currency) + suffixText;
    });
  }

  // Store original GHS text before any conversion
  priceElements.forEach(function (el) {
    el.setAttribute('data-original', el.innerHTML);
  });

  currencySelect.addEventListener('change', function () {
    const selected = currencySelect.value;

    if (selected === 'GHS') {
      priceElements.forEach(function (el) {
        el.innerHTML = el.getAttribute('data-original');
      });
      rateNote.textContent = '';
      return;
    }

    if (exchangeRates) {
      applyCurrency(selected);
      return;
    }

    rateNote.textContent = 'Loading live rates...';

    fetch('https://open.er-api.com/v6/latest/GHS')
      .then(function (response) {
        return response.json();
      })
      .then(function (data) {
        if (data && data.rates) {
          exchangeRates = data.rates;
          applyCurrency(selected);
          rateNote.textContent = 'Live rate as of ' + (data.time_last_update_utc || 'today') + '. Approximate only.';
        } else {
          rateNote.textContent = 'Could not load live rates. Showing GHS.';
        }
      })
      .catch(function () {
        rateNote.textContent = 'Could not load live rates. Showing GHS.';
      });
  });
}


// ===================================
// 10. PRICING QUOTE MODAL
// ===================================
const quoteModal = document.getElementById('quoteModal');

if (quoteModal) {
  const quoteModalClose = document.getElementById('quoteModalClose');
  const quoteModalPlan = document.getElementById('quoteModalPlan');
  const quoteFormPlan = document.getElementById('quoteFormPlan');
  const quoteWhatsappBtn = document.getElementById('quoteWhatsappBtn');
  const quoteForm = document.getElementById('quoteForm');
  const quoteFormSubmitBtn = document.getElementById('quoteFormSubmitBtn');
  const quoteFormStatus = document.getElementById('quoteFormStatus');
  const whatsappNumber = '233505216213';

  const priceCards = document.querySelectorAll('.price-card[data-plan]');

  priceCards.forEach(function (card) {
    card.addEventListener('click', function () {
      const planName = card.getAttribute('data-plan');
      quoteModalPlan.textContent = 'Selected: ' + planName;
      quoteFormPlan.value = planName;

      const message = 'Hi Samuel, I am interested in the ' + planName + ' package. Can you tell me more?';
      quoteWhatsappBtn.href = 'https://wa.me/' + whatsappNumber + '?text=' + encodeURIComponent(message);

      quoteModal.classList.add('active');
      document.body.style.overflow = 'hidden';
    });
  });

  function closeQuoteModal() {
    quoteModal.classList.remove('active');
    document.body.style.overflow = '';
  }

  quoteModalClose.addEventListener('click', closeQuoteModal);

  quoteModal.addEventListener('click', function (event) {
    if (event.target === quoteModal) {
      closeQuoteModal();
    }
  });

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && quoteModal.classList.contains('active')) {
      closeQuoteModal();
    }
  });

  if (quoteForm) {
    quoteForm.addEventListener('submit', function (event) {
      event.preventDefault();

      quoteFormSubmitBtn.disabled = true;
      quoteFormSubmitBtn.textContent = 'Sending...';
      quoteFormStatus.textContent = '';
      quoteFormStatus.className = 'form-status';

      const formData = new FormData(quoteForm);

      fetch(quoteForm.action, {
        method: 'POST',
        body: formData,
        headers: { Accept: 'application/json' }
      })
        .then(function (response) {
          if (response.ok) {
            quoteFormStatus.textContent = 'Thanks! Samuel will follow up with a quote soon.';
            quoteFormStatus.classList.add('success');
            quoteForm.reset();
          } else {
            quoteFormStatus.textContent = 'Something went wrong. Please try WhatsApp instead.';
            quoteFormStatus.classList.add('error');
          }
        })
        .catch(function () {
          quoteFormStatus.textContent = 'Something went wrong. Please try WhatsApp instead.';
          quoteFormStatus.classList.add('error');
        })
        .finally(function () {
          quoteFormSubmitBtn.disabled = false;
          quoteFormSubmitBtn.textContent = 'Send Request';
        });
    });
  }
}


// ===================================
// 11. EXTRA ANIMATIONS
// ===================================
const calmMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

if (!calmMotion) {
  // Headline appears word by word
  const headline = document.querySelector('.hero h1');
  if (headline) {
    let count = 0;
    const walker = document.createTreeWalker(headline, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (node) {
      const parts = document.createDocumentFragment();
      node.textContent.split(/(\s+)/).forEach(function (piece) {
        if (!piece.trim()) return parts.append(piece);
        const word = document.createElement('span');
        word.className = 'word';
        word.style.animationDelay = (count++ * 0.06) + 's';
        word.textContent = piece;
        parts.append(word);
      });
      node.replaceWith(parts);
    });
    headline.classList.add('split');
  }

  // Stats count up
  document.querySelectorAll('.stat-number, .metric-number').forEach(function (el) {
    const finalText = el.textContent;
    const match = finalText.match(/^(\D*)(\d+(?:\.\d+)?)(.*)$/);
    if (!match) return;
    const decimals = (match[2].split('.')[1] || '').length;
    new IntersectionObserver(function (entries, watcher) {
      if (!entries[0].isIntersecting) return;
      watcher.disconnect();
      const start = performance.now();
      (function tick(now) {
        const t = Math.max(0, Math.min((now - start) / 1400, 1));
        const value = match[2] * (1 - Math.pow(1 - t, 3));
        el.textContent = t < 1 ? match[1] + value.toFixed(decimals) + match[3] : finalText;
        if (t < 1) requestAnimationFrame(tick);
      })(start);
    }).observe(el);
  });

  // Cards slide in one after another, then get their normal hover speed back
  revealTargets.forEach(function (el) {
    const index = Array.from(el.parentElement.children).indexOf(el);
    el.style.transitionDelay = (index % 4) * 0.1 + 's';
    el.addEventListener('transitionend', function done(event) {
      if (event.target !== el || el.style.opacity !== '1') return;
      el.style.transition = el.style.transform = el.style.transitionDelay = '';
      el.removeEventListener('transitionend', done);
    });
  });
}

// Light follows the mouse across cards
document.querySelectorAll('.highlight-card, .service-card, .case-study-card, .portfolio-item, .price-card').forEach(function (card) {
  card.classList.add('glow');
  card.addEventListener('pointermove', function (event) {
    const box = card.getBoundingClientRect();
    card.style.setProperty('--x', event.clientX - box.left + 'px');
    card.style.setProperty('--y', event.clientY - box.top + 'px');
  });
});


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
  scene.innerHTML = '<div class="hero-ring ring-a"></div><div class="hero-ring ring-b"></div><div class="hero-ring ring-c"></div><div class="hero-photo"><img src="assets/images/samuel.jpg" alt="Samuel Annane Mensah"></div>';
})();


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
