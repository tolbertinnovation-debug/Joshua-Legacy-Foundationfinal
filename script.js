/* The Joshua Legacy Foundation: menu, forms, reveal on scroll, small legacy helpers */
(function () {
  'use strict';
  var EMAIL = 'info@joshualegacyfoundation.org';
  var $ = function (id) { return document.getElementById(id); };

  /* Menu --------------------------------------------------------------- */
  var menu = $('navDrawer'), openBtn = $('menuToggleBtn'), closeBtn = $('drawerCloseBtn');
  function setMenu(open) {
    menu.hidden = !open;
    openBtn.setAttribute('aria-expanded', String(open));
    document.documentElement.classList.toggle('menu-open', open);
    (open ? closeBtn : openBtn).focus();
  }
  if (menu && openBtn && closeBtn) {
    openBtn.addEventListener('click', function () { setMenu(true); });
    closeBtn.addEventListener('click', function () { setMenu(false); });
    menu.addEventListener('click', function (e) {
      if (e.target.closest('a')) { menu.hidden = true; document.documentElement.classList.remove('menu-open'); }
    });
    document.addEventListener('keydown', function (e) {
      if (menu.hidden) return;
      if (e.key === 'Escape') setMenu(false);
      if (e.key === 'Tab') {
        var f = menu.querySelectorAll('a, button'), first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* Forms: FormSubmit delivers each message by email -------------------- */
  document.querySelectorAll('.contact-form, .newsletter-form').forEach(function (form) {
    var status = form.querySelector('.form-status');
    if (!status) {
      status = document.createElement('p');
      status.className = 'form-status';
      status.setAttribute('role', 'status');
      form.appendChild(status);
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var news = form.classList.contains('newsletter-form');
      var btn = form.querySelector('[type=submit]');
      var data = new FormData(form);
      data.set('_subject', form.dataset.subject || 'Website enquiry');
      data.set('_template', 'table');
      data.set('_captcha', 'false');
      data.set('page', document.title);
      if (data.get('email')) data.set('_replyto', data.get('email'));
      btn.disabled = true;
      status.className = 'form-status';
      status.textContent = 'Sending…';
      fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), {
        method: 'POST', body: data, headers: { Accept: 'application/json' }
      }).then(function (r) { return r.json(); }).then(function (json) {
        if (String(json.success) !== 'true') throw new Error(json.message);
        status.className = 'form-status ok';
        status.textContent = news ? 'You’re subscribed. Thank you.' : 'Your message has been sent. We’ll reply by email.';
        form.reset();
      }).catch(function () {
        status.className = 'form-status err';
        status.innerHTML = 'That didn’t send. Please email us at <a href="mailto:' + EMAIL + '">' + EMAIL + '</a>.';
      }).then(function () { btn.disabled = false; });
    });
  });

  /* The crossing: scroll position draws the arch, raises the sun, changes the words */
  var scene = $('crossing');
  if (scene && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var stage = scene.querySelector('.stage'), steps = scene.querySelectorAll('.crossing li'), queued = false;
    scene.classList.add('scene-on');
    var draw = function () {
      queued = false;
      var head = parseFloat(getComputedStyle(stage).top) || 0;
      var run = scene.offsetHeight - stage.offsetHeight;
      var p = Math.min(1, Math.max(0, (head - scene.getBoundingClientRect().top) / run));
      var at = Math.min(steps.length - 1, Math.floor(p * steps.length));
      stage.style.setProperty('--p', Math.min(1, .06 + p * 1.04).toFixed(4));
      steps.forEach(function (li, i) { li.className = i === at ? 'now' : i < at ? 'past' : ''; });
    };
    var queue = function () { if (!queued) { queued = true; requestAnimationFrame(draw); } };
    addEventListener('scroll', queue, { passive: true });
    addEventListener('resize', queue);
    draw();
  }

  /* Reveal on scroll (older pages) -------------------------------------- */
  var faders = document.querySelectorAll('.fade-in');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('visible'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -40px 0px' });
    faders.forEach(function (el) { io.observe(el); });
  } else {
    faders.forEach(function (el) { el.classList.add('visible'); });
  }

  document.querySelectorAll('img[data-src]').forEach(function (img) {
    img.loading = 'lazy'; img.src = img.dataset.src; img.removeAttribute('data-src');
  });
  var year = $('footerYear');
  if (year) year.textContent = new Date().getFullYear();
})();
