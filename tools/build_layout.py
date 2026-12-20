#!/usr/bin/env python3
"""Inject the shared site layout (head assets, header, drawer, footer, icons)
into every content page.

Run from the repository root:  python3 tools/build_layout.py

The script is idempotent: regions it manages are wrapped in
<!-- layout:NAME --> ... <!-- /layout:NAME --> markers and are replaced on
each run, so edit the templates below and re-run rather than editing the
header/footer by hand in each page.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PAGES = [
    "index.html", "about.html", "team.html", "development-model.html", "impact.html",
    "education.html", "culture.html", "identity-project.html", "community.html",
    "innovation.html", "programs.html", "partnerships.html", "news.html",
    "get-involved.html", "support.html", "support-donate.html", "contact.html",
    "corporate-profile.html", "stories.html", "404.html",
]

# Page -> which nav item is "current"
ACTIVE = {p: p for p in PAGES}
ACTIVE.update({
    "support-donate.html": "support.html",
    "stories.html": "news.html",
    "corporate-profile.html": "about.html",
})

PRIMARY = [
    ("about.html", "About"),
    ("development-model.html", "Our Model"),
    ("education.html", "Education"),
    ("culture.html", "Culture"),
    ("community.html", "Communities"),
    ("programs.html", "Programs"),
]

DRAWER = [
    ("The Foundation", [
        ("index.html", "Home"),
        ("about.html", "About Us"),
        ("team.html", "Our Team"),
        ("development-model.html", "Development Model"),
        ("impact.html", "Impact"),
        ("corporate-profile.html", "Corporate Profile"),
    ]),
    ("Our Work", [
        ("education.html", "Education"),
        ("culture.html", "Culture &amp; Heritage"),
        ("identity-project.html", "Identity Project"),
        ("community.html", "Community Transformation"),
        ("innovation.html", "Innovation &amp; Enterprise"),
        ("programs.html", "Programs &amp; Projects"),
    ]),
    ("Engage", [
        ("partnerships.html", "Partnerships"),
        ("news.html", "News &amp; Events"),
        ("get-involved.html", "Get Involved"),
        ("support.html", "Donate"),
        ("contact.html", "Contact"),
    ]),
]

EMAIL = "info@joshualegacyfoundation.org"
PHONE_DISPLAY = "+231 772 257 667"
PHONE_TEL = "+231772257667"

# --------------------------------------------------------------------------
# Icon sprite (stroke icons on a 24x24 grid)
# --------------------------------------------------------------------------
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


def sprite():
    symbols = "".join(
        f'<symbol id="i-{name}" viewBox="0 0 24 24">{body}</symbol>' for name, body in ICONS.items()
    )
    return ('<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">'
            f'{symbols}</svg>')


def icon(name, extra=""):
    cls = "icon" + (f" {extra}" if extra else "")
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


STAR = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" '
        'd="M12 2.2l2.9 6.3 6.9.7-5.2 4.6 1.5 6.8L12 17.1l-6.1 3.5 1.5-6.8-5.2-4.6 6.9-.7L12 2.2Z"/></svg>')


def brand(tag="a", href="index.html"):
    attrs = f' href="{href}" aria-label="Joshua Legacy Foundation, home"' if tag == "a" else ""
    return (f'<{tag} class="brand"{attrs}>'
            f'<span class="brand-mark">{STAR}</span>'
            '<span class="brand-text"><span class="brand-name">Joshua Legacy Foundation</span>'
            '<span class="brand-sub">Liberia &middot; Est. 2020</span></span>'
            f'</{tag}>')


def cur(page, href):
    return ' aria-current="page"' if ACTIVE.get(page) == href else ""


def header(page):
    primary = "".join(
        f'<li><a href="{href}"{cur(page, href)}>{label}</a></li>' for href, label in PRIMARY
    )
    groups = ""
    for title, links in DRAWER:
        items = "".join(
            f'<li><a href="{href}"{cur(page, href)}>{label}{icon("arrow-right")}</a></li>'
            for href, label in links
        )
        groups += f'<div class="drawer-group"><h2>{title}</h2><ul>{items}</ul></div>'

    return f'''<a class="skip-link" href="#main">Skip to content</a>
  <div class="scroll-progress" aria-hidden="true"><span></span></div>
  <header class="site-header" id="navbar">
    <div class="container header-inner">
      {brand()}
      <nav class="primary-nav" aria-label="Primary">
        <ul>{primary}</ul>
      </nav>
      <div class="header-actions">
        <a href="support.html" class="btn btn-primary btn-sm btn-donate">{icon("heart")}Donate</a>
        <button class="menu-btn" id="menuToggleBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="navDrawer">
          <span class="bars" aria-hidden="true"><span></span><span></span></span><span class="menu-label">Menu</span>
        </button>
      </div>
    </div>
  </header>
  <div class="nav-backdrop" id="navBackdrop" aria-hidden="true"></div>
  <div class="site-drawer" id="navDrawer" role="dialog" aria-modal="true" aria-label="Site menu">
    <div class="drawer-head">
      {brand("div")}
      <button class="drawer-close-btn" id="drawerCloseBtn" type="button" aria-label="Close menu">{icon("x")}</button>
    </div>
    <nav class="drawer-body" aria-label="All pages">{groups}</nav>
    <div class="drawer-foot">
      <a href="support.html" class="btn btn-gold">{icon("heart")}Support the foundation</a>
      <div class="drawer-contact">
        <a href="mailto:{EMAIL}">{icon("mail")}{EMAIL}</a>
        <a href="tel:{PHONE_TEL}">{icon("phone")}{PHONE_DISPLAY}</a>
        <span>{icon("map-pin")}Monrovia, Liberia &middot; All 15 counties</span>
      </div>
    </div>
  </div>'''


def footer():
    return f'''<footer class="site-footer">
    <div class="container">
      <div class="footer-news">
        <div>
          <h2>News from the journey, <em>straight to your inbox.</em></h2>
          <p>Program updates, project milestones, events and ways to take part. No spam, ever.</p>
        </div>
        <form class="newsletter-form" action="https://formsubmit.co/tolbertinnovationhub@gmail.com" method="POST" data-subject="Newsletter sign-up"><input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">
          <div class="news-form">
            <label class="visually-hidden" for="newsletter-email">Email address</label>
            <input type="email" id="newsletter-email" name="email" placeholder="Your email address" autocomplete="email" required>
            <button type="submit" class="btn btn-gold">Subscribe</button>
          </div>
          <p class="form-status" role="status" aria-live="polite"></p>
        </form>
      </div>
      <div class="footer-main">
        <div class="footer-about">
          {brand()}
          <p>A faith-inspired development institution building self-reliant, wholesome functioning communities across Liberia.</p>
          <p class="footer-motto">Leading communities from wilderness to promise, function and wholesomeness.</p>
        </div>
        <div class="footer-col">
          <h3>Our Work</h3>
          <ul>
            <li><a href="about.html">About Us</a></li>
            <li><a href="team.html">Our Team</a></li>
            <li><a href="development-model.html">Development Model</a></li>
            <li><a href="education.html">Education</a></li>
            <li><a href="culture.html">Culture &amp; Heritage</a></li>
            <li><a href="community.html">Community Transformation</a></li>
            <li><a href="innovation.html">Innovation &amp; Enterprise</a></li>
            <li><a href="programs.html">Programs &amp; Projects</a></li>
            <li><a href="impact.html">Impact</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h3>Engage</h3>
          <ul>
            <li><a href="partnerships.html">Partnerships</a></li>
            <li><a href="news.html">News &amp; Events</a></li>
            <li><a href="get-involved.html">Get Involved</a></li>
            <li><a href="support.html">Donate</a></li>
            <li><a href="contact.html">Contact Us</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h3>Contact</h3>
          <ul class="footer-contact">
            <li>{icon("map-pin")}<span>Monrovia, Liberia<br>Serving all 15 counties &amp; the Mano River Union</span></li>
            <li>{icon("phone")}<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
            <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li>{icon("user")}<span>Point of contact: Mr. John Magero</span></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom-bar">
        <p>&copy; <span id="footerYear">2026</span> Joshua Legacy Foundation &middot; Monrovia, Liberia &middot; Registered NGO</p>
        <p>Rooted in Culture. Rising in Excellence. &middot; Powered by Tolbert Innovation Hub</p>
      </div>
    </div>
  </footer>
  <a href="#main" class="to-top" aria-label="Back to top">{icon("arrow-right")}</a>'''


HEAD = '''<meta name="theme-color" content="#0A1F44">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230A1F44'/%3E%3Cpath fill='%23fff' d='M16 6.5l2.6 5.6 6.1.6-4.6 4.1 1.3 6-5.4-3.1-5.4 3.1 1.3-6-4.6-4.1 6.1-.6z'/%3E%3C/svg%3E">
  <link rel="preconnect" href="https://i.ibb.co">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700&family=Inter:wght@400;500;600;700&display=swap">
  <link rel="stylesheet" href="styles.css">
  <link rel="stylesheet" href="theme.css">'''


SITE = "https://joshualegacyfoundation.org/"
SHARE_IMAGE = "https://i.ibb.co/svyTxdRd/IMG-20260412-WA0057.jpg"


def _attr(text):
    return text.replace('"', "&quot;")


def social_meta(page, html):
    """Open Graph / Twitter tags built from the page's own title and description."""
    title = re.search(r"<title>(.*?)</title>", html, re.S)
    desc = re.search(r'<meta name="description"\s+content="([^"]*)"', html)
    title = title.group(1).strip() if title else "Joshua Legacy Foundation"
    desc = desc.group(1).strip() if desc else ""
    url = SITE if page == "index.html" else SITE + page
    tags = [
        f'<meta property="og:site_name" content="Joshua Legacy Foundation">',
        f'<meta property="og:type" content="website">',
        f'<meta property="og:title" content="{_attr(title)}">',
        f'<meta property="og:description" content="{_attr(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{SHARE_IMAGE}">',
        f'<meta name="twitter:card" content="summary_large_image">',
    ]
    if 'rel="canonical"' not in html.split("<!-- layout:meta -->")[0] + html.split("<!-- /layout:meta -->")[-1]:
        tags.insert(0, f'<link rel="canonical" href="{url}">')
    return "\n  ".join(tags)


def region(name, body):
    return f"<!-- layout:{name} -->\n  {body}\n  <!-- /layout:{name} -->"


def replace_region(html, name, body):
    pat = re.compile(rf"<!-- layout:{name} -->.*?<!-- /layout:{name} -->", re.S)
    return pat.sub(lambda _: region(name, body), html, count=1)


def process(page):
    path = ROOT / page
    with open(path, encoding="utf-8", newline="") as fh:
        html = fh.read()
    crlf = "\r\n" in html
    html = html.replace("\r\n", "\n")

    # ---- <head>: fonts, stylesheets, favicon -------------------------------
    if "<!-- layout:head -->" in html:
        html = replace_region(html, "head", HEAD)
    else:
        html = re.sub(r'\s*<link rel="stylesheet" href="styles\.css">', "", html, count=1)
        html = html.replace("</title>", "</title>\n  " + region("head", HEAD), 1)

    # ---- social sharing tags (pages that don't hand-write their own) -------
    if "<!-- layout:meta -->" in html:
        html = replace_region(html, "meta", social_meta(page, html))
    elif 'property="og:title"' not in html and page != "404.html":
        html = html.replace("<!-- /layout:head -->", "<!-- /layout:head -->\n  " + region("meta", social_meta(page, html)), 1)

    # ---- header + drawer ---------------------------------------------------
    if "<!-- layout:header -->" in html:
        html = replace_region(html, "header", header(page))
    else:
        start = html.find('<nav class="navbar"')
        if start == -1:
            raise SystemExit(f"{page}: no navbar found")
        drawer = html.find('id="navDrawer"', start)
        end = html.find("</nav>", drawer if drawer != -1 else start)
        # if a drawer exists, the first </nav> after it closes the drawer;
        # without one, the first </nav> closes the navbar
        end += len("</nav>")
        # include a trailing backdrop div if it sits right after
        tail = re.match(r'\s*<div class="nav-backdrop"[^>]*></div>', html[end:])
        if tail:
            end += tail.end()
        html = html[:start] + region("header", header(page)) + "\n  <main id=\"main\">" + html[end:]

    # ---- footer ------------------------------------------------------------
    if "<!-- layout:footer -->" in html:
        html = replace_region(html, "footer", footer())
    else:
        start = html.find('<footer class="footer">')
        end = html.find("</footer>", start) + len("</footer>")
        if start == -1:
            raise SystemExit(f"{page}: no footer found")
        html = html[:start] + "</main>\n\n  " + region("footer", footer()) + html[end:]

    # ---- icon sprite right after <body> -----------------------------------
    if "<!-- layout:sprite -->" in html:
        html = replace_region(html, "sprite", sprite())
    else:
        html = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n  " + region("sprite", sprite()), html, count=1)

    # ---- mark JS availability (lets CSS show content when JS is off) -----
    html = re.sub(r'<html lang="en"(?: class="no-js")?>', '<html lang="en" class="no-js">', html, count=1)

    if crlf:
        html = html.replace("\n", "\r\n")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(html)
    print("updated", page)


if __name__ == "__main__":
    for p in PAGES:
        process(p)
