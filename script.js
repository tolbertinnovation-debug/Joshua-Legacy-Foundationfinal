/* ============================================================
   JOSHUA LEGACY FOUNDATION — Main Script
   Navigation Drawer · Forms · Scroll FX · Animations
   ============================================================ */

document.addEventListener('DOMContentLoaded', function () {

  /* ============================================================
     NAVIGATION DRAWER — works on all screen sizes
     ============================================================ */
  const toggleBtn = document.getElementById('menuToggleBtn');
  const drawer    = document.getElementById('navDrawer');
  const backdrop  = document.getElementById('navBackdrop');
  const closeBtn  = document.getElementById('drawerCloseBtn');

  function openDrawer() {
    if (!drawer) return;
    drawer.classList.add('active');
    if (backdrop) backdrop.classList.add('active');
    document.body.style.overflow = 'hidden';
    if (toggleBtn) {
      toggleBtn.classList.add('active');
      toggleBtn.setAttribute('aria-expanded', 'true');
    }
  }

  function closeDrawer() {
    if (!drawer) return;
    drawer.classList.remove('active');
    if (backdrop) backdrop.classList.remove('active');
    document.body.style.overflow = '';
    if (toggleBtn) {
      toggleBtn.classList.remove('active');
      toggleBtn.setAttribute('aria-expanded', 'false');
    }
  }

  // Toggle on hamburger click
  if (toggleBtn) {
    toggleBtn.addEventListener('click', function (e) {
      e.stopPropagation();
      drawer && drawer.classList.contains('active') ? closeDrawer() : openDrawer();
    });
  }

  // Close on ✕ button inside drawer
  if (closeBtn) closeBtn.addEventListener('click', closeDrawer);

  // Close on backdrop click
  if (backdrop) backdrop.addEventListener('click', closeDrawer);

  // Close when a drawer link is clicked
  document.querySelectorAll('.drawer-nav a').forEach(function (link) {
    link.addEventListener('click', closeDrawer);
  });

  // Close on Escape key
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeDrawer();
  });

  /* ============================================================
     SMOOTH SCROLL — anchor (#) links
     ============================================================ */
  document.querySelectorAll('a[href^="#"]').forEach(function (link) {
    link.addEventListener('click', function (e) {
      var target = document.querySelector(this.getAttribute('href'));
      if (target) {
        e.preventDefault();
        closeDrawer();
        setTimeout(function () {
          target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }, 50);
      }
    });
  });

  /* ============================================================
     CONTACT FORM — inline feedback (no alert)
     ============================================================ */
  var contactForm = document.querySelector('.contact-form');
  if (contactForm) {
    contactForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = this.querySelector('[type=submit]');
      var orig = btn.textContent;
      btn.textContent = '✓ Message Sent!';
      btn.style.background = '#1A5C2A';
      btn.disabled = true;
      setTimeout(function () {
        contactForm.reset();
        btn.textContent = orig;
        btn.style.background = '';
        btn.disabled = false;
      }, 3500);
    });
  }

  /* ============================================================
     NEWSLETTER FORM — inline feedback
     ============================================================ */
  var newsletterForm = document.querySelector('.newsletter-form');
  if (newsletterForm) {
    newsletterForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = this.querySelector('button[type=submit]');
      var orig = btn.textContent;
      btn.textContent = '✓ Subscribed!';
      btn.style.background = '#1A5C2A';
      btn.disabled = true;
      setTimeout(function () {
        newsletterForm.reset();
        btn.textContent = orig;
        btn.style.background = '';
        btn.disabled = false;
      }, 3000);
    });
  }

  /* ============================================================
     SCROLL FX: navbar shadow + active quick-link highlight
     ============================================================ */
  var navbar = document.getElementById('navbar');

  function updateNavOnScroll() {
    if (navbar) {
      navbar.style.boxShadow = window.scrollY > 50
        ? '0 4px 32px rgba(0,40,104,.5)'
        : '0 2px 20px rgba(0,40,104,.3)';
    }
  }

  window.addEventListener('scroll', updateNavOnScroll, { passive: true });
  updateNavOnScroll();

  /* ============================================================
     FADE-IN ON SCROLL — .fade-in elements
     ============================================================ */
  var faders = document.querySelectorAll('.fade-in');
  if (faders.length && 'IntersectionObserver' in window) {
    var fadeObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          fadeObs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -60px 0px' });
    faders.forEach(function (el) { fadeObs.observe(el); });
  } else {
    // Fallback: show all immediately
    faders.forEach(function (el) { el.classList.add('visible'); });
  }

  /* ============================================================
     FOOTER YEAR
     ============================================================ */
  var yearEl = document.getElementById('footerYear');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* ============================================================
     LAZY LOAD IMAGES — img[data-src]
     ============================================================ */
  var lazyImgs = document.querySelectorAll('img[data-src]');
  if (lazyImgs.length && 'IntersectionObserver' in window) {
    var imgObs = new IntersectionObserver(function (entries, obs) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          var img = entry.target;
          img.src = img.dataset.src;
          img.removeAttribute('data-src');
          obs.unobserve(img);
        }
      });
    });
    lazyImgs.forEach(function (img) { imgObs.observe(img); });
  }

  /* ============================================================
     COUNTER ANIMATION — .stat-num elements
     ============================================================ */
  function animateCount(el) {
    var target = parseFloat(el.textContent.replace(/[^0-9.]/g, ''));
    var suffix = el.textContent.replace(/[0-9.,]/g, '').trim();
    if (isNaN(target)) return;
    var start = 0;
    var duration = 1800;
    var step = 16;
    var increment = target / (duration / step);
    var timer = setInterval(function () {
      start += increment;
      if (start >= target) { start = target; clearInterval(timer); }
      el.textContent = (Number.isInteger(target) ? Math.round(start) : start.toFixed(1)) + suffix;
    }, step);
  }

  var statEls = document.querySelectorAll('.stat-num');
  if (statEls.length && 'IntersectionObserver' in window) {
    var statObs = new IntersectionObserver(function (entries, obs) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          animateCount(entry.target);
          obs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.5 });
    statEls.forEach(function (el) { statObs.observe(el); });
  }

  console.log('Joshua Legacy Foundation ✓ Loaded');
});
