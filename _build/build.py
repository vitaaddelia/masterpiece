#!/usr/bin/env python3
"""Builds Vita Addelia's portfolio into ./site.

Content comes from ./source (the original site): case studies, articles and the resume are
taken from those pages as they are, then dressed in the new design. The home, about, works,
writing and contact pages are generated from the data below.

    python3 build.py        # rebuilds ./site (css/style.css and js/main.js are left alone)
"""
import datetime, hashlib, html, json, pathlib, re, shutil, subprocess

HERE = pathlib.Path(__file__).parent
SRC = HERE / "source"
# inside the repo (_build/) the site is built into the repo itself; standalone it goes to ./site
ROOT = HERE.parent if HERE.name == "_build" else HERE / "site"
THEME = HERE / "theme"
e = html.escape

SITE = {
    "name": "Vita Addelia",
    "first": "Vita",
    "role": "Creative strategist & UI/UX designer for DTC brands",
    "email": "hola.vitaaddelia@gmail.com",
    "linkedin": "https://www.linkedin.com/in/vitaaddelia/",
    "recommendations": "https://www.linkedin.com/in/vitaaddelia/details/recommendations/",
    "resume_pdf": "Vita-Addelia-Resume.pdf",
    "url": "https://vitadesign.vercel.app",
    "year": 2026,
    "status": "Available for new opportunities",
    "where": "Remote · works from anywhere",
}

# ---------- Selected work (home icons + works page) ----------
WORK = [
    dict(id="blazecommerce", href="case-study-blazecommerce.html", title="From dark mode to a site that feels easy to talk to", label="BlazeCommerce",
         org="BlazeCommerce · Live 2026", kinds=["cro", "ux"], kind="Creative & CRO · UI/UX", proof="Live redesign",
         line="An agency website goes from dark and technical to light and friendly. Early numbers from Google included, with what they don't prove.",
         img="Images/card-blazecommerce.jpg", icon="assets/logos/blazecommerce.svg", cta="Read case study"),
    dict(id="bonza", href="case-study-bonza.html", title="How much should I feed my dog? Answered before checkout", label="Bonza",
         org="Bonza · Live", kinds=["cro", "ux"], kind="Creative & CRO · UI/UX", proof="Live meal plan",
         line="Five short steps lead to a daily portion, a cost per day and a delivery timed to the bag. Plus the AI check-ins I designed as the next step.",
         img="Images/card-bonza.jpg", icon="assets/logos/bonza.svg", cta="Read case study"),
    dict(id="notes", href="case-study-notes-payslip.html", title="Doctors can't read their payslip", label="NOTES ERP",
         org="NOTES Healthcare ERP · Web app + mobile · 2022–24", kinds=["ux"], kind="UI/UX",
         line="How doctors read, trace and dispute their pay, redesigned from summary to patient-level detail. With the mobile screens and the design system behind them.",
         img="Images/card-doctor-finance.jpg", icon="assets/logos/notes.svg", proof="Healthcare product", cta="Read case study"),
    dict(id="catalog-heist", href="case-study-catalog-heist.html", title="The Catalog Heist", label="Alternate Worlds",
         org="Alternate Worlds · 2026", kinds=["cro", "ux"], kind="Creative & CRO · UI/UX",
         line="Category, sub-category and results collapsed into one page. Launch metrics pending.",
         img="Images/Alternate worlds Hero.gif", icon="assets/logos/alternate-worlds.webp", proof="500,000+ products", cta="Read case study"),
    dict(id="qa", href="case-study-qa-automation.html", title="I build designs. I make sure they work.", label="QA automation",
         org="UI/UX + AI + QA automation", kinds=["ux"], kind="UI/UX",
         line="413 automated tests covering 200+ pages, run with a single API call.",
         img="Images/card-qa-automation.jpg", icon="assets/logos/qa.svg", proof="200+ pages checked", cta="Read case study"),
    dict(id="dscommerce", href="case-study-dscommerce.html", title="29+ landing pages for shoppers who check the details first", label="DSCommerce",
         org="DSCommerce · DACH market · 2025–26", kinds=["cro"], kind="Creative & CRO",
         line="Growth landing pages for European e-commerce brands. Clarity heatmaps and session recordings showed where buyers hesitated; A/B tests decided what stayed.",
         stats="29+ landing pages · 3 countries · 1 modular system", img="Images/card-dscommerce.jpg", icon="assets/logos/dscommerce.svg",
         proof="29+ landing pages", cta="Read case study"),
    dict(id="film", href="works.html#film", title="The buy button has to earn the click", label="Aura film",
         org="Aura · 2026", kinds=["cro"], kind="Creative & CRO",
         line="A 43-second case study film about the Aura store's buy button and the trust signals around it.",
         img="Images/aura-film-poster.jpg", icon="assets/logos/aura.svg", proof="43-second film", cta="Watch the film", video="videos/aura-film-720.mp4"),
]

EXPLORATIONS = [
    ("Alternate Worlds", "Search rebuild", "catalog-heist"), ("Bonza", "Meal plan", "bonza"),
    ("Notes ERP", "Doctor finance", "doctor-finance"), ("QA automation", "Ghost Inspector + Claude", "qa-automation"),
    ("Alternate Worlds", "Category pages", "catalog-full"), ("Feel1 Tallow", "Landing page", "feel1-tallow"),
    ("Design system", "Multi-brand", "design-system"), ("Byron Bay Candles", "Mobile checkout", "checkout"),
    ("Social proof", "Product page", "social-proof"), ("Notes ERP", "Patient list", "patient-list"),
    ("Zapatos", "Shoe store", "zapatos"), ("UX audit", "Hampers store", "hampers-audit"),
    ("Travel", "Website", "travel"), ("UX audit", "Jewelry store", "jewelry-audit"),
    ("Healthcare ERP", "Landing page", "healthcare-saas"), ("The Holy Art", "Website", "holy-art"),
    ("SaaS", "Dashboard", "saas-dashboard"), ("Fashion", "Sign-up form", "fashion-signup"),
    ("BlazeCommerce", "Website redesign", "blaze"), ("Education", "Website", "education"),
]

IMPACT = [("4×", "as many searches on Google's first page in six weeks (69 to 281), alongside new pages and SEO work", "BlazeCommerce website"),
          ("29+", "localized landing pages for Germany, Austria and Switzerland", "DSCommerce"),
          ("19+", "e-commerce sites across Shopify, WooCommerce, WordPress and Framer", "BlazeCommerce"),
          ("413", "automated tests that check my designs still work, across 200+ pages", "QA automation")]

APPROACH = [("Research", "Customer reviews, interviews, analytics, heatmaps and session recordings in Microsoft Clarity and Google Analytics, to find where people hesitate."),
            ("Angle", "Turn that friction into a message: the promise, the proof, and the objection the page has to answer."),
            ("Design", "Landing pages, product pages, quizzes, checkouts and product UI, built from reusable components."),
            ("Test", "A/B test what matters, read the numbers, keep the winner and feed the learning into the next brief."),
            ("Ship & QA", "Developer handoff, Design QA and automated visual tests, so the winning version keeps working.")]

SERVICES = [("Creative strategy & CRO", "The angle and the page that sell",
             ["Customer and review research", "Messaging angles and page structure", "Landing pages and product pages",
              "Quiz funnels, checkouts and purchase flows", "A/B testing and CRO audits", "Heatmaps and session analysis"], "cro"),
            ("UI/UX & product design", "The product people can actually use",
             ["UX research, interviews and usability tests", "Information architecture, search and navigation", "Complex multi-role workflows",
              "Design systems in Figma (Variables, Auto Layout)", "UX for AI features", "Developer handoff and Design QA"], "ux")]

TOOLS = ["Figma", "Framer", "Shopify", "WooCommerce", "Microsoft Clarity", "Google Analytics", "Claude & Claude Code", "Cursor", "Ghost Inspector"]

EXPERIENCE = [("2024 – Now", "BlazeCommerce", "Product Designer (E-commerce)", "19+ e-commerce sites across Shopify, WooCommerce, WordPress and Framer. Plus a redesign of the agency's own website."),
              ("2025 – 2026", "DSCommerce", "Product Designer (Growth & Commerce)", "29+ landing pages for the DACH market, alongside BlazeCommerce in separate working hours. Built on one modular, trust-first page system."),
              ("2022 – 2024", "NOTES Healthcare ERP", "Senior Product Designer", "Full product designer for hospitals and clinics, from the design system to product launch and QA."),
              ("2022", "Kampus Indonesia", "UX Designer", "Responsive learning experiences for an online education platform, shaped by usability tests and interviews."),
              ("2021", "Diceritain", "Lead UX Designer", "A mental-health peer-support app: its first design system, plus research that supported 27,000+ session hours.")]

TESTIMONIALS = [
    ("Nathan", "Client · Squadron Nostalgia", "avatar-nathan.jpg", "Vita’s designs are really intuitive, and she always responds fast. Every question got a quick, thoughtful answer, and working with her was a genuinely nice experience."),
    ("Glendon", "Client · Bonza", "avatar-glendon.jpg", "Vita was responsive the whole way through. Our discussions were really good: she listened, asked the right questions and worked through ideas with us. And her designs are incredibly detailed."),
    ("Campbell", "BlazeCommerce", "avatar-campbell.jpg", "Vita brings new, fresh ideas to the table, and she responds fast. You get creative thinking and quick turnaround at the same time."),
    ("Marsha Camelia", "Senior Product Designer · Vita’s manager", "avatar-marsha.jpg", "Vita possesses a remarkable superpower in conducting UX Design audits, showcasing her extensive knowledge of user experience principles. Her keen eye for detail and unwavering commitment to excellence make her a standout UX Designer who consistently delivers outstanding results."),
    ("Falah Hikamudin Arby", "Mobile & Front-End Developer", "avatar-falah.jpg", "Her designs were not only easily comprehensible but also seamlessly implementable by the development team. Additionally, she meticulously provided instructions for each component she designed, thereby enhancing the overall clarity of the workflow for the development team."),
    ("Benedicta L.", "Business Analyst · NOTES", "avatar-benedicta.jpg", "Our collaboration on multiple user stories for NOTES project, a healthcare management information system, has been incredible… She has a keen eye for design elements and user experience nuances that elevate our project to the next level."),
    ("Gandhi Putra", "UI/UX Designer", "avatar-gandhi.jpg", "With her creative approach and attention to detail, Vita consistently delivers high-quality work that exceeds expectations. She is also a great collaborator, always open to feedback and eager to iterate until the best solution is achieved."),
]

GREETINGS = ["welcome!", "hi, I'm Vita", "drag the icons around", "hover a project to peek", "I find the angle that sells", "then I design the page"]

NAV = [("index.html", "Home"), ("about.html", "About"), ("works.html", "Works"), ("writing.html", "Writing"), ("contact.html", "Contact")]

ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M3.3 14c-.4 0-.7-.1-.9-.4A1.3 1.3 0 0 1 2 12.7V3.3c0-.4.1-.7.4-.9.2-.3.5-.4.9-.4H8v1.3H3.3v9.4h9.4V8H14v4.7c0 .4-.1.7-.4.9-.2.3-.5.4-.9.4H3.3Zm3.2-3.5-1-1 6.2-6.2H9.3V2H14v4.7h-1.3V4.3l-6.2 6.2Z"/></svg>'
NEXT = '<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M2 7.25h9.6L7.4 3.06 8.46 2 14.46 8l-6 6-1.06-1.06 4.2-4.19H2v-1.5Z"/></svg>'


def ver(f):
    return hashlib.md5((ROOT / f).read_bytes()).hexdigest()[:8]


# ---------- link rewriting for pages taken from the original site ----------
PAGE_MAP = {"/": "index.html", "/#top": "index.html", "/#work": "works.html", "/#sequence": "works.html#explorations",
            "/#film": "works.html#film", "/#impact": "about.html#numbers", "/#approach": "about.html#approach",
            "/#experience": "about.html#experience", "/#testimonials": "about.html#kind-words", "/#writing-home": "writing.html",
            "/#contact": "contact.html", "/writing": "writing.html", "/resume": "resume.html"}


def fix_links(t):
    def sub(m):
        attr, url = m.group(1), m.group(2)
        if url in PAGE_MAP:
            return f'{attr}="{PAGE_MAP[url]}"'
        mm = re.fullmatch(r"/([a-z0-9-]+)(#[\w-]+)?", url)
        if mm and (SRC / f"{mm.group(1)}.html").exists():
            return f'{attr}="{mm.group(1)}.html{mm.group(2) or ""}"'
        if url.startswith("/") and not url.startswith("//"):
            return f'{attr}="{url[1:]}"'
        return m.group(0)
    return re.sub(r'\b(href|src)="([^"]*)"', sub, t)


def extract_main(name):
    t = (name if isinstance(name, pathlib.Path) else SRC / name).read_text()
    title = html.unescape(re.search(r"<title>(.*?)</title>", t, re.S).group(1).strip())
    desc = re.search(r'name="description" content="([^"]*)"', t)
    og = re.search(r'property="og:image" content="([^"]*)"', t)
    main = re.search(r"<main[^>]*>([\s\S]*?)</main>", t).group(1)
    return title, html.unescape(desc.group(1)) if desc else "", og.group(1) if og else "", fix_links(main)


# ---------- shell ----------
def clean_url(path):
    stem = path.removesuffix(".html")
    return SITE["url"] + "/" + ("" if stem == "index" else stem)


def structured_data(path, title, desc, og):
    """What search engines read: who Vita is, and what kind of page this is."""
    u, home = clean_url(path), SITE["url"] + "/"
    person = {"@type": "Person", "@id": home + "#person", "name": SITE["name"], "jobTitle": "Creative Strategist & UI/UX Designer", "url": home,
              "image": home + "Images/og-home.jpg", "email": "mailto:" + SITE["email"], "sameAs": [SITE["linkedin"]],
              "worksFor": {"@type": "Organization", "name": "BlazeCommerce", "url": "https://blazecommerce.io/"},
              "knowsAbout": ["UI/UX design", "Product design", "E-commerce UX", "Landing page design", "Design systems", "UX research", "Healthcare ERP", "UX for AI", "WooCommerce", "Shopify", "Figma"]}
    site = {"@type": "WebSite", "@id": home + "#website", "url": home, "name": SITE["name"], "inLanguage": "en", "publisher": {"@id": home + "#person"}}
    base = {"@id": u + "#page", "url": u, "name": title, "description": desc, "inLanguage": "en", "isPartOf": {"@id": home + "#website"}}
    name = title.split(" | ")[0]
    if path.startswith("article-"):
        src = (SRC / path).read_text()
        pub = re.search(r'"datePublished": "([^"]+)"', src)
        node = base | {"@type": "BlogPosting", "headline": name, "image": og, "mainEntityOfPage": u, "author": {"@id": home + "#person"}}
        if pub:
            node["datePublished"] = pub.group(1)
    elif path.startswith("case-study-"):
        node = base | {"@type": "CreativeWork", "headline": name, "image": og, "genre": "UX case study", "author": {"@id": home + "#person"}}
    elif path in ("index.html", "about.html", "resume.html"):
        node = base | {"@type": "ProfilePage", "mainEntity": {"@id": home + "#person"}}
    else:
        node = base | {"@type": "ContactPage" if path == "contact.html" else "CollectionPage"}
    graph = [site, person, node]
    if path.startswith(("article-", "case-study-")):
        parent = ("Writing", "writing") if path.startswith("article-") else ("Works", "works")
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": home},
            {"@type": "ListItem", "position": 2, "name": parent[0], "item": home + parent[1]},
            {"@type": "ListItem", "position": 3, "name": name, "item": u}]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")


def head(title, desc, og="", extra_css=False, path="index.html"):
    og = og or f"{SITE['url']}/Images/og-home.jpg"
    css2 = f'\n<link rel="stylesheet" href="css/content.css?v={ver("css/content.css")}">' if extra_css else ""
    if path == "404.html":
        seo = '<meta name="robots" content="noindex">'
    else:
        kind = "article" if path.startswith("article-") else "website"
        seo = (f'<link rel="canonical" href="{clean_url(path)}">\n<meta property="og:url" content="{clean_url(path)}">\n<meta property="og:type" content="{kind}">\n'
               f'<meta property="og:site_name" content="{SITE["name"]}">\n<meta name="robots" content="index, follow, max-image-preview:large">\n'
               f'<script type="application/ld+json">{structured_data(path, title, desc, og)}</script>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{e(og)}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{seo}
<meta name="theme-color" content="#e9eef7">
<link rel="icon" type="image/png" href="assets/brand/favicon.png">
<link rel="apple-touch-icon" href="assets/brand/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,400;0,500;0,600;1,400&amp;display=swap">
<link rel="stylesheet" href="css/style.css?v={ver('css/style.css')}">{css2}
</head>
<body>
<div class="card">
<canvas class="bg-fluid" aria-hidden="true"></canvas>
<canvas class="bg-pixels" aria-hidden="true"></canvas>
"""


def topbar(active):
    links = "".join(
        f'<a class="nav__item" href="{h}"{" aria-current=\"page\"" if n == active else ""}><small>{i}</small><span data-roll="{n}">{n}</span></a>'
        for i, (h, n) in enumerate(NAV, 1))
    return f"""<header class="topbar">
  <nav class="nav" aria-label="Main">
    <a class="nav__logo" href="index.html" aria-label="{e(SITE['name'])}, home"><img src="assets/brand/logo-head.webp" alt="" width="30" height="30"><span>vita<b>.</b></span></a>
    <button class="nav__burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav-items"><span></span><span></span></button>
    <div class="nav__items" id="nav-items">{links}</div>
  </nav>
  <div class="actions">
    <span class="pill pill--where">{e(SITE['where'])}</span>
    <span class="pill"><span class="dot" aria-hidden="true"></span>{e(SITE['status'])}</span>
    <a class="pill pill--dark" href="mailto:{SITE['email']}"><span data-roll="Contact me">Contact me</span>{ARROW}</a>
  </div>
</header>
"""


def footer():
    return f"""<footer class="footer">
  <p class="footer__copy">© {SITE['year']} {e(SITE['name'])}</p>
  <ul class="footer__links">
    <li><a href="{SITE['linkedin']}" target="_blank" rel="noopener">LinkedIn</a></li>
    <li><a href="mailto:{SITE['email']}">Email</a></li>
    <li><a href="resume.html">Resume</a></li>
    <li><a href="{SITE['resume_pdf']}" target="_blank" rel="noopener">PDF</a></li>
  </ul>
</footer>
</div>
</div>
<script>window.SITE_GREETINGS = {GREETINGS!r};</script>
<script src="js/main.js?v={ver('js/main.js')}" defer></script>
</body>
</html>
"""


def page(path, title, desc, active, body, home=False, og="", content=False):
    out = head(title, desc, og, content, path) + f'<div class="scroller{" home" if home else ""}">\n' + topbar(active) + body + footer()
    (ROOT / path).write_text(out)


# Avatar frames: drop PNG/JPG/WebP files named as in avatar-prompts.md into theme/avatar/.
# Gaze grid x0..x4 (viewer's left -> right) by y0..y2 (up, level, down), plus expressions.
AVATAR_NAMES = [f"x{c}y{r}" for r in range(3) for c in range(5)] + ["blink", "smile", "wink", "laugh", "surprised", "shush", "wave"]


def build_avatar_frames():
    out = ROOT / "assets/avatar"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    found = []
    for name in AVATAR_NAMES + ["base"]:
        src = next((THEME / "avatar" / f"{name}{ext}" for ext in (".png", ".webp", ".jpg", ".jpeg")
                    if (THEME / "avatar" / f"{name}{ext}").exists()), None)
        if not src:
            continue
        subprocess.run(["cwebp", "-quiet", "-q", "86", "-alpha_q", "100", "-resize", "640", "0", str(src), "-o", str(out / f"{name}.webp")], check=True)
        found.append(name)
    return found


AVATAR_FRAMES = []


def build_brand_icons():
    """Nav logo, favicon and home-screen icon, all cut from the front-facing avatar frame."""
    src = THEME / "avatar" / "x2y1.png"
    out = ROOT / "assets/brand"
    out.mkdir(parents=True, exist_ok=True)
    head = "crop=1104:1104:18:18"
    run = lambda vf, dst: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", vf, str(dst)], check=True)
    run(f"{head},scale=120:120:flags=lanczos", out / "logo-head.png")
    subprocess.run(["cwebp", "-quiet", "-q", "90", "-alpha_q", "100", str(out / "logo-head.png"), "-o", str(out / "logo-head.webp")], check=True)
    (out / "logo-head.png").unlink()
    run(f"{head},scale=64:64:flags=lanczos", out / "favicon.png")
    # home-screen icon needs a solid background
    run(f"{head},scale=150:150:flags=lanczos,pad=180:180:15:15:color=0xe9eef7", out / "apple-touch-icon.png")


def avatar(attrs=""):
    first = "x2y1" if "x2y1" in AVATAR_FRAMES else "base"
    frames = ",".join(AVATAR_FRAMES)
    return (f'<div class="avatar avatar--sprite"{attrs} data-frames="{frames}">'
            f'<div class="sprite__float"><div class="sprite__tilt">'
            f'<img class="sprite__img" src="assets/avatar/{first}.webp" alt="" draggable="false">'
            f'<span class="sprite__shine" aria-hidden="true"></span></div></div>'
            f'<span class="sprite__shadow" aria-hidden="true"></span></div>')



# ---------- assets ----------
def copy_assets():
    # Images/ and videos/ are kept in the site itself; they are only copied when the old site's folders are present
    if (SRC / "Images").is_dir():
        shutil.rmtree(ROOT / "Images", ignore_errors=True)
        shutil.copytree(SRC / "Images", ROOT / "Images", ignore=shutil.ignore_patterns(".*"))
    if (SRC / "videos/aura-film-720.mp4").exists():
        (ROOT / "videos").mkdir(exist_ok=True)
        shutil.copy2(SRC / "videos/aura-film-720.mp4", ROOT / "videos/aura-film-720.mp4")
    for f in ("Vita-Addelia-Resume.pdf", "robots.txt", "llms.txt", "vercel.json"):
        shutil.copy2(SRC / f, ROOT / f)
    (ROOT / "site.webmanifest").write_text((SRC / "site.webmanifest").read_text()
                                           .replace("#FBF7F2", "#E9EEF7").replace("#3B1E33", "#E9EEF7")
                                           .replace("/Images/favicon.png", "/assets/brand/favicon.png")
                                           .replace("/Images/apple-touch-icon.png", "/assets/brand/apple-touch-icon.png"))
    # content stylesheet = the original rules for case studies, articles and the resume + the new theme
    import sys; sys.path.insert(0, str(THEME))
    from scope_css import extract
    parts = [extract((SRC / f).read_text()) for f in ("style.css", "case-study.css")]
    (ROOT / "css/content.css").write_text("/* generated by build.py — edit theme/content-theme.css instead */\n"
                                          + "\n".join(parts) + "\n" + (THEME / "content-theme.css").read_text())


def make_icons():
    out = ROOT / "assets/icons"
    shutil.rmtree(ROOT / "assets", ignore_errors=True)
    shutil.copytree(THEME / "logos", ROOT / "assets/logos")
    out.mkdir(parents=True, exist_ok=True)
    out.mkdir(parents=True, exist_ok=True)
    for w in WORK:
        src = w["icon"]
        if src.startswith("crop:"):
            dst = out / f"{w['id']}.webp"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / src[5:]), "-vf",
                            "crop='min(iw,ih)':'min(iw,ih)',scale=256:256", "-frames:v", "1", str(out / f"{w['id']}.png")], check=True)
            subprocess.run(["cwebp", "-quiet", "-q", "85", str(out / f"{w['id']}.png"), "-o", str(dst)], check=True)
            (out / f"{w['id']}.png").unlink()
            w["icon_src"] = f"assets/icons/{w['id']}.webp"
        elif src.startswith("letters:"):
            _, txt, c1, c2 = src.split(":")
            (out / f"{w['id']}.svg").write_text(
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
                f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="64" height="64" fill="url(#g)"/>'
                f'<text x="32" y="40" text-anchor="middle" font-family="Inter Tight, Helvetica, Arial, sans-serif" font-size="22" font-weight="600" fill="#fff">{txt}</text></svg>')
            w["icon_src"] = f"assets/icons/{w['id']}.svg"
        else:
            w["icon_src"] = src


# ---------- pages ----------
def build():
    ROOT.mkdir(exist_ok=True)
    for old in ROOT.glob("*.html"):
        old.unlink()
    copy_assets()
    make_icons()
    AVATAR_FRAMES[:] = build_avatar_frames()
    build_brand_icons()
    n = SITE["name"]

    # Home
    files = "".join(f"""<a class="file is-hidden" href="{w['href']}" data-ql-img="{e(w['img'] or 'Images/og-home.jpg')}" data-ql-title="{e(w['label'])}" data-ql-kind="{e(w['kind'])}" data-ql-line="{e(w['title'])}"><span class="file__icon"><img src="{w['icon_src']}" width="64" height="64" alt="" draggable="false"></span><span class="file__label">{e(w['label'])}</span><span class="file__proof">{e(w['proof'])}</span><span class="sr-only"> — {e(w['title'])}</span></a>""" for w in WORK)
    page("index.html", "Vita Addelia | Creative Strategist & UI/UX Designer for DTC Brands",
         "Vita Addelia is a creative strategist and UI/UX designer for DTC brands: landing pages, live store redesigns and product UX for e-commerce and healthcare.",
         "Home", f"""<main>
<h1 class="sr-only">Vita Addelia, creative strategist and UI/UX designer for DTC brands</h1>
<div class="stage"><div class="stage__origin">
  <nav class="files" aria-label="Selected work">{files}</nav>
  <div class="hero">
    <div class="bubble-wrap" aria-live="polite"><p class="bubble"><span class="bubble__text">loading 0%</span></p><svg class="bubble-tail" viewBox="0 0 14 10" aria-hidden="true"><path fill="#fff" d="M0 0h14C9 2 6 5 3 10 3 6 2 3 0 0Z"/></svg></div>
    {avatar(' role="button" tabindex="0" aria-label="Say hi to Vita"')}
    <p class="hero__intro">Hi, I'm Vita, a creative strategist<br> &amp; UI/UX designer for DTC brands.</p>
  </div>
</div></div>
</main>
""", home=True)

    # About
    impact = "".join(f'<div class="stat reveal"><b>{a}</b><span>{e(b)}</span><small>{e(c)}</small></div>' for a, b, c in IMPACT)
    steps = "".join(f'<li><span class="num">0{i}</span><span class="step-t">{e(a)}</span><span class="step-d">{e(b)}</span></li>' for i, (a, b) in enumerate(APPROACH, 1))
    svc = "".join(f'<div class="svc reveal"><small>{e(a)}</small><h3>{e(b)}</h3><ul class="ticks">{"".join(f"<li>{e(x)}</li>" for x in items)}</ul><a class="link-arrow" href="works.html#{k}">See this work {NEXT}</a></div>' for a, b, items, k in SERVICES)
    chips = "".join(f'<span class="chip">{e(t)}</span>' for t in TOOLS)
    rows = "".join(f"<li><span>{e(when)}</span><span><b>{e(co)}</b><em>{e(role)}</em></span><span>{e(d)}</span></li>" for when, co, role, d in EXPERIENCE)
    quotes = "".join(f'<figure class="quote reveal"><blockquote>“{e(q)}”</blockquote><figcaption><img src="Images/{img}" alt="" width="40" height="40" loading="lazy"><span><b>{e(who)}</b><small>{e(role)}</small></span></figcaption></figure>' for who, role, img, q in TESTIMONIALS)
    page("about.html", f"About {n} | UI/UX & Product Designer", "About Vita Addelia: how she works, what she does, where she's worked and what people say about working with her.", "About", f"""<main class="page"><div class="wrap">
  <section class="about-hero">
    {avatar(' aria-hidden="true"')}
    <h1 class="lead words">I find the angle that sells, design the page that converts it, and build product UI people can actually use.</h1>
    <button class="pill pill--dark scroll-btn" type="button" data-scroll-to="#numbers"><span data-roll="Scroll">Scroll</span><svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M7.25 2v9.6L3.06 7.4 2 8.46l6 6 6-6-1.06-1.06-4.19 4.2V2h-1.5Z"/></svg></button>
  </section>
  <section class="split" id="numbers"><h2>Work in numbers</h2><div><p class="muted">What I can count, and where it comes from.</p><div class="stats stats--4">{impact}</div></div></section>
  <section class="split reveal" id="approach"><h2>How I work</h2><div><p class="muted">One loop from research to result. It's the same whether the job is a landing page that has to sell or a workflow that has to make sense.</p><ol class="steps">{steps}</ol></div></section>
  <section class="split" id="services"><h2>What I do</h2><div class="svc-grid">{svc}</div></section>
  <section class="split reveal"><h2>Tools I use daily</h2><div class="chips">{chips}</div></section>
  <section class="split reveal" id="experience"><h2>Where I've worked</h2><ul class="rows rows--exp">{rows}</ul></section>
  <section class="split" id="kind-words"><h2>Kind words<br><small class="muted">Recommended by 6 colleagues and 3 clients</small></h2><div><div class="quotes">{quotes}</div>
    <a class="link-arrow" href="{SITE['recommendations']}" target="_blank" rel="noopener">All recommendations on LinkedIn {NEXT}</a></div></section>
</div></main>
""")

    # Works
    def card(w, i):
        if w.get("video"):
            media = f'<div class="work__media work__media--video"><video src="{w["video"]}" poster="{e(w["img"])}" playsinline preload="none" loop></video><button class="play" type="button" aria-label="Play the film with sound"><svg viewBox="0 0 24 24"><path fill="currentColor" d="M8 5v14l11-7z"/></svg></button></div>'
        elif w["img"]:
            media = f'<div class="work__media"><img src="{e(w["img"])}" alt="{e(w["title"])}" loading="lazy"></div>'
        else:
            media = f'<div class="work__media work__media--text"><span>{e(w.get("stats", ""))}</span></div>'
        href = w.get("cta_href") or w["href"]
        tag = "div" if w.get("video") else "a"
        attrs = "" if w.get("video") else f' href="{href}"'
        cta = f'<a class="work__arrow" href="{href}" aria-label="{e(w["cta"])}">{NEXT}</a>' if w.get("video") else f'<span class="work__arrow">{NEXT}</span>'
        return f"""<{tag} class="work reveal" id="{w['id']}" data-kinds="{' '.join(w['kinds'])}"{attrs} style="transition-delay:{(i % 2) * 90}ms">
  {media}
  <div class="work__meta"><div><span class="work__kind">{e(w['org'])}</span><div class="work__title">{e(w['title'])}</div><div class="work__line">{e(w['line'])}</div></div>{cta}</div>
</{tag}>"""
    cards = "".join(card(w, i) for i, w in enumerate(WORK))
    gallery = "".join(f'<button class="shot reveal" type="button" data-full="Images/laptop-{f}.jpg"><img src="Images/laptop-{f}.jpg" alt="{e(a)}: {e(b)}" loading="lazy"><span><b>{e(a)}</b> {e(b)}</span></button>' for a, b, f in EXPLORATIONS)
    page("works.html", f"UI/UX & E-commerce Case Studies | {n}", "Selected work by Vita Addelia: creative strategy and CRO for DTC brands, and UI/UX for e-commerce, healthcare and AI products.", "Works", f"""<main class="page"><div class="wrap">
  <section class="intro-block"><h1 class="lead words">Two halves of one job: the angle and the page that sell, and the product UI people can actually use.</h1></section>
  <div class="filters" role="group" aria-label="Filter work">
    <button class="chip is-on" type="button" data-filter="all">All <small>{len(WORK)}</small></button>
    <button class="chip" type="button" data-filter="cro" id="cro">Creative strategy &amp; CRO <small>{sum("cro" in w["kinds"] for w in WORK)}</small></button>
    <button class="chip" type="button" data-filter="ux" id="ux">UI/UX &amp; product <small>{sum("ux" in w["kinds"] for w in WORK)}</small></button>
  </div>
  <div class="works-grid">{cards}</div>
  <section class="gallery-head" id="explorations"><p class="eyebrow">More explorations</p><h2 class="display-2">E-commerce stores, UX audits, dashboards and more.</h2></section>
  <div class="gallery">{gallery}</div>
</div></main>
<dialog class="lightbox" aria-label="Image preview"><img alt=""><button type="button" class="pill pill--dark" data-close>Close</button></dialog>
""")

    # Writing (cards parsed from the original writing page)
    wt = (SRC / "writing.html").read_text()
    arts = re.findall(r'<a[^>]*class="art-card[^"]*"[^>]*href="([^"]+)"[^>]*>([\s\S]*?)</a>|<a[^>]*href="([^"]+)"[^>]*class="art-card[^"]*"[^>]*>([\s\S]*?)</a>', wt)
    items = []
    for a1, b1, a2, b2 in arts:
        href, inner = (a1 or a2), (b1 or b2)
        img = re.search(r'src="([^"]+)"', inner)
        alt = re.search(r'alt="([^"]*)"', inner)
        tag = re.search(r'class="tag"[^>]*>([\s\S]*?)</span>', inner)
        h = re.search(r'class="art-h"[^>]*>([\s\S]*?)</span>', inner)
        p = re.search(r'class="art-p"[^>]*>([\s\S]*?)</span>', inner)
        txt = lambda m: re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""
        items.append(dict(href=fix_links(f'href="{href}"')[6:-1], img=fix_links(f'src="{img.group(1)}"')[5:-1] if img else "",
                          alt=html.unescape(alt.group(1)) if alt else "", tag=html.unescape(txt(tag)), h=html.unescape(txt(h)), p=html.unescape(txt(p))))
    acards = "".join(f"""<a class="work article reveal" href="{a['href']}" style="transition-delay:{(i % 2) * 90}ms">
  <div class="work__media"><img src="{e(a['img'])}" alt="{e(a['alt'])}" loading="lazy"></div>
  <div class="article__body"><span class="work__kind">{e(a['tag'])}</span><h2 class="work__title">{e(a['h'])}</h2><p class="work__line">{e(a['p'])}</p><span class="link-arrow">Read article {NEXT}</span></div>
</a>""" for i, a in enumerate(items))
    page("writing.html", f"Writing on UX & Product Design | {n}", "Notes on product design by Vita Addelia: visual hierarchy, research, accessibility, interaction design and process, with examples from real projects.", "Writing", og=f"{SITE['url']}/Images/og-writing.jpg", body=f"""<main class="page"><div class="wrap">
  <section class="intro-block"><h1 class="lead words">Notes on product design. What I have learned designing e-commerce and healthcare products, with examples from real projects.</h1></section>
  <div class="works-grid">{acards}</div>
</div></main>
""")

    # Contact
    cc = [("Email", SITE["email"], f"mailto:{SITE['email']}"), ("LinkedIn", "Let's connect", SITE["linkedin"]),
          ("Resume", "Read online", "resume.html"), ("Resume", "Download PDF", SITE["resume_pdf"])]
    grid = "".join(f'<a class="contact__card reveal" href="{h}"{" target=\"_blank\" rel=\"noopener\"" if h.startswith("http") or h.endswith(".pdf") else ""}><small>{a}</small><span>{b} {NEXT}</span></a>' for a, b, h in cc)
    page("contact.html", f"Contact {n} | Remote UI/UX Designer", "Contact Vita Addelia, a remote UI/UX and product designer for e-commerce, healthcare and AI products. Email, LinkedIn and resume.", "Contact", f"""<main class="page"><div class="wrap">
  <section class="contact">
    <p class="eyebrow">Say hello.</p>
    <h1 class="display">Need an angle that sells, a page that converts, or a product people can use?</h1>
    <div class="contact__mail"><a href="mailto:{SITE['email']}">{SITE['email']}</a>
      <button class="pill copy-btn" type="button" data-copy="{SITE['email']}"><span class="copy-label">Copy</span></button></div>
    <div class="contact__grid">{grid}</div>
  </section>
</div></main>
""")

    # Case studies, articles, resume: original content, new shell
    extra = sorted((THEME / "pages").glob("*.html"))  # pages written for this site (e.g. the DSCommerce case study)
    for f in sorted(SRC.glob("*.html")) + extra:
        if not (f.name.startswith(("case-study-", "article-")) or f.name == "resume.html"):
            continue
        title, desc, og, main = extract_main(f)
        if f.name == "case-study-qa-automation.html":  # QA now leads on to DSCommerce, which leads to Catalog Heist
            main = re.sub(r'(<h2 class="d2" id="next-title">)[^<]*(</h2>\s*<p>)[^<]*(</p>\s*<a class="rbtn light" href=")[^"]*',
                          r'\g<1>29+ landing pages for shoppers who check the details first\g<2>Localized, trust-first landing pages for DSCommerce.\g<3>case-study-dscommerce.html', main)
        active = "Writing" if f.name.startswith("article-") else ("About" if f.name == "resume.html" else "Works")
        page(f.name, title, desc, active, f'<main class="content" id="top">{main}</main>\n', og=og, content=True)

    # 404
    page("404.html", f"Not found | {n}", "This page doesn't exist.", "", f"""<main class="page"><div class="wrap"><section class="about-hero">
  {avatar(' aria-hidden="true"')}<h1 class="display">This page doesn't exist.</h1><p class="muted">It may have moved. Try the work instead.</p>
  <a class="pill pill--dark" href="/works.html"><span data-roll="See the work">See the work</span></a></section></div></main>
""")
    t = (ROOT / "404.html").read_text()
    for a in ('href="css/', 'href="Images/', 'src="Images/', 'src="js/', 'href="site.', 'href="index.html', 'href="about.html', 'href="works.html',
              'href="writing.html', 'href="contact.html', 'href="resume.html', 'href="Vita-', 'src="assets/'):
        q = a.split('"')[1]
        t = t.replace(a, a[:-len(q)] + "/" + q)
    (ROOT / "404.html").write_text(t)

    # sitemap
    pages = ["", "about", "works", "writing", "contact", "resume"] + sorted(
        p.stem for p in ROOT.glob("*.html") if p.stem.startswith(("case-study-", "article-")))
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "".join(f"  <url><loc>{SITE['url']}/{p}</loc><lastmod>{datetime.date.today()}</lastmod></url>\n" for p in pages) + "</urlset>\n")
    print("built", ROOT, "-", len(list(ROOT.glob("*.html"))), "pages")


if __name__ == "__main__":
    build()
