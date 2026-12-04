#!/usr/bin/env python3
"""Generate public/*.html + sitemap.xml + robots.txt for Gōka (Houston TX) —
lane template v2 (T2 shape: home, menu hub, counter + lounge detail pages, about,
gallery, contact, privacy + 404/thanks). Facts only from card t_5a031af7 verified
facts, the shop's own GBP listing (name/address/phone/coords/category, 2026-12-04),
the shop's own soft-opening menu graphic (its Google listing photo), and the cited
press extracts (Hoodline/Community Impact/Houston Chronicle). Shop identity only.
LASTMOD fixed so regeneration is byte-identical."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://goka-demo.up.railway.app"
SITE = "Gōka"
SITE_ASCII = "Goka"
CITY = "Houston"
ADDR_LINE = "3503 W. Dallas St., Floor 2, Houston, TX 77019"
ADDR_SHORT = "3503 W. Dallas St., Floor 2"
PHONE = "(346) 352-4092"
PHONE_TEL = "+13463524092"
GEO = ("29.7570342", "-95.402923")  # shop's own Google listing
LASTMOD = "2026-12-04"
MAPQ = "3503+W+Dallas+St+Floor+2,+Houston,+TX+77019"
OPENTABLE = "https://www.opentable.com/r/goka-houston"
IG = "https://www.instagram.com/goka.htx/"

BIZ = {
    "@context": "https://schema.org",
    "@type": "Restaurant",
    "@id": ORIGIN + "/#restaurant",
    "name": SITE,
    "alternateName": ["Goka", "Gōka 豪火"],
    "url": ORIGIN + "/",
    "image": ORIGIN + "/og.png",
    "description": ("Japanese-Mediterranean restaurant, sushi bar and rooftop patio on the second "
                    "floor above Georgia James in Montrose — the U.S. flagship of Mexico City's "
                    "Gitano Capital, opening December 4, 2026."),
    "servesCuisine": ["Japanese", "Mediterranean"],
    "telephone": PHONE_TEL,
    "priceRange": "$15–$70",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "3503 W. Dallas St., Floor 2",
        "addressLocality": "Houston",
        "addressRegion": "TX",
        "postalCode": "77019",
        "addressCountry": "US"
    },
    "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
    "foundingDate": "2026-12",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday"],
         "opens": "16:00", "closes": "23:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Thursday", "Friday", "Saturday"],
         "opens": "16:00", "closes": "01:00"}
    ],
    "sameAs": [IG, OPENTABLE],
    "hasMap": "https://www.google.com/maps/search/?api=1&query=" + MAPQ
}

MENU = {
    "Hot Starters": ("温かい前菜", [
        ("Rice Waffle", 24, "tuna tartare, caramelized onion, chives"),
        ("Karaage", 15, "cucumber, kimchi caramel, pickled daikon"),
        ("Spicy Udon", 18, "chili peanut sauce, toro ginza, lemon"),
        ("Charred Cabbage", 17, "black garlic foam, dukkah"),
        ("Roasted Mushrooms", 15, "brown butter, broccoli pesto, furikake")]),
    "Cold Starters": ("冷たい前菜", [
        ("Edamame Hummus", 15, "pickles, sesame rice crackers")]),
    "Crudos / Cold Sushi": ("クルード", [
        ("Kanpachi Crudo", 22, "onion ash, Thai vinaigrette"),
        ("Chirashi Sushi", 70, "chef's fish selection, aka shari, nori"),
        ("Hamachi Crudo", 25, "red curry aguachile, pickles, garlic chips"),
        ("Salmon Crudo", 21, "preserved lemon, salsa verde")]),
    "Donabe Rice": ("土鍋ごはん", [
        ("Crab Donabe", 32, "wasabi butter crab, chives, lemon")])
}

def menu_ld():
    sections = []
    for name, (jp, items) in MENU.items():
        sections.append({
            "@type": "MenuSection", "name": f"{name} {jp}",
            "hasMenuItem": [{"@type": "MenuItem", "name": n,
                             "description": d,
                             "offers": {"@type": "Offer", "price": str(p), "priceCurrency": "USD"}}
                            for n, p, d in items]})
    return {"@context": "https://schema.org", "@type": "Menu", "name": "Gōka soft-opening menu",
            "inLanguage": "en", "hasMenuSection": sections}

NAV = ('<a class="skip" href="#main">Skip to content</a>\n'
       '<header class="top">\n'
       '  <a class="brand" href="/"><span class="bmark" aria-hidden="true">豪</span>'
       '<span class="bword">Gōka<em>Japanese-Mediterranean</em></span></a>\n'
       '  <nav aria-label="Main"><a href="/menu">Menu</a><a href="/counter">Counter</a>'
       '<a href="/lounge">Lounge</a><a href="/about">About</a><a href="/gallery">Photos</a>'
       '<a href="/contact">Contact</a>'
       f'<a class="navcta" href="tel:{PHONE_TEL}">Call {PHONE}</a></nav>\n'
       '</header>')

FOOTER = ('<footer class="site">\n'
          '  <div class="fwrap">\n'
          f'    <p class="fbrand">{SITE} <span aria-hidden="true">豪火</span></p>\n'
          f'    <address class="fnap">{ADDR_LINE} · <a href="tel:{PHONE_TEL}">{PHONE}</a></address>\n'
          '    <p class="fhours">Mon–Wed 4–11 pm · Thu–Sat 4 pm–1 am · Sun closed</p>\n'
          '    <p class="footline"><a href="/menu">Menu</a> · <a href="/counter">Kappo counter</a> · '
          '<a href="/lounge">Lounge &amp; patio</a> · <a href="/about">About</a> · '
          '<a href="/gallery">Photos</a> · <a href="/contact">Contact</a> · '
          '<a href="/privacy">Privacy</a></p>\n'
          '    <p class="fsmall">Second floor above Georgia James · Montrose · Reservations on '
          f'<a href="{OPENTABLE}" rel="noopener">OpenTable</a></p>\n'
          '  </div>\n'
          '</footer>')

def head(path, title, desc, ld=None, extra=""):
    lds = ""
    if ld:
        for block in (ld if isinstance(ld, list) else [ld]):
            lds += '<script type="application/ld+json">' + json.dumps(block, ensure_ascii=False) + "</script>\n"
    can = ORIGIN + path
    return f'''<!DOCTYPE html>
<!-- BUILT-2026-12-04 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{can}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{can}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ORIGIN}/og.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{lds}{extra}</head>'''

def crumb(*pairs):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"}]
    for i, (name, path) in enumerate(pairs, start=2):
        items.append({"@type": "ListItem", "position": i, "name": name, "item": ORIGIN + path})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}

def webpage(title, desc, path, name):
    return {"@context": "https://schema.org", "@type": "WebPage", "@id": ORIGIN + path + "#webpage",
            "url": ORIGIN + path, "name": name, "description": desc, "inLanguage": "en",
            "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#restaurant"}}

def website_node():
    return {"@context": "https://schema.org", "@type": "WebSite", "@id": ORIGIN + "/#website",
            "url": ORIGIN + "/", "name": SITE,
            "publisher": {"@id": ORIGIN + "/#restaurant"}}

def doc(path, title, desc, body, ld=None, extra=""):
    blocks = ([BIZ] if path == "/" else [])
    if path == "/":
        blocks += [website_node(), webpage(title, desc, path, "Home — " + SITE)]
    if ld:
        blocks += ld if isinstance(ld, list) else [ld]
    return head(path, title, desc, blocks, extra) + "\n<body>\n" + NAV + "\n<main id=\"main\">\n" + body + "\n</main>\n" + FOOTER + "\n</body>\n</html>\n"

def menu_rows():
    out = []
    for name, (jp, items) in MENU.items():
        out.append(f'<section class="msec"><h2>{name} <span class="jp">{jp}</span></h2><ul class="mrows">')
        for n, p, d in items:
            out.append(f'<li><span class="mi"><strong>{n}</strong> <i>{d}</i></span>'
                       f'<span class="mp" aria-label="price {p} dollars">{p}</span></li>')
        out.append("</ul></section>")
    return "\n".join(out)

PAGES = {}

# ---------------------------------------------------------------- home
PAGES["/index.html"] = doc("/", f"{SITE} — Japanese-Mediterranean Restaurant &amp; Sushi, Houston TX",
    "Gōka is a 120-seat Japanese-Mediterranean restaurant, sushi bar, kappo counter, cocktail lounge "
    "and rooftop patio on the second floor above Georgia James in Montrose. Opening December 4, 2026.",
    f'''<section class="hero">
  <div class="hero-in">
    <p class="eyebrow">Montrose · Houston, Texas · Opens December 4, 2026</p>
    <h1 class="wordmark">Gōka <span class="jp" aria-hidden="true">豪火</span></h1>
    <p class="hero-sub">A modern fusion menu of shareable plates, sushi, and vibrant flavors, paired
    with a highly crafted cocktail program — the first U.S. Japanese concept from Mexico City's
    Gitano Capital.</p>
    <p class="cta-row">
      <a class="btn solid" href="{OPENTABLE}" rel="noopener">Reserve on OpenTable</a>
      <a class="btn ghost" href="tel:{PHONE_TEL}">Call {PHONE}</a>
    </p>
    <p class="herometa">{ADDR_LINE} · second floor above Georgia James</p>
  </div>
</section>

<section class="band ink">
  <div class="wrap cols4">
    <div class="fact"><strong>120 seats</strong><span>one room, second floor above Georgia James</span></div>
    <div class="fact"><strong>Kappo counter</strong><span>chefs prepare dishes in view of the seating</span></div>
    <div class="fact"><strong>Dry-aged fish</strong><span>a Houston-first program, per Community Impact</span></div>
    <div class="fact"><strong>Rooftop patio</strong><span>plus a cocktail lounge open until 1 am Thu–Sat</span></div>
  </div>
</section>

<section class="wrap sec">
  <h2>From the soft-opening menu</h2>
  <p class="lede">Shareable plates and crudo, donabe rice, and a sushi counter led by chef Campbell
  Mahaffey. Dishes and prices as posted by the restaurant; the menu may change.</p>
  <div class="plates">
    <article class="plate"><h3>Rice Waffle <span class="mp">24</span></h3><p>tuna tartare, caramelized onion, chives</p></article>
    <article class="plate"><h3>Kanpachi Crudo <span class="mp">22</span></h3><p>onion ash, Thai vinaigrette</p></article>
    <article class="plate"><h3>Hamachi Crudo <span class="mp">25</span></h3><p>red curry aguachile, pickles, garlic chips</p></article>
    <article class="plate"><h3>Crab Donabe <span class="mp">32</span></h3><p>wasabi butter crab, chives, lemon</p></article>
  </div>
  <p class="cta-row"><a class="btn solid" href="/menu">See the full menu</a> <a class="btn line" href="/counter">The kappo counter</a></p>
</section>

<section class="band paper" id="photos">
  <div class="wrap">
    <h2>House photos</h2>
    <p class="lede">From the restaurant's own listing. Full gallery on the <a href="/gallery">Photos</a> page.</p>
    <div class="gph gph-sec">
      <figure><img src="/assets/shop/photo-1.jpg" alt="Tuna tartare spooned over crisp rice waffles, dots of cream" width="900" height="675" loading="eager"><figcaption>Rice Waffle — tuna tartare, caramelized onion, chives</figcaption></figure>
      <figure><img src="/assets/shop/photo-3.jpg" alt="Seared tuna in a blue-glazed bowl under a crown of microgreens in red-orange sauce" width="900" height="675" loading="eager"><figcaption>Seared tuna, microgreens, chili oil</figcaption></figure>
      <figure><img src="/assets/shop/photo-4.jpg" alt="Sushi rolls torched with a blue flame in a dark kitchen" width="900" height="675" loading="eager"><figcaption>Rolls over flame</figcaption></figure>
      <figure><img src="/assets/shop/photo-5.jpg" alt="Hands setting shiso leaves on an open nori assembly with rice and fish" width="900" height="675" loading="eager"><figcaption>Plating, by hand</figcaption></figure>
    </div>
  </div>
</section>

<section class="wrap sec visit">
  <div class="vgrid">
    <div>
      <h2>Visit</h2>
      <address>{ADDR_LINE}<br>Second floor above Georgia James, Montrose</address>
      <p><a href="tel:{PHONE_TEL}">{PHONE}</a> · <a href="{IG}" rel="noopener">@goka.htx</a></p>
      <table class="hours">
        <tr><th>Mon–Wed</th><td>4–11 pm</td></tr>
        <tr><th>Thu–Sat</th><td>4 pm–1 am</td></tr>
        <tr><th>Sun</th><td>Closed</td></tr>
      </table>
      <p class="cta-row"><a class="btn solid" href="{OPENTABLE}" rel="noopener">Reserve on OpenTable</a></p>
    </div>
    <div class="mapbox">
      <iframe title="Map — Gōka, 3503 W. Dallas St Floor 2, Houston TX" src="https://www.google.com/maps?q={MAPQ}&amp;output=embed" loading="eager" width="100%" height="340" style="border:0" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
    </div>
  </div>
</section>''')

# ---------------------------------------------------------------- menu
PAGES["/menu.html"] = doc("/menu", f"Menu — {SITE}, Houston TX",
    "The Gōka soft-opening menu: hot and cold starters, crudos and cold sushi, and donabe rice — "
    "shareable Japanese-Mediterranean plates in Montrose, Houston.",
    f'''<section class="band ink pagehead">
  <div class="wrap">
    <p class="eyebrow">Soft opening · December 2026</p>
    <h1>Menu <span class="jp" aria-hidden="true">豪火</span></h1>
    <p class="lede">Shareable plates, crudo, cold sushi and donabe rice — Japanese technique,
    Mediterranean flavor. As posted by the restaurant; dishes and prices may change.</p>
  </div>
</section>
<section class="wrap sec">
{menu_rows()}
  <p class="mnote">Soft-opening menu as posted by Gōka. The press preview also lists handrolls,
  sashimi, nigiri and an A5 Akashi ribeye among early menu items.</p>
</section>''',
    ld=[menu_ld(), crumb(("Menu", "/menu")), webpage("Menu", "Gōka soft-opening menu.", "/menu", f"Menu — {SITE}")])

# ---------------------------------------------------------------- counter
PAGES["/counter.html"] = doc("/counter", f"Kappo Counter &amp; Sushi Program — {SITE}, Houston TX",
    "Watch chefs work at Gōka's kappo-style counter; the sushi counter is led by chef Campbell "
    "Mahaffey, and the kitchen runs what Community Impact calls Houston's first dry-aged fish program.",
    f'''<section class="band ink pagehead">
  <div class="wrap">
    <p class="eyebrow">The room · seats one</p>
    <h1>Kappo counter <span class="jp" aria-hidden="true">板前</span></h1>
    <p class="lede">Dishes prepared in view of the seating — a kappo-style counter at the heart of
    the 120-seat room.</p>
  </div>
</section>
<section class="wrap sec prose">
  <h2>The sushi counter</h2>
  <p>Campbell Mahaffey leads Gōka's sushi counter. He spent four years at the Culinary Institute of
  America in New York and worked under chef Masakazu Ozawa in Houston before joining the restaurant,
  according to Community Impact Newspaper.</p>
  <h2>Dry-aged fish</h2>
  <p>Gōka will introduce what Community Impact describes as Houston's first dry-aged fish program —
  a technique that concentrates flavor in sushi-grade fish over time.</p>
  <h2>On the early menu</h2>
  <p>Press previews list handrolls, sashimi, nigiri and an A5 Akashi ribeye among the counter's
  early offerings, alongside the raw-bar crudos on the <a href="/menu">menu page</a>.</p>
  <p class="cta-row"><a class="btn solid" href="{OPENTABLE}" rel="noopener">Reserve on OpenTable</a>
  <a class="btn line" href="/lounge">Lounge &amp; rooftop patio</a></p>
</section>''',
    ld=[crumb(("Kappo counter", "/counter")), webpage("Kappo counter", "Gōka's kappo counter and sushi program.", "/counter", f"Kappo Counter — {SITE}")])

# ---------------------------------------------------------------- lounge
PAGES["/lounge.html"] = doc("/lounge", f"Cocktail Lounge &amp; Rooftop Patio — {SITE}, Houston TX",
    "A highly crafted cocktail program, a rooftop patio, and a late Thu–Sat hour: until 1 a.m. in a "
    "speakeasy-style space above Georgia James in Montrose.",
    f'''<section class="band ink pagehead">
  <div class="wrap">
    <p class="eyebrow">The room · seats two</p>
    <h1>Lounge &amp; rooftop <span class="jp" aria-hidden="true">巴</span></h1>
    <p class="lede">A cocktail lounge and rooftop patio on the second floor above Georgia James —
    the Houston Chronicle describes the space as speakeasy-style.</p>
  </div>
</section>
<section class="wrap sec prose">
  <h2>The cocktail program</h2>
  <p>The restaurant's own OpenTable listing pairs its shareable plates and sushi with "a high
  crafted cocktail program."</p>
  <h2>Late hours</h2>
  <table class="hours">
    <tr><th>Mon–Wed</th><td>4–11 pm</td></tr>
    <tr><th>Thu–Sat</th><td>4 pm–1 am</td></tr>
    <tr><th>Sun</th><td>Closed</td></tr>
  </table>
  <h2>The patio</h2>
  <p>Gōka's rooftop patio looks over Dallas Street in Montrose; the restaurant opens December 4,
  2026.</p>
  <p class="cta-row"><a class="btn solid" href="{OPENTABLE}" rel="noopener">Reserve on OpenTable</a>
  <a class="btn line" href="/counter">The kappo counter</a></p>
</section>''',
    ld=[crumb(("Lounge &amp; rooftop", "/lounge")), webpage("Lounge", "Gōka's cocktail lounge and rooftop patio.", "/lounge", f"Cocktail Lounge — {SITE}")])

# ---------------------------------------------------------------- about
PAGES["/about.html"] = doc("/about", f"About — {SITE}, Houston TX",
    "Gōka is the first U.S. Japanese concept from Mexico City's Gitano Capital — the group behind "
    "Ojo de Agua in Houston and Wabi and Koyi Sushi in Mexico City.",
    f'''<section class="band ink pagehead">
  <div class="wrap">
    <p class="eyebrow">The group · Mexico City → Houston</p>
    <h1>About Gōka <span class="jp" aria-hidden="true">豪火</span></h1>
    <p class="lede">The first Japanese concept in the United States for the Mexico City-based
    restaurant group behind it.</p>
  </div>
</section>
<section class="wrap sec prose">
  <h2>Gitano Capital</h2>
  <p>Gōka is the U.S. flagship of Gitano Capital, a Mexico City restaurant group. The group already
  operates Ojo de Agua locations in River Oaks and The Woodlands and in Texas Medical Center's
  Helix Park, along with four restaurants under the Wabi Sushi and Koyi Sushi names in Mexico
  City.</p>
  <h2>Built for Houston</h2>
  <p>Gitano Capital co-founder Patricio Quiroz said Gōka was developed as a distinctive dining
  experience for Houston, according to Community Impact Newspaper and Hoodline.</p>
  <h2>Opening</h2>
  <p>Gōka opens Friday, December 4, 2026 at 3503 W. Dallas St., on the second floor above the
  Georgia James steakhouse in Montrose.</p>
  <p class="cta-row"><a class="btn solid" href="{OPENTABLE}" rel="noopener">Reserve on OpenTable</a>
  <a class="btn line" href="/menu">See the menu</a></p>
</section>''',
    ld=[crumb(("About", "/about")), webpage("About", "Gōka and Gitano Capital.", "/about", f"About — {SITE}")])

# ---------------------------------------------------------------- gallery
PAGES["/gallery.html"] = doc("/gallery", f"Photos — {SITE}, Houston TX",
    "House photos from Gōka's own listing: rice waffle, seared tuna, torched rolls, plating at the "
    "counter, and the soft-opening menu.",
    '''<section class="band ink pagehead">
  <div class="wrap">
    <p class="eyebrow">House photos</p>
    <h1>Photos <span class="jp" aria-hidden="true">豪火</span></h1>
    <p class="lede">From the restaurant's own Google listing.</p>
  </div>
</section>
<section class="wrap sec">
  <div class="gal">
    <figure><img src="/assets/shop/photo-1.jpg" alt="Tuna tartare spooned over crisp rice waffles with dots of cream" width="900" height="675" loading="eager"><figcaption>Rice Waffle — tuna tartare, caramelized onion, chives</figcaption></figure>
    <figure><img src="/assets/shop/photo-3.jpg" alt="Seared tuna in a blue-glazed ceramic bowl under microgreens in red-orange sauce" width="900" height="675" loading="eager"><figcaption>Seared tuna, microgreens, chili oil</figcaption></figure>
    <figure><img src="/assets/shop/photo-4.jpg" alt="Sushi rolls topped with salmon and sauce being torched with a blue flame" width="900" height="675" loading="eager"><figcaption>Rolls over flame</figcaption></figure>
    <figure><img src="/assets/shop/photo-5.jpg" alt="Hands placing shiso leaves on an open nori assembly of rice and fish" width="900" height="675" loading="eager"><figcaption>Plating, by hand</figcaption></figure>
    <figure><img src="/assets/shop/photo-6.jpg" alt="Gōka soft-opening menu graphic: hot starters, crudos, cold starters and donabe rice with prices" width="900" height="675" loading="eager"><figcaption>The soft-opening menu, as posted</figcaption></figure>
  </div>
</section>''',
    ld=[crumb(("Photos", "/gallery")), webpage("Photos", "Gōka house photos.", "/gallery", f"Photos — {SITE}")])

# ---------------------------------------------------------------- contact
PAGES["/contact.html"] = doc("/contact", f"Contact &amp; Reservations — {SITE}, Houston TX",
    "Reservations on OpenTable, by phone at (346) 352-4092, or through this form. Gōka, 3503 W. "
    "Dallas St., Floor 2, Houston TX 77019 — second floor above Georgia James.",
    f'''<section class="band ink pagehead">
  <div class="wrap">
    <p class="eyebrow">Montrose · second floor above Georgia James</p>
    <h1>Contact <span class="jp" aria-hidden="true">豪火</span></h1>
    <p class="lede">Reservations open December 4, 2026.</p>
  </div>
</section>
<section class="wrap sec cgrid">
  <div>
    <h2>Reserve or call</h2>
    <p class="cta-row"><a class="btn solid" href="{OPENTABLE}" rel="noopener">Reserve on OpenTable</a>
    <a class="btn line" href="tel:{PHONE_TEL}">{PHONE}</a></p>
    <address>{ADDR_LINE}<br>Montrose, Houston</address>
    <p><a href="{IG}" rel="noopener">Instagram @goka.htx</a></p>
    <table class="hours">
      <tr><th>Mon–Wed</th><td>4–11 pm</td></tr>
      <tr><th>Thu–Sat</th><td>4 pm–1 am</td></tr>
      <tr><th>Sun</th><td>Closed</td></tr>
    </table>
    <div class="mapbox">
      <iframe title="Map — Gōka, 3503 W. Dallas St Floor 2, Houston TX" src="https://www.google.com/maps?q={MAPQ}&amp;output=embed" loading="eager" width="100%" height="300" style="border:0" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
    </div>
  </div>
  <div>
    <h2>Send a message</h2>
    <form class="cform" method="post" action="/contact">
      <label>Name<input name="name" required maxlength="120" autocomplete="name"></label>
      <label>Phone<input name="phone" maxlength="40" autocomplete="tel"></label>
      <label>Email<input name="email" type="email" maxlength="160" autocomplete="email"></label>
      <label>Message<textarea name="message" rows="6" required maxlength="2000"></textarea></label>
      <button class="btn solid" type="submit">Send message</button>
      <p class="fnote">This form sends a message to the restaurant.</p>
    </form>
  </div>
</section>''',
    ld=[crumb(("Contact", "/contact")), webpage("Contact", "Gōka contact and reservations.", "/contact", f"Contact — {SITE}")])

# ---------------------------------------------------------------- privacy
PAGES["/privacy.html"] = doc("/privacy", f"Privacy — {SITE}, Houston TX",
    "How Gōka's website handles the few details you send through its contact form.",
    '''<section class="band ink pagehead">
  <div class="wrap"><h1>Privacy</h1></div>
</section>
<section class="wrap sec prose">
  <h2>Contact form</h2>
  <p>The contact form collects the name, phone number, email address and message you type into it,
  and sends them to the restaurant by email so the restaurant can reply. Only name and message are
  required; the rest are optional.</p>
  <h2>Use of the information</h2>
  <p>The details are used to answer your message. They are not sold, and this site runs no
  third-party advertising or analytics scripts.</p>
  <h2>Cookies</h2>
  <p>This site sets no cookies of its own. The embedded Google map is served by Google and may set
  cookies under Google's policies.</p>
</section>''',
    ld=[crumb(("Privacy", "/privacy")), webpage("Privacy", "Gōka privacy notice.", "/privacy", f"Privacy — {SITE}")])

# ---------------------------------------------------------------- thanks
PAGES["/thanks.html"] = doc("/thanks", f"Thank you — {SITE}",
    "Your message is on its way to the restaurant. For reservations, call (346) 352-4092 or book on OpenTable.",
    '''<section class="band ink" style="min-height:52vh;display:grid;place-items:center;text-align:center">
  <div class="wrap">
    <h1>Thank you</h1>
    <p class="lede">Your message is on its way to the restaurant. For reservations, call
    (346) 352-4092 or book on OpenTable.</p>
    <p class="cta-row"><a class="btn ghost" href="/">Back to Gōka</a></p>
  </div>
</section>''')

# ---------------------------------------------------------------- 404
PAGES["/404.html"] = doc("/404", f"Page not found — {SITE}",
    "That page doesn't exist. Back to Gōka's home, menu or contact page.",
    '''<section class="band ink" style="min-height:52vh;display:grid;place-items:center;text-align:center">
  <div class="wrap">
    <p class="eyebrow">404</p>
    <h1>Page not found</h1>
    <p class="lede">The page you're after isn't here. Try the menu, the counter, or contact.</p>
    <p class="cta-row"><a class="btn ghost" href="/">Home</a> <a class="btn ghost" href="/menu">Menu</a>
    <a class="btn ghost" href="/contact">Contact</a></p>
  </div>
</section>''')

os.makedirs(PUB, exist_ok=True)
for path, html in PAGES.items():
    with open(os.path.join(PUB, os.path.basename(path) if path != "/" else "index.html"), "w") as f:
        f.write(html)

sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in ["/", "/menu", "/counter", "/lounge", "/about", "/gallery", "/contact", "/privacy"]:
    sitemap.append(f"  <url><loc>{ORIGIN}{p}</loc><lastmod>{LASTMOD}</lastmod></url>")
sitemap.append("</urlset>")
open(os.path.join(PUB, "sitemap.xml"), "w").write("\n".join(sitemap) + "\n")

open(os.path.join(PUB, "robots.txt"), "w").write(
    "User-agent: *\nAllow: /\nDisallow: /thanks\nDisallow: /open\nDisallow: /healthz\n\n"
    f"Sitemap: {ORIGIN}/sitemap.xml\n")

print("wrote", len(PAGES), "pages + sitemap + robots to", PUB)