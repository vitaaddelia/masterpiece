#!/usr/bin/env python3
"""Builds the static portfolio into ./site.

Edit SITE and PROJECTS below, then run:  python3 build.py
Only the HTML pages and generated SVG art are rewritten; css/ and js/ are left alone.
Nothing here is needed at runtime: the site folder is plain static files.
"""
import hashlib, html, pathlib

ROOT = pathlib.Path(__file__).parent / "site"

SITE = {
    "name": "Juno Hart",
    "first": "Juno",
    "logo": 'j<b>.</b>h',
    "role": "Product Designer",
    "city": "Melbourne, AU",
    "status": "Open to new roles",
    "email": "hello@example.com",
    "phone": "+61400000000",
    "linkedin": "https://www.linkedin.com/",
    "dribbble": "https://dribbble.com/",
    "resume": "files/resume.pdf",
    "year": 2026,
    "url": "https://example.com",
}

# Each project shows only once its cover image is in site/images/works/<slug>/.
# images: (file, caption). Files that are missing are skipped, so you can add them later.
# featured=True puts the project's icon on the home page (keep it to about 8).
PROJECTS_ALL = [
    dict(slug="alternate-worlds", title="Alternate Worlds", kind="UX Design", line="Search that finds the series, not just the issue.",
         client="Alternate Worlds", c1="#0b3d91", c2="#3d7be0", shape="AW", featured=True, cover="search-results.webp",
         summary="Searching “batman” on the old site returned 5,473 products as a long list of category links. Getting from the search box to an actual comic took four steps through nested lists, with no covers or prices until the very end.",
         did=["Category chips at the top so shoppers can switch between comics, books, toys and games without leaving results",
              "Series grouped into accordion cards with cover thumbnails, publisher, years, product count and price range",
              "Opening a series shows product cards with quantity and add-to-cart right in the list",
              "Product card states for new, sale price, quantity and “Ordered 2 days ago” reminders"],
         images=[("old-flow.webp", "Before: four steps through nested category lists to reach a comic."),
                 ("new-flow.webp", "After: pick a series, then shop its issues in place."),
                 ("series-list.webp", "Series results as accordion cards."),
                 ("series-open.webp", "An opened series with product cards."),
                 ("components.webp", "Accordion and product card states."),
                 ("home.webp", "Home page with shop-by-category.")]),
    dict(slug="pet-food-quiz", title="Pet Food Quiz", kind="Product Design", line="A feeding plan built around your dog.",
         client="Pet food subscription", c1="#237c4f", c2="#7cc79b", shape="PF", featured=True, cover="cover.webp",
         summary="A sign-up quiz that turns a dog's details and health needs into a daily portion, a transition plan and a delivery schedule.",
         did=["Optional health step: tick what applies, or skip it", "Daily portion with cost per day, days until next delivery and calories",
              "Transitional feeding guide for switching food over ten days", "Delivery frequency timed to land just before the bag runs out"],
         images=[("health-step.gif", "Health needs step."), ("feeding-plan.gif", "Daily portion, feeding guide and delivery frequency.")]),
    dict(slug="clinix", title="Clinix · Notes · memos", kind="Product Design", line="One healthcare platform, three brands.",
         client="Healthcare ERP", c1="#2f9e44", c2="#8fd19e", shape="C", featured=True, cover="white-label.webp",
         summary="A healthcare ERP sold under three brands. I designed the shared system so each brand gets its own colour and logo on the same screens.",
         did=["White-label theming across Clinix, Notes and memos", "Patient information tables with search, filters and reports",
              "Patient list by department with vitals at a glance", "Medical record view with health history and SOAPE notes", "Marketing site for the product family"],
         images=[("white-label.webp", "The same screen themed for three brands."), ("patient-list.webp", "Patient list with daily schedule and vitals."),
                 ("medical-record.webp", "Patient medical record."), ("landing.gif", "memos marketing site.")]),
    dict(slug="literacy-works", title="Literacy Works", kind="UI Design", line="Making literacy easy in every subject.",
         client="Literacy Works", c1="#1d3b6e", c2="#22a7e0", shape="LW", featured=True, cover="site.webp",
         summary="An online store for secondary-school literacy workbooks, organised by subject so teachers can find the right book fast.",
         did=["Subject tiles with colour coding", "Product pages with format options", "Performance and accessibility pass"],
         stats=[("97", "Lighthouse performance"), ("100", "Accessibility"), ("100", "SEO")],
         images=[("site.webp", "Home, subjects and product page."), ("lighthouse.webp", "Lighthouse results after the rebuild.")]),
    dict(slug="byron-bay-candles", title="Byron Bay Candles", kind="UX Design", line="A calmer three-step checkout.",
         client="Byron Bay Candles", c1="#b4967a", c2="#e8d9c8", shape="BB", featured=True, cover="checkout.webp",
         summary="A mobile checkout split into three clear steps: account, recipient details and payment, with guest checkout up front.",
         did=["Guest checkout first, with the option to sign in", "Steps that open one at a time", "Order summary always in reach"],
         images=[("checkout.webp", "Secure checkout on mobile.")]),
    dict(slug="zapatos", title="Zapatos", kind="UI Design", line="Fresh drops, front and centre.",
         client="Zapatos", c1="#111318", c2="#5b5f6b", shape="Z", featured=True, cover="home.webp",
         summary="A sneaker store home page that leads with new drops, then helps shoppers find their pair by category and brand.",
         did=["Bold hero with trust points", "Shop-by-category grid", "Brands strip, blog and newsletter sign-up"],
         images=[("home.webp", "Home page, top and bottom.")]),
    dict(slug="media-alacarte", title="Media Alacarte", kind="Dashboard", line="Marketing data that tells you what to do next.",
         client="Media Alacarte", c1="#e0115f", c2="#ff8fb8", shape="MA", featured=True, cover="dashboard.webp",
         summary="A marketing performance dashboard with a performance score, conversions by channel and an assistant that turns the week's data into a plan.",
         did=["Smart performance rating", "Conversions and top channels", "“Create new insight” assistant"],
         images=[("dashboard.webp", "Overview dashboard.")]),
    dict(slug="the-holy-art", title="The Holy Art", kind="UI Design", line="A gallery site for emerging artists.",
         client="The Holy Art", c1="#1a1a1a", c2="#f2c94c", shape="HA", featured=True, cover="site.webp",
         summary="A dark, gallery-style site for an art community: exhibitions, ways to join or exhibit, and their Instagram.",
         did=["Exhibition carousel with ticket links", "Join and exhibit calls to action", "Instagram and contact sections"],
         images=[("site.webp", "Our Work page.")]),
    dict(slug="jackie-mack", title="Jackie Mack", kind="UX Audit", line="Jewellery store home page audit.",
         client="Jackie Mack Designs", c1="#c9a45c", c2="#f1e3c4", shape="JM", cover="audit.webp",
         summary="A UX review of a jewellery store's home page, with notes on logo spacing, main categories, category thumbnails, the cart and courtesy navigation.",
         images=[("audit.webp", "Annotated home page.")]),
    dict(slug="gourmet-basket", title="Gourmet Basket", kind="UX Audit", line="Making hamper listings easier to shop.",
         client="Gourmet Basket", c1="#2b2620", c2="#b08d57", shape="GB", cover="audit.webp",
         summary="A UX review of a gift-hamper category page, recommending real product images, key attributes in the list and a secondary thumbnail on hover.",
         images=[("audit.webp", "Annotated category page.")]),
    dict(slug="skincare", title="Tallow Skincare", kind="UI Design", line="Ingredients that explain themselves.",
         client="Skincare brand", c1="#a8834f", c2="#efe3cf", shape="TS", cover="ingredients.gif",
         summary="An ingredients section for a German skincare brand: each card shows what the ingredient does and which skin problems it solves.",
         images=[("ingredients.gif", "Ingredient cards.")]),
    dict(slug="meine-arbeitsschuhe", title="Meine Arbeitsschuhe", kind="UI Design", line="A product page built on proof.",
         client="Meine Arbeitsschuhe", c1="#1b1b1b", c2="#f5a623", shape="MS", cover="pdp.webp",
         summary="A mobile product page for safety shoes that leads with a strong product shot, gallery thumbnails and social proof.",
         images=[("pdp.webp", "Mobile product page.")]),
    dict(slug="screenprinters", title="Screenprinters", kind="UI Design", line="Software and supplies, simply sold.",
         client="Screenprinters", c1="#1f5eff", c2="#8fc1ff", shape="SP", cover="mobile.webp",
         summary="A mobile store for screen-printing software, with a clear hero, product search and bundle offers.",
         images=[("mobile.webp", "Mobile home page.")]),
    dict(slug="freediving", title="Freediving School", kind="UI Design", line="Courses that start under water.",
         client="Freediving school", c1="#0a4f8a", c2="#47b3e6", shape="FD", cover="site.gif",
         summary="A website for a freediving school with courses, locations and testimonials, led by full-width underwater footage.",
         images=[("site.gif", "Home page.")]),
    dict(slug="register", title="Sign-up Page", kind="UI Design", line="Sign-up that sells the benefits.",
         client="Dancewear store", c1="#111318", c2="#c9ced8", shape="R", cover="register.webp",
         summary="A register page that lists what members get before asking for details, set against full-bleed brand photography.",
         images=[("register.webp", "Register page.")]),
]

WORKS = ROOT / "images" / "works"
PROJECTS = [pr for pr in PROJECTS_ALL if (WORKS / pr["slug"] / pr["cover"]).exists()]

ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M3.3 14c-.4 0-.7-.1-.9-.4A1.3 1.3 0 0 1 2 12.7V3.3c0-.4.1-.7.4-.9.2-.3.5-.4.9-.4H8v1.3H3.3v9.4h9.4V8H14v4.7c0 .4-.1.7-.4.9-.2.3-.5.4-.9.4H3.3Zm3.2-3.5-1-1 6.2-6.2H9.3V2H14v4.7h-1.3V4.3l-6.2 6.2Z"/></svg>'
NEXT = '<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M2 7.25h9.6L7.4 3.06 8.46 2 14.46 8l-6 6-1.06-1.06 4.2-4.19H2v-1.5Z"/></svg>'
e = html.escape
ver = lambda f: hashlib.md5((ROOT / f).read_bytes()).hexdigest()[:8]   # cache-busting


def head(title, desc, depth, home=False):
    p = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE['url']}/images/og.svg">
<meta name="theme-color" content="#e9eef7">
<link rel="icon" type="image/svg+xml" href="{p}images/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500&amp;display=swap">
<link rel="stylesheet" href="{p}css/style.css?v={ver('css/style.css')}">
</head>
<body>
<div class="card">
<canvas class="bg-fluid" aria-hidden="true"></canvas>
<canvas class="bg-pixels" aria-hidden="true"></canvas>
<div class="scroller{' home' if home else ''}">
"""


def topbar(active, depth):
    p = "../" * depth
    items = [("index.html", "Home"), ("about.html", "About"), ("works.html", "Works"), ("contact.html", "Contact")]
    links = "".join(
        f'<a class="nav__item" href="{p}{h}"{" aria-current=\"page\"" if n == active else ""}><small>{i}</small><span data-roll="{n}"></span></a>'
        for i, (h, n) in enumerate(items, 1))
    return f"""<header class="topbar">
  <nav class="nav" aria-label="Main">
    <a class="nav__logo" href="{p}index.html" aria-label="{e(SITE['name'])}, home">{SITE['logo']}</a>
    <button class="nav__burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav-items"><span></span><span></span></button>
    <div class="nav__items" id="nav-items">{links}</div>
  </nav>
  <div class="actions">
    <span class="pill pill--clock" data-clock aria-label="Local time">&nbsp;</span>
    <span class="pill"><span class="dot" aria-hidden="true"></span>{e(SITE['status'])}</span>
    <a class="pill pill--dark" href="mailto:{SITE['email']}"><span data-roll="Contact me"></span>{ARROW}</a>
  </div>
</header>
"""


def footer(depth):
    p = "../" * depth
    return f"""<footer class="footer">
  <p class="footer__copy">© {SITE['year']} {e(SITE['name'])}</p>
  <ul class="footer__links">
    <li><a href="{SITE['linkedin']}" target="_blank" rel="noopener">LinkedIn</a></li>
    <li><a href="{SITE['dribbble']}" target="_blank" rel="noopener">Dribbble</a></li>
    <li><a href="mailto:{SITE['email']}">Email</a></li>
    <li><a href="{p}{SITE['resume']}" target="_blank" rel="noopener">Resume</a></li>
  </ul>
</footer>
</div>
</div>
<script src="{p}js/main.js?v={ver('js/main.js')}" defer></script>
</body>
</html>
"""


def page(path, title, desc, active, body, depth=0, home=False):
    out = head(title, desc, depth, home) + topbar(active, depth) + body + footer(depth)
    (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / path).write_text(out)


# ---------------- generated art ----------------
def icon_svg(pr):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{pr['c1']}"/><stop offset="1" stop-color="{pr['c2']}"/></linearGradient></defs>
<rect width="64" height="64" fill="url(#g)"/>
<circle cx="50" cy="12" r="18" fill="#fff" opacity=".14"/>
<text x="32" y="43" text-anchor="middle" font-family="Inter Tight, Helvetica, Arial, sans-serif" font-size="{26 if len(pr['shape']) < 2 else 22}" font-weight="600" fill="#fff">{pr['shape']}</text>
</svg>"""


def write_assets():
    (ROOT / "images/icons").mkdir(parents=True, exist_ok=True)
    (ROOT / "images/works").mkdir(parents=True, exist_ok=True)
    for old in (ROOT / "images/icons").glob("*.svg"):
        old.unlink()
    for pr in PROJECTS:
        (ROOT / f"images/icons/{pr['slug']}.svg").write_text(icon_svg(pr))
    (ROOT / "images/favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#2f6bff"/>'
        '<circle cx="24" cy="30" r="6" fill="#fff"/><circle cx="40" cy="30" r="6" fill="#fff"/>'
        '<path d="M24 42 Q32 49 40 42" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/></svg>')
    (ROOT / "images/og.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#e9eef7"/>'
        f'<circle cx="950" cy="120" r="320" fill="#fff"/><circle cx="200" cy="560" r="260" fill="#cddcfa"/>'
        f'<text x="80" y="330" font-family="Helvetica, Arial, sans-serif" font-size="84" fill="#111318">{e(SITE["name"])}</text>'
        f'<text x="80" y="410" font-family="Helvetica, Arial, sans-serif" font-size="40" fill="#4b5160">{e(SITE["role"])} · {e(SITE["city"])}</text></svg>')


def avatar(cls="avatar", attrs=""):
    # Put your own avatar at site/images/avatar.png (transparent PNG) to replace the drawn one.
    img = '<img src="images/avatar.png" alt="" draggable="false">' if (ROOT / "images/avatar.png").exists() else ""
    return f'<div class="{cls}{" avatar--img" if img else ""}"{attrs}>{img}</div>'


def icon_src(pr):
    # A real logo in site/images/logos/<slug>.(svg|webp|png) wins; otherwise a generated letter tile.
    for ext in ("svg", "webp", "png"):
        if (ROOT / f"images/logos/{pr['slug']}.{ext}").exists():
            return f"images/logos/{pr['slug']}.{ext}"
    return f"images/icons/{pr['slug']}.svg"


# ---------------- pages ----------------
def build():
    write_assets()
    n, role, city = SITE["name"], SITE["role"], SITE["city"]
    home_avatar = avatar(attrs=' role="button" tabindex="0" aria-label="Say hi to ' + e(SITE["first"]) + '"')
    plain_avatar = avatar(attrs=' aria-hidden="true"')

    # Home
    files = "".join(f"""<a class="file is-hidden" href="works/{pr['slug']}.html" data-ql-img="images/works/{pr['slug']}/{pr['cover']}" data-ql-title="{e(pr['title'])}" data-ql-kind="{e(pr['kind'])}" data-ql-line="{e(pr['line'])}"><span class="file__icon"><img src="{icon_src(pr)}" width="64" height="64" alt="" draggable="false"></span><span class="file__label">{e(pr['title'])}</span><span class="sr-only"> — view the {e(pr['title'])} case study</span></a>""" for pr in [x for x in PROJECTS if x.get("featured")][:8])
    page("index.html", f"{n} — {role}, {city}", f"Portfolio of {n}, a {role} based in {city}.", "Home", f"""<main>
<h1 class="sr-only">{e(n)} — {e(role)} based in {e(city)}</h1>
<div class="stage"><div class="stage__origin">
  <nav class="files" aria-label="Selected projects">{files}</nav>
  <div class="hero">
    <div class="bubble-wrap" aria-live="polite"><p class="bubble"><span class="bubble__text">loading 0%</span></p><svg class="bubble-tail" viewBox="0 0 14 10" aria-hidden="true"><path fill="#fff" d="M0 0h14C9 2 6 5 3 10 3 6 2 3 0 0Z"/></svg></div>
    {home_avatar}
    <p class="hero__intro">Hi, I'm {e(SITE['first'])}, a {e(role)}<br> based in {e(city)}.</p>
  </div>
</div></div>
</main>
""", home=True)

    # Works
    cards = "".join(f"""<a class="work reveal" href="works/{pr['slug']}.html" style="transition-delay:{(i % 2) * 90}ms">
  <div class="work__media"><img src="images/works/{pr['slug']}/{pr['cover']}" alt="{e(pr['title'])} project preview" loading="lazy"></div>
  <div class="work__meta"><div><div class="work__title">{e(pr['title'])}</div><div class="work__line">{e(pr['line'])}</div></div><span class="work__kind">{e(pr['kind'])}</span><span class="work__arrow">{NEXT}</span></div>
</a>""" for i, pr in enumerate(PROJECTS))
    page("works.html", f"Works — {n}", f"Selected product, UI and UX work by {n}.", "Works", f"""<main class="page"><div class="wrap">
  <section class="intro-block"><h1 class="lead words">Built on clarity. Obsessed with effortless interaction. Here are a few projects I'm proud of.</h1></section>
  <div class="works-grid">{cards}</div>
</div></main>
""")

    # About
    exp = [("Halcyon Finance", "Lead Product Designer", "2025 — Now"), ("Northbeam Studio", "Product Designer", "2022 — 2025"),
           ("Freelance", "UI / UX Designer", "2020 — 2022"), ("Pixel & Co.", "Design Intern", "2019 — 2020")]
    rows = "".join(f"<li><span>{a}</span><span>{b}</span><span>{c}</span></li>" for a, b, c in exp)
    skills = ["Product strategy", "User research", "Interaction design", "Design systems", "Prototyping", "Accessibility", "Usability testing", "Front-end (HTML/CSS/JS)"]
    tools = ["Figma", "FigJam", "Framer", "Protopie", "Webflow", "Notion", "Linear", "VS Code"]
    chips = lambda xs: '<div class="chips">' + "".join(f'<span class="chip">{x}</span>' for x in xs) + "</div>"
    page("about.html", f"About — {n}", f"About {n}, {role} based in {city}.", "About", f"""<main class="page"><div class="wrap">
  <section class="about-hero">
    {plain_avatar}
    <h1 class="lead">Hi, I'm {e(SITE['first'])}. I'm a {e(role)} based in {e(city)}, and I love making complex products feel simple, playful and inclusive.</h1>
    <button class="pill pill--dark scroll-btn" type="button" data-scroll-to="#more"><span data-roll="Scroll"></span><svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M7.25 2v9.6L3.06 7.4 2 8.46l6 6 6-6-1.06-1.06-4.19 4.2V2h-1.5Z"/></svg></button>
  </section>
  <section class="split reveal" id="more"><h2>Story</h2><div class="prose">
    <p>I started out making posters for friends' gigs, then fell for the moment a design becomes something people can actually use. Since then I've worked across fintech, health, retail and logistics.</p>
    <p>My process is simple: understand the problem, sketch a lot, test early, and keep the team close. I care about the details nobody notices until they're missing.</p>
  </div></section>
  {'<section class="split reveal"><h2>How I work</h2><div><div class="prose"><p>Every design goes through rounds of review with designers, my manager, the client, developers and QA before it ships.</p></div><img class="process-img" src="images/process.webp" alt="Review rounds from first draft to fifth draft" loading="lazy"></div></section>' if (ROOT / "images/process.webp").exists() else ''}
  <section class="split reveal"><h2>Experience</h2><ul class="rows">{rows}</ul></section>
  <section class="split reveal"><h2>What I do</h2>{chips(skills)}</section>
  <section class="split reveal"><h2>Toolbox</h2>{chips(tools)}</section>
</div></main>
""")

    # Contact
    cards = [("Email", SITE["email"], f"mailto:{SITE['email']}"), ("LinkedIn", "Let's connect", SITE["linkedin"]),
             ("Dribbble", "See shots", SITE["dribbble"]), ("Resume", "Download PDF", SITE["resume"])]
    grid = "".join(f'<a class="contact__card reveal" href="{h}"{" target=\"_blank\" rel=\"noopener\"" if h.startswith("http") or h.endswith(".pdf") else ""}><small>{a}</small><span>{b} {NEXT}</span></a>' for a, b, h in cards)
    page("contact.html", f"Contact — {n}", f"Get in touch with {n}.", "Contact", f"""<main class="page"><div class="wrap">
  <section class="contact">
    <p class="eyebrow">Contact</p>
    <h1 class="display">Got a project, a role,<br>or just want to say hi?</h1>
    <div class="contact__mail"><a href="mailto:{SITE['email']}">{SITE['email']}</a>
      <button class="pill copy-btn" type="button" data-copy="{SITE['email']}"><span class="copy-label">Copy</span></button></div>
    <div class="contact__grid">{grid}</div>
  </section>
</div></main>
""")

    # Case studies
    for i, pr in enumerate(PROJECTS):
        nxt = PROJECTS[(i + 1) % len(PROJECTS)]
        s = pr["slug"]
        imgs = [(f, c) for f, c in pr.get("images", []) if (WORKS / s / f).exists()]
        figs = "".join(f'<figure class="cs-fig reveal"><img src="../images/works/{s}/{f}" alt="{e(c)}" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for f, c in imgs)
        did = "".join(f"<li>{e(x)}</li>" for x in pr.get("did", []))
        did_html = f'<section class="cs-section reveal"><h2>What I did</h2><ul class="ticks">{did}</ul></section>' if did else ""
        stats = "".join(f'<div class="stat"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in pr.get("stats", []))
        stats_html = f'<section class="cs-section reveal"><h2>Results</h2><div class="stats">{stats}</div></section>' if stats else ""
        meta = [("Client", pr.get("client")), ("Type", pr["kind"]), ("Role", pr.get("role")), ("Year", pr.get("year"))]
        meta_html = "".join(f"<div><dt>{a}</dt><dd>{e(b)}</dd></div>" for a, b in meta if b)
        hero = pr["cover"] if not pr["cover"].startswith("cover") else (imgs[0][0] if imgs else pr["cover"])
        page(f"works/{s}.html", f"{pr['title']} — {n}", f"{pr['title']}: {pr['line']} A {pr['kind'].lower()} project by {n}.", "Works", f"""<main class="page"><div class="wrap">
  <header class="cs-head">
    <a class="back" href="../works.html">← All works</a>
    <p class="eyebrow">{e(pr['kind'])}</p>
    <h1 class="display">{e(pr['title'])}<br><span style="color:var(--muted)">{e(pr['line'])}</span></h1>
    <dl class="cs-meta">{meta_html}</dl>
  </header>
  <div class="cs-hero reveal"><img src="../images/works/{s}/{hero}" alt="{e(pr['title'])}"></div>
  <section class="cs-section reveal"><h2>Overview</h2><div class="prose"><p>{e(pr['summary'])}</p></div></section>
  {did_html}
  <div class="cs-figs">{figs}</div>
  {stats_html}
  <a class="next" href="{nxt['slug']}.html"><div><small>Next project</small><b>{e(nxt['title'])}</b></div><span class="work__arrow">{NEXT}</span></a>
</div></main>
""", depth=1)
    for old in (ROOT / "works").glob("*.html"):
        if old.stem not in {pr["slug"] for pr in PROJECTS}:
            old.unlink()

    # 404
    page("404.html", f"Not found — {n}", "Page not found.", "", f"""<main class="page"><div class="wrap"><section class="about-hero">
  {plain_avatar}<h1 class="display">Oops, wrong turn.</h1>
  <a class="pill pill--dark" href="/index.html"><span data-roll="Back home"></span></a></section></div></main>
""")
    # 404 can be served at any depth, so give it root-absolute asset paths
    p404 = ROOT / "404.html"
    t = p404.read_text()
    for a in ('href="css/', 'href="images/', 'src="js/', 'href="index.html', 'href="about.html', 'href="works.html', 'href="contact.html', 'href="files/', 'src="images/'):
        t = t.replace(a, a[:-len(a.split('"')[1])] + "/" + a.split('"')[1])
    p404.write_text(t)

    # placeholder résumé so the link works until you add your own
    pdf = ROOT / SITE["resume"]
    if not pdf.exists():
        pdf.parent.mkdir(parents=True, exist_ok=True)
        text = f"{SITE['name']} - Resume (placeholder). Replace site/{SITE['resume']} with your own PDF."
        stream = f"BT /F1 14 Tf 60 760 Td ({text}) Tj ET".encode()
        objs = [b"<< /Type /Catalog /Pages 2 0 R >>", b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
                b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
                b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream",
                b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
        out, offs = bytearray(b"%PDF-1.4\n"), []
        for i, o in enumerate(objs, 1):
            offs.append(len(out)); out += b"%d 0 obj\n" % i + o + b"\nendobj\n"
        x = len(out)
        out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1) + b"".join(b"%010d 00000 n \n" % o for o in offs)
        out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, x)
        pdf.write_bytes(out)
    print("built", ROOT)


if __name__ == "__main__":
    build()
