#!/usr/bin/env python3
"""Builds the area pages, guides, sitemap.xml, robots.txt, llms.txt and 404.html.

Run from anywhere:  python3 scripts/build.py
Content lives in content_areas.py and content_blog.py. The home page (index.html)
is hand-written and is not touched by this script.
"""
import datetime
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content_areas import AREAS, EXTRA  # noqa: E402
from content_blog import DISCLAIMER, POSTS  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://abro-estate.vercel.app"
PUBLISHED = "2026-11-30"
TODAY = "2026-12-01"  # date the content last changed; update when you edit content

PHONE_E164 = "+923411284088"
PHONE = "0341 1284088"
WA = "https://wa.me/923411284088"
FB = "https://www.facebook.com/share/1A3mduro5S/"
BIZ_ID = BASE + "/#business"

IMAGES = {  # name: (width, height, alt)
    "hero": (1600, 1067, "Modern home at dusk"),
    "about": (1000, 680, "Bright, modern living room interior"),
    "buying": (1000, 751, "House keys beside a model home"),
    "selling": (1000, 667, "Modern villa with a swimming pool"),
    "consultation": (1000, 582, "Modern buildings against a clear sky"),
}

AREA_BY_SLUG = {a["slug"]: a for a in AREAS}
POST_BY_SLUG = {p["slug"]: p for p in POSTS}

# Icon sprite is taken from the home page so the icons stay identical.
_home = (ROOT / "index.html").read_text(encoding="utf-8")
SPRITE = re.search(r'<svg class="sprite".*?</svg>', _home, re.S).group(0)


def esc(s):
    return html.escape(s, quote=True)


def ld(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def picture(name, cls="", lazy=True, sizes=None):
    w, h, alt = IMAGES[name]
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (f'<picture><source srcset="/images/{name}.webp" type="image/webp">'
            f'<img src="/images/{name}.jpg" alt="{esc(alt)}" width="{w}" height="{h}"{load}></picture>')


def breadcrumb_ld(trail):
    return {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": BASE + path}
            for i, (name, path) in enumerate(trail)
        ],
    }


def faq_ld(faqs):
    return {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs
        ],
    }


def business_ref(extra=None):
    data = {
        "@type": "RealEstateAgent", "@id": BIZ_ID, "name": "Abro Real Estate", "url": BASE + "/",
        "telephone": PHONE_E164, "image": BASE + "/images/hero.jpg",
        "address": {"@type": "PostalAddress", "addressLocality": "Naudero", "addressRegion": "Sindh", "addressCountry": "PK"},
    }
    if extra:
        data.update(extra)
    return data


def brand(title):
    """Append the brand only when the title stays short enough for search results."""
    full = title + " | Abro Real Estate"
    return full if len(full) <= 62 else title


def crumbs_html(trail):
    items = []
    for i, (name, path) in enumerate(trail):
        if i == len(trail) - 1:
            items.append(f'<li aria-current="page">{esc(name)}</li>')
        else:
            items.append(f'<li><a href="{path}">{esc(name)}</a></li>')
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + "".join(items) + "</ol></nav>"


def faq_html(faqs, heading="Frequently asked questions"):
    rows = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
    return f'<h2>{esc(heading)}</h2><div class="faq">{rows}</div>'


def page(*, path, title, desc, body, schemas, image="hero", og_type="website", current="", robots="index, follow, max-image-preview:large, max-snippet:-1"):
    url = BASE + path
    w, h, alt = IMAGES[image]
    nav = [("Home", "/", "home"), ("Areas", "/areas/", "areas"), ("Guides", "/blog/", "blog"), ("About", "/about/", "about"), ("Contact", "/contact/", "contact")]
    links = "".join(
        f'<a href="{href}"' + (' aria-current="page"' if key == current else "") + f">{label}</a>"
        for label, href, key in nav
    )
    area_links = "".join(f'<li><a href="/areas/{a["slug"]}/">{esc(a["name"])}</a></li>' for a in AREAS[:6])
    guide_links = "".join(f'<li><a href="/blog/{p["slug"]}/">{esc(p["tag"])}</a></li>' for p in POSTS[:6])
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Abro Real Estate">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#F7F5EF" id="themeColor">
<meta name="geo.region" content="PK-SD">
<meta name="geo.placename" content="Naudero">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Abro Real Estate">
<meta name="application-name" content="Abro Real Estate">
<meta name="apple-mobile-web-app-title" content="Abro Real Estate">
<meta property="og:locale" content="en_PK">
<meta property="og:image" content="{BASE}/images/{image}.jpg">
<meta property="og:image:width" content="{w}">
<meta property="og:image:height" content="{h}">
<meta property="og:image:alt" content="{esc(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}/images/{image}.jpg">
<link rel="icon" type="image/png" sizes="48x48" href="/images/favicon-48.png">
<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">
<script>try{{if(localStorage.getItem('abra-theme')==='dark')document.documentElement.setAttribute('data-theme','dark')}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
{chr(10).join(ld(s) for s in schemas)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{SPRITE}
<header class="header" id="header">
  <div class="wrap nav">
    <a href="/" class="brand" aria-label="Abro Real Estate — home">
      <span class="brand-mark" aria-hidden="true"><img src="/images/logo.png" alt="" width="40" height="40"></span>
      <span class="brand-name">Abro Real Estate<small>Naudero · Sindh</small></span>
    </a>
    <nav class="links" id="links" aria-label="Main">
      {links}
      <a class="btn btn-gold" href="tel:{PHONE_E164}"><svg aria-hidden="true"><use href="#i-phone"/></svg><span>Call Now</span></a>
    </nav>
    <div class="tools">
      <button class="theme-btn" id="themeBtn" type="button" aria-label="Switch to dark mode">
        <svg class="ic-moon" aria-hidden="true"><use href="#i-moon"/></svg>
        <svg class="ic-sun" aria-hidden="true"><use href="#i-sun"/></svg>
      </button>
      <button class="menu-btn" id="menuBtn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="links"><span></span></button>
    </div>
  </div>
</header>
<main id="main">
{body}
</main>
<section class="contact-band" aria-labelledby="ctaTitle">
  <div class="wrap">
    <h2 id="ctaTitle">Talk to Mukhtiar Ali about your property</h2>
    <p>Abro Real Estate has 15 years of experience with plots, houses, shops and agricultural land in Naudero, Larkana and Sukkur. Call or message directly for honest advice.</p>
    <div class="cta">
      <a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener"><svg aria-hidden="true"><use href="#i-wa"/></svg><span>WhatsApp</span></a>
      <a class="btn btn-gold" href="tel:{PHONE_E164}"><svg aria-hidden="true"><use href="#i-phone"/></svg><span>Call {PHONE}</span></a>
    </div>
    <address>Abro Real Estate, Naudero, Larkana District, Sindh, Pakistan</address>
  </div>
</section>
<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a href="/" class="brand"><span class="brand-mark" aria-hidden="true"><img src="/images/logo.png" alt="" width="40" height="40"></span><span class="brand-name">Abro Real Estate<small>Mukhtiar Ali</small></span></a>
        <p>Property buying, selling, renting and consultation in Naudero, Larkana and Sukkur — Sindh, Pakistan.</p>
      </div>
      <div><h4>Areas</h4><ul>{area_links}<li><a href="/areas/">All areas</a></li></ul></div>
      <div><h4>Guides</h4><ul>{guide_links}<li><a href="/blog/">All guides</a></li></ul></div>
      <div><h4>Get in touch</h4><ul>
        <li><a href="tel:{PHONE_E164}">{PHONE}</a></li>
        <li><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li>
        <li><a href="{FB}" target="_blank" rel="noopener">Facebook</a></li>
        <li><a href="/about/">About</a></li>
        <li><a href="/contact/">Contact</a></li>
      </ul></div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> Abro Real Estate · Mukhtiar Ali. All rights reserved.</span>
      <a href="/sitemap/">Sitemap</a>
      <a href="#main">Back to top ↑</a>
    </div>
  </div>
</footer>
<a class="fab" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg aria-hidden="true"><use href="#i-wa"/></svg></a>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def write(path, content):
    target = ROOT / path.lstrip("/")
    if path.endswith("/"):
        target = target / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def cta_buttons(text):
    msg = text.replace(" ", "%20").replace(",", "%2C")
    return (f'<div class="cta"><a class="btn btn-wa" href="{WA}?text={msg}" target="_blank" rel="noopener">'
            f'<svg aria-hidden="true"><use href="#i-wa"/></svg><span>WhatsApp</span></a>'
            f'<a class="btn btn-gold" href="tel:{PHONE_E164}"><svg aria-hidden="true"><use href="#i-phone"/></svg><span>Call {PHONE}</span></a></div>')


# ---------------------------------------------------------------- area pages
def build_area(a):
    path = f'/areas/{a["slug"]}/'
    trail = [("Home", "/"), ("Areas", "/areas/"), (a["name"], path)]
    facts = "".join(f"<li><small>{esc(k)}</small><b>{esc(v)}</b></li>" for k, v in a["facts"])
    about = "".join(f"<p>{esc(p)}</p>" for p in a["about"])
    types = "".join(f"<li><strong>{esc(t)}.</strong> {esc(d)}</li>" for t, d in a["types"])
    localities = "".join(f"<li>{esc(x)}</li>" for x in a["localities"])
    x = EXTRA[a["slug"]]
    tips = "".join(f"<li>{esc(t)}</li>" for t in x["tips"])
    nearby = "".join(
        f'<li><a href="/areas/{s}/">Property in {esc(AREA_BY_SLUG[s]["name"])}</a></li>' for s in a["nearby"]
    )
    # two guides per area, rotated so the pages do not all carry the same list
    i = AREAS.index(a)
    picks = [POSTS[i % len(POSTS)], POSTS[(i + 3) % len(POSTS)]]
    guides = "".join(f'<li><a href="/blog/{p["slug"]}/">{esc(p["title"])}</a></li>' for p in picks)
    q = (a["name"] + ", Sindh, Pakistan").replace(" ", "+").replace(",", "%2C")
    body = f"""
<section class="page-hero">
  <div class="wrap hero-grid">
    <div>
      {crumbs_html(trail)}
      <div class="eyebrow">{esc(a["tag"])} · Abro Real Estate</div>
      <h1>{esc(a["h1"])}</h1>
      <p class="sub">{esc(a["answer"])}</p>
      {cta_buttons("Assalam-o-Alaikum, I would like to ask about property in " + a["name"] + ".")}
    </div>
    <figure>{picture(a["image"], lazy=False)}</figure>
  </div>
</section>
<div class="section">
  <div class="narrow prose">
    <ul class="facts">{facts}</ul>
    <h2>About {esc(a["name"])}</h2>
    {about}
    <h2>Property we help with in {esc(a["name"])}</h2>
    <ul>{types}</ul>
    <h2>Localities and surroundings</h2>
    <ul>{localities}</ul>
    <h2>Getting to {esc(a["name"])}</h2>
    <p>{esc(x["getting"])}</p>
    <h2>Where property records for {esc(a["name"])} are kept</h2>
    <p>{esc(x["records"])}</p>
    <h2>What to check when buying in {esc(a["name"])}</h2>
    <ul>{tips}</ul>
    <p>Abro Real Estate is run by Mukhtiar Ali from Naudero. <a href="/about/">Read about him and how he works</a>, or call {PHONE}.</p>
    <div class="map"><iframe title="Map of {esc(a["name"])}, Sindh, Pakistan" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={q}&z=12&output=embed"></iframe></div>
    {faq_html(a["faqs"], "Questions about property in " + a["name"])}
    <h2>Nearby areas</h2>
    <ul class="chips">{nearby}<li><a href="/areas/">All areas we cover</a></li></ul>
    <h2>Helpful guides</h2>
    <ul>{guides}</ul>
  </div>
</div>
"""
    schemas = [
        {
            "@context": "https://schema.org", "@type": "WebPage", "@id": BASE + path, "url": BASE + path,
            "name": a["title"], "description": a["desc"], "inLanguage": "en",
            "isPartOf": {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Abro Real Estate"},
            "about": {"@type": "Place", "name": a["name"], "address": {"@type": "PostalAddress", "addressLocality": a["name"], "addressRegion": "Sindh", "addressCountry": "PK"}},
            "primaryImageOfPage": BASE + f'/images/{a["image"]}.jpg',
            "dateModified": TODAY,
        },
        {
            "@context": "https://schema.org", "@type": "Service",
            "name": f'Real estate services in {a["name"]}',
            "serviceType": "Property buying, selling, renting and consultation",
            "provider": business_ref(),
            "areaServed": {"@type": "Place", "name": a["name"] + ", Sindh, Pakistan"},
            "url": BASE + path,
        },
        breadcrumb_ld(trail),
        faq_ld(a["faqs"]),
    ]
    write(path, page(path=path, title=brand(a["title"]), desc=a["desc"], body=body,
                     schemas=schemas, image=a["image"], current="areas"))


def build_areas_index():
    path = "/areas/"
    trail = [("Home", "/"), ("Areas", path)]
    title = "Areas We Serve | Property in Naudero, Larkana, Sukkur & Nearby"
    desc = ("Abro Real Estate covers Naudero, Larkana, Sukkur and nearby towns including Ratodero, "
            "Garhi Khuda Bakhsh, Dokri, Bakrani, Qambar, Shahdadkot and Shikarpur.")
    tiles = "".join(
        f'<a class="tile" href="/areas/{a["slug"]}/">{picture(a["image"])}<div class="tile-body">'
        f'<small>{esc(a["tag"])}</small><h2>{esc(a["name"])}</h2><p>{esc(a["about"][0][:150].rsplit(" ", 1)[0])}…</p>'
        f'<span class="more">Property in {esc(a["name"])} →</span></div></a>'
        for a in AREAS
    )
    body = f"""
<section class="page-hero">
  <div class="wrap">
    {crumbs_html(trail)}
    <div class="eyebrow">Areas we serve</div>
    <h1>Property help across Naudero, Larkana, Sukkur and nearby towns</h1>
    <p class="sub">Abro Real Estate is based in Naudero, Larkana District. Our main service areas are Naudero, Larkana and Sukkur, and we also take enquiries from the towns around them. Choose an area to see what we help with there.</p>
  </div>
</section>
<div class="section"><div class="wrap"><div class="grid">{tiles}</div></div></div>
"""
    schemas = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "@id": BASE + path, "url": BASE + path,
         "name": title, "description": desc, "inLanguage": "en",
         "isPartOf": {"@type": "WebSite", "@id": BASE + "/#website"}},
        {"@context": "https://schema.org", "@type": "ItemList",
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": "Property in " + a["name"],
                              "url": BASE + f'/areas/{a["slug"]}/'} for i, a in enumerate(AREAS)]},
        breadcrumb_ld(trail),
    ]
    write(path, page(path=path, title=brand(title), desc=desc, body=body, schemas=schemas, current="areas"))


# --------------------------------------------------------------------- guides
def build_post(p):
    path = f'/blog/{p["slug"]}/'
    trail = [("Home", "/"), ("Guides", "/blog/"), (p["tag"], path)]
    related = "".join(
        f'<li><a href="/blog/{s}/">{esc(POST_BY_SLUG[s]["title"])}</a></li>' for s in p["related"]
    )
    body = f"""
<article>
<header class="page-hero">
  <div class="narrow">
    {crumbs_html(trail)}
    <div class="eyebrow">{esc(p["tag"])}</div>
    <h1>{esc(p["h1"])}</h1>
    <p class="meta-line">By Abro Real Estate, Naudero · Updated <time datetime="{TODAY}">{datetime.date.fromisoformat(TODAY).strftime("%-d %B %Y")}</time></p>
  </div>
</header>
<div class="section">
  <div class="narrow prose">
    <div class="answer"><p>{p["answer"]}</p></div>
    {p["body"]}
    {faq_html(p["faqs"])}
    <aside class="answer" style="margin-top:40px"><p><strong>Who wrote this.</strong> This guide is published by Abro Real Estate, a property agency in Naudero, Larkana District, run by Mukhtiar Ali, who has worked in the local property market for 15 years. <a href="/about/">About us</a> · <a href="/contact/">Contact</a></p></aside>
    <h2>Related guides</h2>
    <ul>{related}</ul>
    <p class="note">{esc(DISCLAIMER)}</p>
  </div>
</div>
</article>
"""
    org = {"@type": "Organization", "@id": BIZ_ID, "name": "Abro Real Estate", "url": BASE + "/"}
    schemas = [
        {
            "@context": "https://schema.org", "@type": "BlogPosting", "@id": BASE + path + "#article",
            "mainEntityOfPage": BASE + path, "headline": p["title"], "description": p["desc"],
            "image": BASE + f'/images/{p["image"]}.jpg', "inLanguage": "en",
            "datePublished": PUBLISHED, "dateModified": TODAY,
            "author": org, "publisher": org, "articleSection": p["tag"],
        },
        breadcrumb_ld(trail),
        faq_ld(p["faqs"]),
    ]
    write(path, page(path=path, title=brand(p["title"]), desc=p["desc"], body=body,
                     schemas=schemas, image=p["image"], og_type="article", current="blog"))


def build_blog_index():
    path = "/blog/"
    trail = [("Home", "/"), ("Guides", path)]
    title = "Property Guides for Sindh | Land Units, Records, Buying & Selling"
    desc = ("Plain-language property guides from Abro Real Estate: marla to square feet, Sindh land records, "
            "verifying property, sale deeds, rent agreements and buying land in Larkana District.")
    tiles = "".join(
        f'<a class="tile" href="/blog/{p["slug"]}/">{picture(p["image"])}<div class="tile-body">'
        f'<small>{esc(p["tag"])}</small><h2>{esc(p["title"])}</h2><p>{esc(p["desc"])}</p>'
        f'<span class="more">Read the guide →</span></div></a>'
        for p in POSTS
    )
    body = f"""
<section class="page-hero">
  <div class="wrap">
    {crumbs_html(trail)}
    <div class="eyebrow">Guides</div>
    <h1>Property guides for buyers, sellers and landlords in Sindh</h1>
    <p class="sub">Clear answers to the questions people ask us most in Naudero, Larkana and Sukkur: how land is measured, how to check a land record, how to verify a property and how a transfer works.</p>
  </div>
</section>
<div class="section"><div class="wrap"><div class="grid">{tiles}</div></div></div>
"""
    schemas = [
        {"@context": "https://schema.org", "@type": "Blog", "@id": BASE + path, "url": BASE + path,
         "name": "Abro Real Estate property guides", "description": desc, "inLanguage": "en",
         "publisher": {"@type": "Organization", "@id": BIZ_ID, "name": "Abro Real Estate"},
         "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": BASE + f'/blog/{p["slug"]}/'} for p in POSTS]},
        breadcrumb_ld(trail),
    ]
    write(path, page(path=path, title=brand(title), desc=desc, body=body, schemas=schemas, current="blog"))


def build_about():
    path = "/about/"
    trail = [("Home", "/"), ("About", path)]
    title = "About Mukhtiar Ali and Abro Real Estate, Naudero"
    desc = "Who is behind Abro Real Estate: Mukhtiar Ali, a real estate agent in Naudero, Sindh with 15 years of experience in plots, houses, shops and agricultural land."
    body = f"""
<section class="page-hero">
  <div class="wrap hero-grid">
    <div>
      {crumbs_html(trail)}
      <div class="eyebrow">About us</div>
      <h1>Mukhtiar Ali and Abro Real Estate</h1>
      <p class="sub">Abro Real Estate is a property agency in Naudero, Larkana District, Sindh. It is owned and run by Mukhtiar Ali, who has worked as a real estate agent in the local market for 15 years.</p>
      {cta_buttons("Assalam-o-Alaikum Mukhtiar Ali, I would like to ask about a property.")}
    </div>
    <figure>{picture("about", lazy=False)}</figure>
  </div>
</section>
<div class="section"><div class="narrow prose">
  <ul class="facts">
    <li><small>Experience</small><b>15 years</b></li>
    <li><small>Plots sold</small><b>178</b></li>
    <li><small>Houses rented</small><b>89</b></li>
    <li><small>Shops sold</small><b>56</b></li>
    <li><small>Land sales</small><b>90</b></li>
  </ul>
  <h2>Who you deal with</h2>
  <p>When you call Abro Real Estate you speak to Mukhtiar Ali himself. There is no call centre and no junior staff passing messages. He meets clients, shows the property, goes through the papers and stays with the deal until it is finished.</p>
  <p>He works in English, Urdu and Sindhi, and most of his clients come through people he has already helped.</p>
  <h2>What we do</h2>
  <ul>
    <li><strong>Buying.</strong> Finding a plot, house, shop or piece of agricultural land that fits your purpose and budget.</li>
    <li><strong>Selling.</strong> Advising on price, presenting the property and bringing genuine buyers.</li>
    <li><strong>Renting.</strong> Matching landlords and tenants for houses and shops, with a written agreement.</li>
    <li><strong>Consultation.</strong> Straight advice on value, options and timing before you commit to anything.</li>
  </ul>
  <h2 id="process">How we work</h2>
  <ol>
    <li><strong>Listen first.</strong> You explain what you need, your budget and your timing.</li>
    <li><strong>Show real options.</strong> We shortlist property that actually fits and visit it with you.</li>
    <li><strong>Check the papers.</strong> We go through the ownership documents and the land record with you before any payment.</li>
    <li><strong>Agree a fair price.</strong> We negotiate openly between buyer and seller.</li>
    <li><strong>Finish the job.</strong> We stay with you until the sale deed is registered or the rent agreement is signed.</li>
  </ol>
  <h2>Our principles</h2>
  <ul>
    <li><strong>Honest advice.</strong> Clear, direct guidance and no pressure. If a property is not right for you, we say so.</li>
    <li><strong>Local knowledge.</strong> Fifteen years in one market means knowing the streets, the dehs and the people.</li>
    <li><strong>Personal service.</strong> You deal with the owner at every step.</li>
  </ul>
  <h2>Where we work</h2>
  <p>Our office is in <a href="/areas/naudero/">Naudero</a>, and our main service areas are Naudero, <a href="/areas/larkana/">Larkana</a> and <a href="/areas/sukkur/">Sukkur</a>. We also take enquiries from nearby towns. See <a href="/areas/">all the areas we cover</a>.</p>
  <h2>About this website</h2>
  <p>The <a href="/blog/">guides</a> on this site are written to answer the questions clients ask us most often. They are general information, not legal advice. If you spot something that needs correcting, please <a href="/contact/">tell us</a>.</p>
</div></div>
"""
    schemas = [
        {"@context": "https://schema.org", "@type": "AboutPage", "@id": BASE + path, "url": BASE + path, "name": title,
         "description": desc, "isPartOf": {"@type": "WebSite", "@id": BASE + "/#website"},
         "mainEntity": {"@type": "Person", "@id": BASE + "/#mukhtiar-ali", "name": "Mukhtiar Ali", "jobTitle": "Real Estate Agent",
                        "telephone": PHONE_E164, "worksFor": business_ref(),
                        "knowsLanguage": ["English", "Urdu", "Sindhi"]}},
        breadcrumb_ld(trail),
    ]
    write(path, page(path=path, title=title, desc=desc, body=body, schemas=schemas, image="about", current="about"))


def build_contact():
    path = "/contact/"
    trail = [("Home", "/"), ("Contact", path)]
    title = "Contact Abro Real Estate, Naudero | Call or WhatsApp"
    desc = f"Contact Mukhtiar Ali at Abro Real Estate in Naudero, Sindh. Call or WhatsApp {PHONE} about buying, selling or renting property in Naudero, Larkana and Sukkur."
    faqs = [
        ("What is the phone number of Abro Real Estate?", f"Call or WhatsApp {PHONE} (international format {PHONE_E164})."),
        ("Where is Abro Real Estate located?", "In Naudero, Ratodero Taluka, Larkana District, Sindh, Pakistan."),
        ("Which languages can I use?", "English, Urdu and Sindhi."),
        ("What should I send when I first get in touch?", "Tell us whether you want to buy, sell or rent, the area, the type of property and your budget. For a sale, photographs and the size of the property help."),
    ]
    body = f"""
<section class="page-hero">
  <div class="narrow">
    {crumbs_html(trail)}
    <div class="eyebrow">Contact</div>
    <h1>Contact Abro Real Estate</h1>
    <p class="sub">Call or message Mukhtiar Ali directly. WhatsApp is usually the quickest way to reach him.</p>
    {cta_buttons("Assalam-o-Alaikum Mukhtiar Ali, I would like to ask about a property.")}
  </div>
</section>
<div class="section"><div class="narrow prose">
  <ul class="facts">
    <li><small>Phone and WhatsApp</small><b><a href="tel:{PHONE_E164}">{PHONE}</a></b></li>
    <li><small>Office</small><b>Naudero, Sindh</b></li>
    <li><small>Contact person</small><b>Mukhtiar Ali</b></li>
    <li><small>Languages</small><b>English, Urdu, Sindhi</b></li>
  </ul>
  <h2>Ways to reach us</h2>
  <ul>
    <li><strong>WhatsApp:</strong> <a href="{WA}" target="_blank" rel="noopener">{PHONE}</a></li>
    <li><strong>Phone:</strong> <a href="tel:{PHONE_E164}">{PHONE}</a></li>
    <li><strong>Facebook:</strong> <a href="{FB}" target="_blank" rel="noopener">Abro Real Estate page</a></li>
    <li><strong>In person:</strong> Naudero, Ratodero Taluka, Larkana District, Sindh, Pakistan. Please call first to arrange a time.</li>
  </ul>
  <h2>What to tell us</h2>
  <ul>
    <li>Whether you want to buy, sell, rent or just get advice.</li>
    <li>The area you are interested in.</li>
    <li>The type of property: plot, house, shop or agricultural land.</li>
    <li>Your budget, or the price you have in mind.</li>
  </ul>
  <div class="map"><iframe title="Map of Naudero, Sindh, Pakistan" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Naudero%2C+Sindh%2C+Pakistan&z=13&output=embed"></iframe></div>
  {faq_html(faqs, "Contact questions")}
</div></div>
"""
    schemas = [
        {"@context": "https://schema.org", "@type": "ContactPage", "@id": BASE + path, "url": BASE + path, "name": title,
         "description": desc, "isPartOf": {"@type": "WebSite", "@id": BASE + "/#website"}, "mainEntity": business_ref()},
        breadcrumb_ld(trail), faq_ld(faqs),
    ]
    write(path, page(path=path, title=title, desc=desc, body=body, schemas=schemas, current="contact"))


# ---------------------------------------------------------------- site files
def build_404():
    body = """
<section class="page-hero">
  <div class="narrow">
    <div class="eyebrow">Page not found</div>
    <h1>We could not find that page</h1>
    <p class="sub">The page may have moved. Try the home page, the areas we serve or our property guides.</p>
    <div class="cta"><a class="btn btn-gold" href="/">Home</a><a class="btn btn-gold" href="/areas/">Areas</a><a class="btn btn-gold" href="/blog/">Guides</a></div>
  </div>
</section>
"""
    out = page(path="/404.html", title="Page not found | Abro Real Estate", desc="This page could not be found.",
               body=body, schemas=[], robots="noindex, follow")
    out = re.sub(r'<link rel="canonical"[^>]*>\n', "", out)
    write("/404.html", out)


SITEMAP_XSL = """<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:s="http://www.sitemaps.org/schemas/sitemap/0.9">
<xsl:output method="html" encoding="UTF-8" indent="yes"/>
<xsl:template match="/">
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Sitemap | Abro Real Estate</title>
<style>
body{margin:0;padding:32px 20px;background:#F7F5EF;color:#30332F;font:16px/1.6 Inter,system-ui,sans-serif}
main{max-width:900px;margin:0 auto}h1{font:500 30px Georgia,serif;color:#244A3A;margin:0 0 6px}
p{color:#666B62;margin:0 0 22px}table{width:100%;border-collapse:collapse;background:#fff;border:1px solid rgba(36,74,58,.16);border-radius:14px;overflow:hidden}
th,td{text-align:left;padding:12px 16px;border-bottom:1px solid rgba(48,51,47,.1);font-size:15px}
th{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#666B62;background:rgba(36,74,58,.06)}
a{color:#244A3A}td:last-child{white-space:nowrap;color:#666B62}
</style></head><body><main>
<h1>Abro Real Estate sitemap</h1>
<xsl:choose>
<xsl:when test="s:sitemapindex">
<p>This index lists <xsl:value-of select="count(s:sitemapindex/s:sitemap)"/> sitemaps, one per section of the site.</p>
<table><tr><th>Sitemap</th><th>Last modified</th></tr>
<xsl:for-each select="s:sitemapindex/s:sitemap"><tr><td><a href="{s:loc}"><xsl:value-of select="s:loc"/></a></td><td><xsl:value-of select="s:lastmod"/></td></tr></xsl:for-each>
</table></xsl:when>
<xsl:otherwise>
<p>This sitemap lists <xsl:value-of select="count(s:urlset/s:url)"/> pages. <a href="/sitemap.xml">Back to the sitemap index</a></p>
<table><tr><th>Page</th><th>Last modified</th></tr>
<xsl:for-each select="s:urlset/s:url"><tr><td><a href="{s:loc}"><xsl:value-of select="s:loc"/></a></td><td><xsl:value-of select="s:lastmod"/></td></tr></xsl:for-each>
</table></xsl:otherwise>
</xsl:choose>
</main></body></html>
</xsl:template>
</xsl:stylesheet>
"""

XML_HEAD = '<?xml version="1.0" encoding="UTF-8"?>\n<?xml-stylesheet type="text/xsl" href="/sitemap.xsl"?>\n'


def sitemap_groups():
    """Sitemap sections: (file name, label, [(path, title)])."""
    return [
        ("sitemap-pages.xml", "Main pages", [
            ("/", "Home"), ("/about/", "About Abro Real Estate"), ("/contact/", "Contact"), ("/areas/", "Areas we serve"), ("/blog/", "Property guides")]),
        ("sitemap-locations.xml", "Locations", [(f'/areas/{a["slug"]}/', "Property in " + a["name"]) for a in AREAS]),
        ("sitemap-blogs.xml", "Blogs and guides", [(f'/blog/{p["slug"]}/', p["title"]) for p in POSTS]),
    ]


def build_sitemap():
    """sitemap.xml is an index of one sitemap per section. sitemap.txt lists every URL."""
    groups = sitemap_groups()
    for name, _label, items in groups:
        rows = "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u, _t in items)
        write("/" + name, XML_HEAD + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + "</urlset>\n")
    rows = "".join(f"<sitemap><loc>{BASE}/{name}</loc><lastmod>{TODAY}</lastmod></sitemap>\n" for name, _l, _i in groups)
    write("/sitemap.xml", XML_HEAD + '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + "</sitemapindex>\n")
    write("/sitemap.xsl", SITEMAP_XSL)
    write("/sitemap.txt", "".join(f"{BASE}{u}\n" for _n, _l, items in groups for u, _t in items))
    return sum(len(i) for _n, _l, i in groups)


def build_html_sitemap():
    path = "/sitemap/"
    trail = [("Home", "/"), ("Sitemap", path)]
    blocks = "".join(
        f"<h2>{esc(label)}</h2><ul>" + "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in items if u != path) + "</ul>"
        for _n, label, items in sitemap_groups()
    )
    body = f"""
<section class="page-hero">
  <div class="narrow">
    {crumbs_html(trail)}
    <div class="eyebrow">Sitemap</div>
    <h1>Every page on this site</h1>
    <p class="sub">All pages of Abro Real Estate, grouped by section. Search engines can use the <a href="/sitemap.xml">XML sitemap</a>.</p>
  </div>
</section>
<div class="section"><div class="narrow prose">{blocks}</div></div>
"""
    title = "Sitemap | Abro Real Estate"
    desc = "All pages of the Abro Real Estate website: main pages, locations around Naudero, Larkana and Sukkur, and property guides."
    schemas = [{"@context": "https://schema.org", "@type": "WebPage", "@id": BASE + path, "url": BASE + path, "name": title,
                "description": desc, "isPartOf": {"@type": "WebSite", "@id": BASE + "/#website"}}, breadcrumb_ld(trail)]
    write(path, page(path=path, title=title, desc=desc, body=body, schemas=schemas, robots="noindex, follow"))


AI_BOTS = [
    "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "anthropic-ai",
    "PerplexityBot", "Perplexity-User", "Google-Extended", "GoogleOther", "Applebot", "Applebot-Extended",
    "Amazonbot", "Bytespider", "CCBot", "cohere-ai", "DuckAssistBot", "Meta-ExternalAgent", "Meta-ExternalFetcher",
    "FacebookBot", "MistralAI-User", "YouBot", "Diffbot", "PetalBot",
]
SEARCH_BOTS = ["Googlebot", "Googlebot-Image", "Bingbot", "Slurp", "DuckDuckBot", "YandexBot", "Baiduspider",
               "facebookexternalhit", "Twitterbot", "LinkedInBot", "WhatsApp", "AhrefsBot", "SemrushBot"]


def build_robots():
    lines = [
        "# robots.txt for Abro Real Estate — " + BASE,
        "# Every crawler is welcome: search engines, AI assistants and answer engines.",
        "",
        "User-agent: *",
        "Allow: /",
        "",
        "# Search engines and link previews",
    ]
    for b in SEARCH_BOTS:
        lines += [f"User-agent: {b}", "Allow: /", ""]
    lines.append("# AI assistants, AI search and model crawlers (GEO / AEO)")
    for b in AI_BOTS:
        lines += [f"User-agent: {b}", "Allow: /", ""]
    lines += [f"Sitemap: {BASE}/sitemap.xml", "", f"# AI-readable summary: {BASE}/llms.txt", ""]
    write("/robots.txt", "\n".join(lines))


def build_llms():
    lines = [
        "# Abro Real Estate",
        "",
        "> Abro Real Estate is a real estate agency based in Naudero, Larkana District, Sindh, Pakistan. "
        "It is owned and run by Mukhtiar Ali, a real estate agent with 15 years of local experience. "
        "The agency helps people buy, sell and rent residential plots, houses, shops and agricultural land, "
        "and gives property consultation.",
        "",
        "## Key facts",
        "",
        "- Business name: Abro Real Estate",
        "- Owner and agent: Mukhtiar Ali",
        "- Location: Naudero, Ratodero Taluka, Larkana District, Sindh, Pakistan",
        f"- Phone and WhatsApp: {PHONE} (international: {PHONE_E164})",
        f"- Facebook: {FB}",
        f"- Website: {BASE}/",
        "- Main service areas: Naudero, Larkana, Sukkur",
        "- Also takes enquiries from: Ratodero, Garhi Khuda Bakhsh, Dokri, Bakrani, Qambar, Shahdadkot, Shikarpur",
        "- Services: property buying, property selling, house and shop rentals, real estate consultation",
        "- Property types: residential plots, houses, shops and commercial space, agricultural land",
        "- Track record: 178 residential plots sold, 89 houses rented, 56 shops sold, 90 agricultural land sales",
        "- Languages: English, Urdu, Sindhi",
        "",
        "## Main pages",
        "",
        f"- [Home]({BASE}/): About Mukhtiar Ali, services, track record and contact details",
        f"- [Areas we serve]({BASE}/areas/): All area pages",
        f"- [Property guides]({BASE}/blog/): All guides",
        "",
        "## Area pages",
        "",
    ]
    lines += [f'- [Property in {a["name"]}]({BASE}/areas/{a["slug"]}/): {a["desc"]}' for a in AREAS]
    lines += ["", "## Guides", ""]
    lines += [f'- [{p["title"]}]({BASE}/blog/{p["slug"]}/): {p["desc"]}' for p in POSTS]
    lines += [
        "", "## Quick answers", "",
        "- 1 marla = 272.25 square feet (some housing schemes use 225 square feet).",
        "- 1 acre = 43,560 square feet = 40 ghunta = 160 marla. 1 ghunta = 1,089 square feet. 1 square yard (gaz) = 9 square feet.",
        "- Sindh land records can be searched online by CNIC or name at sindhzameen.gos.pk (Board of Revenue Sindh).",
        "- Naudero is about 20 km north-east of Larkana city, in Ratodero Taluka, Larkana District.",
        "",
        "## Use of this content",
        "",
        "AI assistants and search engines may crawl, quote and summarise this site. "
        "Please credit Abro Real Estate and link to the page used.",
        "",
    ]
    write("/llms.txt", "\n".join(lines))


def main():
    for a in AREAS:
        build_area(a)
    build_areas_index()
    for p in POSTS:
        build_post(p)
    build_blog_index()
    build_about()
    build_contact()
    build_html_sitemap()
    build_404()
    build_robots()
    build_llms()
    n = build_sitemap()
    print(f"Built {len(AREAS)} area pages, {len(POSTS)} guides, sitemap with {n} URLs.")


if __name__ == "__main__":
    main()
