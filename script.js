/* ==========================================================================
   JOSHUA LEGACY FOUNDATION — site script
   Drawer navigation · header state · reveal on scroll · counters ·
   proverb carousel · form submission
   ========================================================================== */
(function () {
  'use strict';

  var doc = document.documentElement;
  doc.classList.remove('no-js');
  doc.classList.add('js');

  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FALLBACK_EMAIL = 'info@joshualegacyfoundation.org';

  function ready(fn) {
    if (document.readyState !== 'loading') fn();
    else document.addEventListener('DOMContentLoaded', fn);
  }

  ready(function () {

    /* ---------------------------------------------------------------
       Drawer
       --------------------------------------------------------------- */
    var toggleBtn = document.getElementById('menuToggleBtn');
    var drawer = document.getElementById('navDrawer');
    var backdrop = document.getElementById('navBackdrop');
    var closeBtn = document.getElementById('drawerCloseBtn');
    var lastFocus = null;

    function focusables() {
      return drawer ? drawer.querySelectorAll('a[href], button:not([disabled])') : [];
    }

    function openDrawer() {
      if (!drawer) return;
      lastFocus = document.activeElement;
      drawer.classList.add('active');
      if (backdrop) backdrop.classList.add('active');
      document.body.classList.add('drawer-open');
      if (toggleBtn) toggleBtn.setAttribute('aria-expanded', 'true');
      setTimeout(function () { if (closeBtn) closeBtn.focus(); }, 60);
    }

    function closeDrawer() {
      if (!drawer || !drawer.classList.contains('active')) return;
      drawer.classList.remove('active');
      if (backdrop) backdrop.classList.remove('active');
      document.body.classList.remove('drawer-open');
      if (toggleBtn) toggleBtn.setAttribute('aria-expanded', 'false');
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    }

    if (toggleBtn) toggleBtn.addEventListener('click', function () {
      drawer && drawer.classList.contains('active') ? closeDrawer() : openDrawer();
    });
    if (closeBtn) closeBtn.addEventListener('click', closeDrawer);
    if (backdrop) backdrop.addEventListener('click', closeDrawer);
    if (drawer) drawer.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', closeDrawer); });

    document.addEventListener('keydown', function (e) {
      if (!drawer || !drawer.classList.contains('active')) return;
      if (e.key === 'Escape') { closeDrawer(); return; }
      if (e.key === 'Tab') {
        var f = focusables();
        if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });

    /* ---------------------------------------------------------------
       Header state on scroll
       --------------------------------------------------------------- */
    var header = document.getElementById('navbar');
    function onScroll() {
      if (header) header.classList.toggle('is-scrolled', window.scrollY > 8);
    }
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();

    /* ---------------------------------------------------------------
       Reveal on scroll
       --------------------------------------------------------------- */
    var revealEls = document.querySelectorAll('.fade-in, .reveal');
    if (revealEls.length && 'IntersectionObserver' in window && !reduceMotion) {
      var revealObs = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          // stagger siblings that enter together
          var el = entry.target;
          var siblings = el.parentElement ? Array.prototype.filter.call(el.parentElement.children, function (c) {
            return c.classList.contains('reveal') || c.classList.contains('fade-in');
          }) : [];
          var idx = Math.max(0, siblings.indexOf(el));
          el.style.transitionDelay = Math.min(idx, 6) * 70 + 'ms';
          el.classList.add('visible');
          revealObs.unobserve(el);
        });
      }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
      revealEls.forEach(function (el) { revealObs.observe(el); });
    } else {
      revealEls.forEach(function (el) { el.classList.add('visible'); });
    }

    /* ---------------------------------------------------------------
       Counters: [data-count] (homepage) and legacy .stat-num
       --------------------------------------------------------------- */
    function format(n) { return Math.round(n).toLocaleString('en-US'); }

    function runCounter(el, target, render) {
      if (reduceMotion) { render(target); return; }
      var start = null, duration = 1600;
      function frame(ts) {
        if (start === null) start = ts;
        var p = Math.min((ts - start) / duration, 1);
        var eased = 1 - Math.pow(1 - p, 3);
        render(target * eased);
        if (p < 1) requestAnimationFrame(frame);
      }
      requestAnimationFrame(frame);
    }

    var counterEls = [];
    document.querySelectorAll('[data-count]').forEach(function (el) {
      var target = parseFloat(el.getAttribute('data-count'));
      var suffix = el.getAttribute('data-suffix') || '';
      if (isNaN(target)) return;
      counterEls.push({ el: el, go: function () {
        runCounter(el, target, function (v) {
          el.innerHTML = format(v) + (suffix ? '<sup>' + suffix + '</sup>' : '');
        });
      } });
    });
    document.querySelectorAll('.stat-num').forEach(function (el) {
      var text = el.textContent;
      var target = parseFloat(text.replace(/[^0-9.]/g, ''));
      var suffix = text.replace(/[0-9.,\s]/g, '');
      if (isNaN(target)) return;
      counterEls.push({ el: el, go: function () {
        runCounter(el, target, function (v) { el.textContent = format(v) + suffix; });
      } });
    });

    if (counterEls.length && 'IntersectionObserver' in window) {
      var countObs = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          counterEls.forEach(function (c) { if (c.el === entry.target) c.go(); });
          countObs.unobserve(entry.target);
        });
      }, { threshold: 0.6 });
      counterEls.forEach(function (c) { countObs.observe(c.el); });
    }

    /* ---------------------------------------------------------------
       Proverb carousel
       --------------------------------------------------------------- */
    document.querySelectorAll('[data-carousel]').forEach(function (stage) {
      var slides = stage.querySelectorAll('.h-proverb-slide');
      var section = stage.closest('section') || stage.parentElement;
      var dotsWrap = section.querySelector('[data-dots]');
      var prev = section.querySelector('[data-prev]');
      var next = section.querySelector('[data-next]');
      if (slides.length < 2) return;

      var current = 0, timer = null, dots = [];

      slides.forEach(function (_, i) {
        if (!dotsWrap) return;
        var b = document.createElement('button');
        b.type = 'button';
        b.setAttribute('aria-label', 'Show proverb ' + (i + 1));
        b.addEventListener('click', function () { show(i); restart(); });
        dotsWrap.appendChild(b);
        dots.push(b);
      });

      function show(i) {
        current = (i + slides.length) % slides.length;
        slides.forEach(function (s, j) {
          var on = j === current;
          s.classList.toggle('is-active', on);
          s.setAttribute('aria-hidden', on ? 'false' : 'true');
        });
        dots.forEach(function (d, j) { d.setAttribute('aria-current', j === current ? 'true' : 'false'); });
      }
      function restart() {
        if (reduceMotion) return;
        clearInterval(timer);
        timer = setInterval(function () { show(current + 1); }, 7000);
      }

      if (prev) prev.addEventListener('click', function () { show(current - 1); restart(); });
      if (next) next.addEventListener('click', function () { show(current + 1); restart(); });
      section.addEventListener('mouseenter', function () { clearInterval(timer); });
      section.addEventListener('mouseleave', restart);
      section.addEventListener('focusin', function () { clearInterval(timer); });

      show(0);
      restart();
    });

    /* ---------------------------------------------------------------
       Forms: submit to the form's action; if that fails, fall back to
       the visitor's email app so no message is ever lost silently.
       --------------------------------------------------------------- */
    function statusEl(form) {
      var s = form.querySelector('.form-status');
      if (!s) {
        s = document.createElement('p');
        s.className = 'form-status';
        s.setAttribute('role', 'status');
        s.setAttribute('aria-live', 'polite');
        form.appendChild(s);
      }
      return s;
    }

    function mailtoFallback(form) {
      var lines = [];
      new FormData(form).forEach(function (value, key) {
        if (value) lines.push(key.replace(/_/g, ' ') + ': ' + value);
      });
      var subject = form.getAttribute('data-subject') || 'Website enquiry';
      return 'mailto:' + FALLBACK_EMAIL + '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(lines.join('\n'));
    }

    document.querySelectorAll('form.contact-form, form.newsletter-form').forEach(function (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var btn = form.querySelector('[type=submit]');
        var status = statusEl(form);
        var original = btn ? btn.innerHTML : '';
        if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
        status.className = 'form-status';
        status.textContent = '';

        var data = new FormData(form);
        // Spam trap: real visitors never fill the hidden _honey field
        if (data.get('_honey')) { form.reset(); if (btn) { btn.disabled = false; btn.innerHTML = original; } return; }
        var isNews = form.classList.contains('newsletter-form');
        data.set('_subject', (form.getAttribute('data-subject') || (isNews ? 'Newsletter sign-up' : 'Website enquiry')) +
          ' — joshualegacyfoundation.org');
        data.set('_template', 'table');
        data.set('_captcha', 'false');
        if (data.get('email')) data.set('_replyto', data.get('email'));
        data.set('page', document.title);

        // FormSubmit answers JSON on its /ajax/ endpoint
        var endpoint = form.action.replace('://formsubmit.co/', '://formsubmit.co/ajax/').replace('/ajax/ajax/', '/ajax/');

        fetch(endpoint, {
          method: 'POST',
          body: data,
          headers: { Accept: 'application/json' }
        }).then(function (res) {
          return res.json().catch(function () { return {}; }).then(function (json) {
            if (!res.ok || String(json.success) !== 'true') throw new Error(json.message || ('HTTP ' + res.status));
          });
        }).then(function () {
          status.classList.add('ok');
          status.textContent = isNews
            ? 'Thank you! You’re on the list.'
            : 'Thank you! Your message has been sent. We’ll be in touch soon.';
          form.reset();
        }).catch(function () {
          var href = mailtoFallback(form);
          status.classList.add('err');
          status.innerHTML = 'We couldn’t send that automatically, so we’re opening your email app instead. ' +
            'If nothing opens, please email <a href="' + href + '">' + FALLBACK_EMAIL + '</a>.';
          window.location.href = href;
        }).then(function () {
          if (btn) { btn.disabled = false; btn.innerHTML = original; }
        });
      });
    });

    /* ---------------------------------------------------------------
       Lazy images with data-src (legacy pages) + footer year
       --------------------------------------------------------------- */
    document.querySelectorAll('img[data-src]').forEach(function (img) {
      img.loading = 'lazy';
      img.src = img.getAttribute('data-src');
      img.removeAttribute('data-src');
    });

    var yearEl = document.getElementById('footerYear');
    if (yearEl) yearEl.textContent = new Date().getFullYear();

    /* ---------------------------------------------------------------
       Hero: gentle depth parallax on the photo collage (pointer devices)
       --------------------------------------------------------------- */
    var hero = document.querySelector('.h-hero');
    if (hero && window.matchMedia('(hover: hover) and (pointer: fine)').matches &&
        !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      var raf = 0;
      hero.addEventListener('pointermove', function (e) {
        if (raf) return;
        raf = window.requestAnimationFrame(function () {
          raf = 0;
          var r = hero.getBoundingClientRect();
          hero.style.setProperty('--mx', (((e.clientX - r.left) / r.width) - 0.5).toFixed(3));
          hero.style.setProperty('--my', (((e.clientY - r.top) / r.height) - 0.5).toFixed(3));
        });
      });
      hero.addEventListener('pointerleave', function () {
        hero.style.setProperty('--mx', 0);
        hero.style.setProperty('--my', 0);
      });
    }

    /* ---------------------------------------------------------------
       Reading progress bar + back-to-top button
       --------------------------------------------------------------- */
    var bar = document.querySelector('.scroll-progress span');
    var toTop = document.querySelector('.to-top');
    var ticking = false;
    var updateScroll = function () {
      ticking = false;
      var max = document.documentElement.scrollHeight - window.innerHeight;
      var y = window.scrollY;
      if (bar) bar.style.setProperty('--progress', max > 0 ? Math.min(1, y / max).toFixed(4) : 0);
      if (toTop) toTop.classList.toggle('is-visible', y > window.innerHeight * 0.9);
    };
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; window.requestAnimationFrame(updateScroll); }
    }, { passive: true });
    updateScroll();
    if (toTop) {
      toTop.addEventListener('click', function (e) {
        e.preventDefault();
        var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
        var main = document.getElementById('main');
        if (main) { main.setAttribute('tabindex', '-1'); main.focus({ preventScroll: true }); }
      });
    }

    /* ---------------------------------------------------------------
       In-page section nav: highlight the section in view
       --------------------------------------------------------------- */
    var subnav = document.querySelector('.p-subnav');
    if (subnav && 'IntersectionObserver' in window) {
      var links = {};
      subnav.querySelectorAll('a[href^="#"]').forEach(function (a) {
        var target = document.getElementById(a.getAttribute('href').slice(1));
        if (target) links[target.id] = a;
      });
      var setActive = function (id) {
        Object.keys(links).forEach(function (k) {
          links[k].classList.toggle('is-active', k === id);
          if (k === id) links[k].setAttribute('aria-current', 'true');
          else links[k].removeAttribute('aria-current');
        });
        var a = links[id];
        if (a && a.scrollIntoView && subnav.scrollWidth > subnav.clientWidth) {
          var ul = a.closest('ul');
          if (ul) ul.scrollTo({ left: a.offsetLeft - 16, behavior: 'smooth' });
        }
      };
      var spy = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) setActive(e.target.id); });
      }, { rootMargin: '-35% 0px -60% 0px' });
      Object.keys(links).forEach(function (id) { spy.observe(document.getElementById(id)); });
    }
  });
})();
