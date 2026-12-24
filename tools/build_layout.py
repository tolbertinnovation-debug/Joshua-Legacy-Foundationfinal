#!/usr/bin/env python3
"""Put the shared head tags, icons, header, menu and footer into every page.

Run from the repository root:  python3 tools/build_layout.py

Edit the templates below, never the copies inside the pages: everything
between <!-- layout:NAME --> and <!-- /layout:NAME --> is replaced on each run.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PRIMARY = [
    ("about.html", "About"),
    ("stemach.html", "STEMACH"),
    ("culture.html", "Culture"),
    ("community.html", "Community"),
    ("projects.html", "Projects"),
    ("testimonials.html", "Testimonials"),
    ("news.html", "News"),
]
MENU = [
    ("Foundation", [
        ("index.html", "Home"), ("about.html", "About us"), ("team.html", "Our team"),
        ("corporate-profile.html", "Corporate profile"), ("goals.html", "Our goals"),
        ("impact.html", "Impact"), ("about.html#partners", "Partners"),
    ]),
    ("Our work", [
        ("stemach.html", "STEMACH"), ("heritage.html", "Heritage Community Development"),
        ("culture.html", "Culture &amp; Heritage"), ("community.html", "Community Transformation"),
        ("projects.html", "Projects"), ("flagship.html", "Flagship Initiatives"),
        ("programs.html", "Programs"),
        ("identity-project.html", "Identity Project"),
    ]),
    ("Take part", [
        ("get-involved.html", "Get involved"), ("support.html", "Support us"),
        ("news.html", "News &amp; Events"), ("testimonials.html", "Testimonials"), ("stories.html", "Youth pathways"),
        ("contact.html", "Contact us"),
    ]),
]
# Pages reached from the ones above; they highlight their parent in the header
PARENT = {
    "team.html": "about.html", "corporate-profile.html": "about.html", "goals.html": "about.html",
    "impact.html": "about.html", "heritage.html": "culture.html", "identity-project.html": "projects.html",
    "stories.html": "news.html", "programs.html": "projects.html", "addition.html": "projects.html", "flagship.html": "projects.html",
}
PAGES = [h for _, links in MENU for h, _ in links if "#" not in h] + [
    "addition.html", "challenge.html", "get-in-touch.html", "support-donate.html",
]

EMAIL = "info@joshualegacyfoundation.org"
PHONE, TEL = "+231 772 257 667", "+231772257667"
FORM_ACTION = "https://formsubmit.co/tolbertinnovationhub@gmail.com"

ICONS = {
    "arrow-right": '<path d="M5 12h14M13 5l7 7-7 7"/>',
    "arrow-left": '<path d="M19 12H5M11 19l-7-7 7-7"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "map-pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.12 4.2 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92Z"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
    "user-plus": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6M22 11h-6"/>',
    "quote": '<path d="M3 21c3 0 7-1 7-8V5c0-1.25-.76-2.02-2-2H4c-1.25 0-2 .75-2 1.97V11c0 1.25.75 2 2 2h1c0 2.5-1 4.5-3 5"/><path d="M15 21c3 0 7-1 7-8V5c0-1.25-.76-2.02-2-2h-4c-1.25 0-2 .75-2 1.97V11c0 1.25.75 2 2 2h1c0 2.5-1 4.5-3 5"/>',
    "flask": '<path d="M9 3h6M10 3v6.5L4.6 18.8A1.5 1.5 0 0 0 5.9 21h12.2a1.5 1.5 0 0 0 1.3-2.2L14 9.5V3M7.5 15h9"/>',
    "build": '<path d="M2 20h20M4 20V9l8-6 8 6v11M9 20v-6h6v6M10 9h4"/>',
    "palette": '<path d="M12 22a10 10 0 1 1 10-10c0 2.8-2.2 4-4 4h-2a2 2 0 0 0-1.5 3.3A1.6 1.6 0 0 1 12 22Z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10.5" cy="7" r="1"/><circle cx="15.5" cy="7.5" r="1"/>',
    "crown": '<path d="M3 7l5 5 4-7 4 7 5-5-2 11H5L3 7ZM5 21h14"/>',
    "trending": '<path d="M22 7l-8.5 8.5-5-5L2 17M16 7h6v6"/>',
    "sunrise": '<path d="M12 2v7M4.9 10.9l1.4 1.4M2 18h2M20 18h2M19.1 10.9l-1.4 1.4M22 22H2M8 6l4-4 4 4M16 18a4 4 0 0 0-8 0"/>',
    "heart-pulse": '<path d="M19 14c1.5-1.46 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/><path d="M3.2 12h6.3l.5-1 2 4.5 2-7 1.5 3.5h5.3"/>',
    "heart": '<path d="M19 14c1.5-1.46 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10Z"/>',
    "music": '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
    "landmark": '<path d="M3 22h18M6 18v-7M10 18v-7M14 18v-7M18 18v-7M12 2l9 5H3l9-5ZM4 18h16"/>',
    "weave": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18M15 3v18"/>',
    "book": '<path d="M2 4h6a4 4 0 0 1 4 4v13a3 3 0 0 0-3-3H2V4ZM22 4h-6a4 4 0 0 0-4 4v13a3 3 0 0 1 3-3h7V4Z"/>',
    "sprout": '<path d="M7 20h10M10 20c5.5-2.5.8-6.4 3-10M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8ZM14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2Z"/>',
    "wheat": '<path d="M2 22 16 8M3.5 12.5 5 11l1.5 1.5a3.5 3.5 0 0 1 0 5L5 19l-1.5-1.5a3.5 3.5 0 0 1 0-5ZM7.5 8.5 9 7l1.5 1.5a3.5 3.5 0 0 1 0 5L9 15l-1.5-1.5a3.5 3.5 0 0 1 0-5ZM11.5 4.5 13 3l1.5 1.5a3.5 3.5 0 0 1 0 5L13 11l-1.5-1.5a3.5 3.5 0 0 1 0-5ZM20 2h2v2a4 4 0 0 1-4 4h-2V6a4 4 0 0 1 4-4Z"/>',
    "handshake": '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.8 5.8 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3M3 4h8"/>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10Z"/>',
    "cross": '<path d="M12 2v20M6 8h12"/>',
    "graduation": '<path d="M22 10 12 5 2 10l10 5 10-5ZM6 12v5c3 3 9 3 12 0v-5"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/>',
    "coins": '<path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
    "send": '<path d="m22 2-7 20-4-9-9-4 20-7ZM22 2 11 13"/>',
    "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "refresh": '<path d="M21 12a9 9 0 0 1-15.5 6.2L3 16M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M3 21v-5h5"/>',
    "rocket": '<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09ZM12 15l-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2ZM9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "home": '<path d="M3 10l9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V10ZM9 22V12h6v10"/>',
    "pen": '<path d="M12 20h9M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5Z"/>',
    "vase": '<path d="M9 2h6M10 2v3c-3 2-5 5-5 9a7 7 0 0 0 14 0c0-4-2-7-5-9V2M6 13h12"/>',
    "sparkles": '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3ZM19 15l.9 2.1L22 18l-2.1.9L19 21l-.9-2.1L16 18l2.1-.9L19 15Z"/>',
    "bowl": '<path d="M3 11h18a9 9 0 0 1-18 0ZM7 21h10M9 7c0-1 1-1 1-2s-1-1-1-2M13 7c0-1 1-1 1-2s-1-1-1-2"/>',
    "dna": '<path d="M2 15c6.67-6 13.33 0 20-6M9 22c1.8-2 2.52-4 2.81-6M15 2c-1.8 2-2.52 4-2.81 6M17 6l-2.5-2.5M14 8l-1-1M7 18l2.5 2.5M3.5 14.5l.5.5M20 9l.5.5M6.5 12.5l1 1M16.5 10.5l1 1M10 16l1.5 1.5"/>',
    "scale": '<path d="M12 3v18M7 21h10M3 7h18M6 7l-3 7a3 3 0 0 0 6 0L6 7M18 7l-3 7a3 3 0 0 0 6 0l-3-7"/>',
    "megaphone": '<path d="M3 11v3a1 1 0 0 0 1 1h3l5 4V6L7 10H4a1 1 0 0 0-1 1ZM16 9a4 4 0 0 1 0 6M19 6a8 8 0 0 1 0 12"/>',
    "lightbulb": '<path d="M9 18h6M10 22h4M15.09 14c.18-.98.65-1.74 1.41-2.5A4.65 4.65 0 0 0 18 8 6 6 0 0 0 6 8c0 1 .23 2.23 1.5 3.5A4.61 4.61 0 0 1 8.91 14"/>',
    "star": '<path class="icon-fill" fill="currentColor" stroke="none" d="M12 2.2l2.9 6.3 6.9.7-5.2 4.6 1.5 6.8L12 17.1l-6.1 3.5 1.5-6.8-5.2-4.6 6.9-.7L12 2.2Z"/>',
}


def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="#i-{name}"/></svg>'


HEAD = """<meta name="theme-color" content="#280068">
  <link rel="icon" type="image/svg+xml" href="assets/brand/favicon.svg">
  <link rel="preload" href="assets/fonts/bricolage-grotesque.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="styles.css">
  <link rel="stylesheet" href="brand.css">
  <script>document.documentElement.classList.add('js')</script>"""


def sprite():
    symbols = "".join(
        f'<symbol id="i-{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round">{b}</symbol>' for n, b in ICONS.items())
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{symbols}</svg>'


def header(page):
    here = PARENT.get(page, page)
    cur = lambda h, p: ' aria-current="page"' if h == p else ""
    nav = "".join(f'<li><a href="{h}"{cur(h, here)}>{t}</a></li>' for h, t in PRIMARY)
    groups = "".join(
        f'<div><h2>{title}</h2><ul>' + "".join(f'<li><a href="{h}"{cur(h, page)}>{t}</a></li>' for h, t in links) + "</ul></div>"
        for title, links in MENU)
    return f"""<a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header" id="navbar">
    <div class="wrap">
      <a class="brand" href="index.html"><img src="assets/brand/logo.svg" alt="The Joshua Legacy Foundation, home" width="594" height="263"></a>
      <nav class="site-nav" aria-label="Primary"><ul>{nav}</ul></nav>
      <a class="btn btn-primary btn-donate" href="support.html">Support us</a>
      <button class="menu-btn" id="menuToggleBtn" type="button" aria-expanded="false" aria-controls="navDrawer"><span class="bars" aria-hidden="true"></span>Menu</button>
    </div>
  </header>
  <div class="site-menu" id="navDrawer" role="dialog" aria-modal="true" aria-label="Site menu" hidden>
    <div class="wrap menu-top">
      <a class="brand" href="index.html"><img src="assets/brand/logo-reversed.svg" alt="The Joshua Legacy Foundation, home" width="594" height="263"></a>
      <button class="menu-close" id="drawerCloseBtn" type="button">{icon("x")}Close</button>
    </div>
    <nav class="wrap menu-groups" aria-label="All pages">{groups}</nav>
    <div class="wrap menu-foot"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TEL}">{PHONE}</a><span>Monrovia, Liberia</span></div>
  </div>"""


def footer():
    cols = "".join(
        f'<div><h3>{title}</h3><ul>' + "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in links) + "</ul></div>"
        for title, links in MENU)
    return f"""<footer class="site-footer">
    <div class="wrap">
      <div class="foot-top">
        <div class="foot-brand">
          <img src="assets/brand/logo-reversed.svg" alt="The Joshua Legacy Foundation" width="594" height="263" loading="lazy">
          <p>Leading communities from wilderness to promise, function and wholesomeness.</p>
        </div>
        <form class="newsletter-form" action="{FORM_ACTION}" method="POST" data-subject="Newsletter sign-up">
          <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">
          <label for="newsletter-email">Get news from the foundation by email</label>
          <div class="news-row"><input type="email" id="newsletter-email" name="email" placeholder="you@example.com" autocomplete="email" required><button type="submit" class="btn btn-gold">Subscribe</button></div>
          <p class="form-status" role="status" aria-live="polite"></p>
        </form>
      </div>
      <div class="foot-links">{cols}
        <div><h3>Contact</h3><ul><li>Monrovia, Liberia</li><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
      </div>
      <p class="foot-legal">&copy; <span id="footerYear">2026</span> The Joshua Legacy Foundation. Registered NGO, Liberia.</p>
    </div>
  </footer>"""


def region(name, body):
    return f"<!-- layout:{name} -->\n  {body}\n  <!-- /layout:{name} -->"


def put(html, name, body):
    pat = re.compile(rf"<!-- layout:{name} -->.*?<!-- /layout:{name} -->", re.S)
    if not pat.search(html):
        raise SystemExit(f"missing layout:{name} marker")
    return pat.sub(lambda _: region(name, body), html, count=1)


if __name__ == "__main__":
    for page in PAGES:
        path = ROOT / page
        with open(path, encoding="utf-8", newline="") as fh:
            html = fh.read()
        crlf = "\r\n" in html
        html = html.replace("\r\n", "\n")
        for name, body in (("head", HEAD), ("sprite", sprite()), ("header", header(page)), ("footer", footer())):
            html = put(html, name, body)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(html.replace("\n", "\r\n") if crlf else html)
    print("updated", len(PAGES), "pages")
