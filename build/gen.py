#!/usr/bin/env python3
"""Static site generator for Liberty Roof Repairs. No build step at runtime —
this writes plain HTML/CSS/JS into the repo root."""
import os, re, shutil, html
from data import BIZ, SERVICES, AREAS, REVIEWS, GALLERY
from css import CRITICAL, REST

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = BIZ["domain"].rstrip("/")

def mini(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s*([{}:;,>])\s*", r"\1", css)
    css = re.sub(r"\s+", " ", css)
    return css.replace(";}", "}").strip()

CRIT_MIN, REST_MIN = mini(CRITICAL), mini(REST)

def e(s):
    return html.escape(str(s), quote=True)

# ---------------------------------------------------------------- pieces ----

def pic(p, name, alt, cls="", w=None, h=None, lazy=True, sizes=None, fetch=None):
    """<picture> with WebP + JPG/PNG fallback."""
    fb = "png" if os.path.exists(os.path.join(ROOT, "images", name + ".png")) else "jpg"
    a = [f'src="{p}images/{name}.{fb}"', f'alt="{e(alt)}"']
    if cls: a.append(f'class="{cls}"')
    if w: a.append(f'width="{w}"')
    if h: a.append(f'height="{h}"')
    a.append('loading="lazy" decoding="async"' if lazy else 'decoding="async"')
    if fetch: a.append(f'fetchpriority="{fetch}"')
    return (f'<picture><source srcset="{p}images/{name}.webp" type="image/webp">'
            f'<img {" ".join(a)}></picture>')

NAV = [("", "Home"), ("services/", "Services"), ("areas/", "Service Areas"),
       ("about/", "About"), ("gallery/", "Gallery"), ("reviews/", "Reviews"),
       ("contact/", "Contact")]

def header(p, current):
    cur = ' aria-current="page"'
    items = "".join(
        f'<li><a href="{p}{href}index.html"'
        f'{cur if href == current else ""}>{label}</a></li>'
        for href, label in NAV)
    return f"""<div class="topbar"><div class="topbar-in"><span class="hide-s">Family owned &middot; Glen Waverley</span><span><b>10 year workmanship warranty</b></span></div></div>
<header class="hdr"><div class="hdr-in">
<a class="brand" href="{p}index.html"><span class="brand-t">Liberty Roof Repairs</span><span class="brand-s">Melbourne</span></a>
<div class="hdr-call"><a class="hdr-num" href="tel:{BIZ['phone_office_tel']}"><b>Call us</b>{BIZ['phone_office']}</a><a class="btn btn-sm hdr-quote" href="{p}contact/index.html">Free quote</a><button class="nav-btn" id="navBtn" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span></button></div>
</div><nav class="nav" id="nav"><ul>{items}</ul></nav></header>"""

def quoteform(p, heading="Request a free inspection", sub=None, sid="quote"):
    sub = sub or (f"Tell us what the roof is doing. We come out, look at it properly and put a written price in front of you. "
                  f"No charge for the visit.")
    opts = "".join(f'<option>{s["name"]}</option>' for s in SERVICES)
    return f"""<div class="quote" id="{sid}">
<div class="quote-head"><h2 class="dsp">{heading}</h2><p class="sub">{sub}</p></div>
<form class="jsQuote" novalidate>
<div class="f2"><div><label for="{sid}-n">Name</label><input id="{sid}-n" name="name" autocomplete="name" required></div>
<div><label for="{sid}-p">Phone</label><input id="{sid}-p" name="phone" type="tel" autocomplete="tel" required></div></div>
<div class="f2"><div><label for="{sid}-s">Suburb</label><input id="{sid}-s" name="suburb" autocomplete="address-level2"></div>
<div><label for="{sid}-w">What do you need?</label><select id="{sid}-w" name="service"><option>Not sure yet</option>{opts}</select></div></div>
<div><label for="{sid}-m">Anything we should know</label><textarea id="{sid}-m" name="message" placeholder="Water stain on the hallway ceiling after last week's rain..."></textarea></div>
<button class="btn" type="submit">Request my free quote</button>
<p class="form-note">Or call <a href="tel:{BIZ['phone_office_tel']}">{BIZ['phone_office']}</a>. For an active leak, call the 24/7 mobile on <a href="tel:{BIZ['phone_mobile_tel']}">{BIZ['phone_mobile']}</a>.</p>
</form>
<div class="trust"><span>{BIZ['years']} years in Melbourne</span><span>Fully insured</span><span>10 year workmanship warranty</span><span>Free written quotes</span></div>
</div>"""

def cta(p, heading="Get the roof looked at properly", body=None):
    body = body or "A free site inspection and a written, itemised quote. If it does not need doing, we will tell you that too."
    return f"""<section class="cta"><div class="wrap"><h2 class="dsp">{heading}</h2><p>{body}</p>
<div class="cta-nums"><a class="btn" href="tel:{BIZ['phone_office_tel']}">{BIZ['phone_office']}</a><a class="btn" href="{p}contact/index.html">Request a quote</a></div></div></section>"""

def footer(p):
    svc = "".join(f'<li><a href="{p}services/{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    ar = "".join(f'<li><a href="{p}areas/{sl}.html">{n}</a></li>' for sl, n, _, _ in AREAS[:6])
    return f"""<footer><div class="wrap-wide"><div class="fgrid">
<div><h4>Liberty Roof Repairs</h4>
<p class="muted">Family owned roofing across Melbourne for more than {BIZ['years']} years. Restorations, leak repairs, replacements, metal roof plumbing and roof carpentry, all under a {BIZ['warranty'].replace('10 year warranty on all workmanship and materials','10 year workmanship and materials warranty')}.</p>
<ul><li><a href="tel:{BIZ['phone_office_tel']}">Office {BIZ['phone_office']}</a></li>
<li><a href="tel:{BIZ['phone_mobile_tel']}">24/7 mobile {BIZ['phone_mobile']}</a></li>
<li><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
<li class="muted">{BIZ['street']}, {BIZ['suburb']} {BIZ['state']} {BIZ['postcode']}</li></ul></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Areas we cover</h4><ul>{ar}<li><a href="{p}areas/index.html">All service areas</a></li></ul></div>
</div><div class="legal"><span>&copy; 2026 {BIZ['name']}</span><span>ABN {BIZ['abn']}</span><span>Fully insured</span></div></div></footer>"""

JS = r"""
(function(){
var EMAIL='%EMAIL%',PHONE='%PHONE%',TEL='%TEL%';
var b=document.getElementById('navBtn'),n=document.getElementById('nav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)})}
function err(f,msg){
 var p=f.querySelector('.form-err');
 if(!p){p=document.createElement('p');p.className='form-err';f.insertBefore(p,f.firstChild)}
 p.textContent=msg;
}
Array.prototype.forEach.call(document.querySelectorAll('form.jsQuote'),function(f){
 f.addEventListener('submit',function(ev){
  ev.preventDefault();
  var g=function(k){var el=f.elements[k];return el?el.value.trim():''};
  var name=g('name'),phone=g('phone');
  if(!name||!phone){err(f,'Please add your name and a phone number so we can call you back.');return}
  var suburb=g('suburb'),svc=g('service'),msg=g('message');
  var body='Name: '+name+'\nPhone: '+phone+'\nSuburb: '+(suburb||'-')+'\nService: '+(svc||'-')+'\n\n'+(msg||'');
  var subject='Free quote request - '+name+(suburb?' ('+suburb+')':'');
  var box=document.createElement('div');
  box.className='sent';
  box.innerHTML='<h3>Thanks '+name.replace(/[<>&]/g,'')+', that is on its way.</h3>'+
   '<p>Your email program should have opened with the details below already filled in. Press send and we will call you back, usually the same day.</p>'+
   '<p class="sent-alt">Nothing opened? Call us on <a href="tel:'+TEL+'">'+PHONE+'</a> or email <a href="mailto:'+EMAIL+'">'+EMAIL+'</a> and quote these details:</p>'+
   '<pre>'+body.replace(/[<>&]/g,'')+'</pre>';
  f.parentNode.replaceChild(box,f);
  window.location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
 })
});
})();
""".replace("%EMAIL%", BIZ["email"]).replace("%PHONE%", BIZ["phone_office"]).replace("%TEL%", BIZ["phone_office_tel"])


def schema_localbusiness(p):
    return {
        "@type": "RoofingContractor",
        "@id": SITE + "/#business",
        "name": BIZ["name"],
        "url": SITE + "/",
        "telephone": "+61386186947",
        "email": BIZ["email"],
        "image": SITE + "/images/hero-roof-crew-melbourne.jpg",
        "logo": SITE + "/images/liberty-roof-repairs-logo.png",
        "priceRange": "$$",
        "address": {"@type": "PostalAddress", "streetAddress": BIZ["street"],
                    "addressLocality": BIZ["suburb"], "addressRegion": BIZ["state"],
                    "postalCode": BIZ["postcode"], "addressCountry": "AU"},
        "areaServed": [{"@type": "City", "name": "Melbourne"}] +
                      [{"@type": "Place", "name": n} for _, n, _, _ in AREAS],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
            "opens": "00:00", "closes": "23:59"}],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"]}} for s in SERVICES],
    }

import json

def page(path, title, desc, body, depth, canonical, extra_schema=None, current=""):
    p = "../" * depth
    graph = [schema_localbusiness(p),
             {"@type": "WebPage", "@id": canonical + "#webpage", "url": canonical,
              "name": title, "description": desc, "isPartOf": {"@id": SITE + "/#website"},
              "about": {"@id": SITE + "/#business"}},
             {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/",
              "name": BIZ["name"], "publisher": {"@id": SITE + "/#business"}}]
    if extra_schema:
        graph.extend(extra_schema)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, separators=(",", ":"))
    doc = f"""<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#0e0e10">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/images/hero-roof-crew-melbourne.jpg">
<meta property="og:locale" content="en_AU">
<link rel="icon" href="{p}images/liberty-roof-repairs-logo.png">
<style>{CRIT_MIN}</style>
<link rel="stylesheet" href="{p}assets/site.css" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="{p}assets/site.css"></noscript>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header(p, current)}
<main>
{body}
</main>
{footer(p)}
<div class="callbar"><a href="tel:{BIZ['phone_office_tel']}">Call {BIZ['phone_office']}</a><a href="{p}contact/index.html">Free quote</a></div>
<script src="{p}assets/site.js" defer></script>
</body>
</html>"""
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(doc)
    return path

# ----------------------------------------------------------------- pages ----
pages = []

def crumbs(p, trail):
    bits = [f'<a href="{p}index.html">Home</a>']
    for label, href in trail[:-1]:
        bits.append(f'<a href="{p}{href}">{label}</a>')
    bits.append(f'<span>{trail[-1][0]}</span>')
    return f'<div class="wrap"><p class="crumb">{" / ".join(bits)}</p></div>'

# ---- Home
svc_list = "".join(
    f'<li><a href="services/{s["slug"]}.html"><span class="n">{s["num"]}</span>'
    f'<span class="t dsp">{s["name"]}</span><span class="d">{s["short"]}</span>'
    f'<span class="more">Read more</span></a></li>' for s in SERVICES)

home_gal = "".join(
    f'<figure>{pic("", n, a, w=500, h=500)}<figcaption>{c}</figcaption></figure>'
    for n, a, c in GALLERY[:8])

home = f"""
<section class="hero"><div class="hero-img">{pic("", "hero-roof-crew-melbourne", "Liberty Roof Repairs crew re-bedding a tile roof on a Melbourne home", lazy=False, w=1024, h=682, fetch="high")}</div>
<div class="hero-in">
<p class="eyebrow">Glen Waverley &middot; All of Melbourne</p>
<h1 class="dsp">The roofers Melbourne homeowners call back</h1>
<p>Family owned for more than {BIZ['years']} years. Restorations, leak repairs and full replacements, with a {BIZ['warranty']}.</p>
<div class="hero-cta"><a class="btn" href="#quote">Get a free inspection</a><a class="btn btn-ghost" href="tel:{BIZ['phone_office_tel']}">{BIZ['phone_office']}</a></div>
</div></section>

<section style="padding-top:34px"><div class="wrap">{quoteform("")}</div></section>

<section class="band"><div class="wrap-wide"><div class="stats">
<div><div class="v dsp">{BIZ['years']}+</div><div class="k">Years in Melbourne</div></div>
<div><div class="v dsp">500+</div><div class="k">Homes looked after</div></div>
<div><div class="v dsp">10 yr</div><div class="k">Workmanship warranty</div></div>
<div><div class="v dsp">24/7</div><div class="k">Emergency leak line</div></div>
</div></div></section>

<section><div class="wrap">
<p class="eyebrow">What we do</p><div class="rule"></div>
<h2 class="dsp">Six things, done properly</h2>
<p class="lede">We are roofers. Not a general trade business that also climbs ladders. Everything below is work our own crews carry out.</p>
</div><div class="wrap"><ul class="svc">{svc_list}</ul></div></section>

<section class="band"><div class="wrap-wide"><div class="grid2">
<div><p class="eyebrow">About Liberty</p><div class="rule"></div>
<h2 class="dsp">A family business, still run like one</h2>
<p>Liberty Roof Repairs is a family owned business working out of Glen Waverley. For more than {BIZ['years']} years we have built a reputation on a solid foundation of high quality workmanship and on treating a customer's home the way we would want ours treated.</p>
<p>Every quote is written down and itemised before anything starts. The price you sign is the price you pay, and every job leaves with a {BIZ['warranty']}.</p>
<ul class="ticks"><li>Free site inspection and a written quote</li><li>Licensed roof plumbers and licensed carpenters</li><li>Fully insured and fully registered</li><li>Residential, commercial and industrial</li></ul>
<a class="btn btn-ghost" href="about/index.html">More about us</a></div>
<div class="figset">{home_gal}</div>
</div></div></section>

<section><div class="wrap">
<p class="eyebrow">How a job runs</p><div class="rule"></div>
<h2 class="dsp">Four steps, no surprises</h2>
<ol class="steps">
<li><h3>Inspection and consultation</h3><p class="muted">We come out, get on the roof and find what is actually wrong rather than guessing from the driveway. Free.</p></li>
<li><h3>Transparent estimate and planning</h3><p class="muted">A written, itemised quote. If part of the work can wait a year, we say so.</p></li>
<li><h3>Professional repair or installation</h3><p class="muted">Our own crews, our own materials, and the property protected while we work.</p></li>
<li><h3>Final inspection and clean up</h3><p class="muted">We walk the job with you and the site goes back to how we found it.</p></li>
</ol></div></section>

<section class="band"><div class="wrap">
<p class="eyebrow">What customers say</p><div class="rule"></div>
<h2 class="dsp">In their words</h2>
<div class="quotes">""" + "".join(
    f'<blockquote><p class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</p><p>{t}</p><cite>{n}</cite></blockquote>'
    for n, t in REVIEWS[:2]) + f"""</div>
<p style="margin-top:24px"><a class="btn btn-ghost" href="reviews/index.html">Read all reviews</a></p>
</div></section>

<section><div class="wrap">
<p class="eyebrow">Where we work</p><div class="rule"></div>
<h2 class="dsp">Across Melbourne, based in Glen Waverley</h2>
<p class="lede">We cover Melbourne and the surrounding areas. These are the suburbs we are in most weeks.</p>
<div class="areas">""" + "".join(
    f'<a href="areas/{sl}.html">{n}<span class="pc">{pc}</span></a>' for sl, n, pc, _ in AREAS) + """</div>
</div></section>
""" + cta("")

pages.append(page("index.html",
    f"Roof Repairs Melbourne | {BIZ['name']} | Free Inspection",
    f"Family owned Melbourne roofers with {BIZ['years']}+ years on the tools. Roof restorations, leaking roof repairs, replacements and metal roof plumbing, with a 10 year workmanship warranty. Free inspection.",
    home, 0, SITE + "/", current=""))

# ---- Services index
svc_full = "".join(
    f'<li><a href="{s["slug"]}.html"><span class="n">{s["num"]}</span>'
    f'<span class="t dsp">{s["name"]}</span><span class="d">{s["short"]}</span>'
    f'<span class="more">Read more</span></a></li>' for s in SERVICES)

svc_body = crumbs("../", [("Services", "services/index.html")]) + f"""
<section style="padding-top:26px"><div class="wrap">
<p class="eyebrow">Our services</p><div class="rule"></div>
<h1 class="dsp">Roofing services in Melbourne</h1>
<p class="lede">Everything on this page is carried out by our own licensed crews, and everything carries the same {BIZ['warranty']}.</p>
</div><div class="wrap"><ul class="svc">{svc_full}</ul></div></section>
<section style="padding-top:0"><div class="wrap">{quoteform("../", "Not sure which one you need?", "Describe what the roof is doing and we will tell you. The inspection is free either way.")}</div></section>
""" + cta("../")

pages.append(page("services/index.html", f"Roofing Services Melbourne | {BIZ['name']}",
    "Roof restorations, leaking roof repairs, roof replacement, maintenance, metal roof plumbing and roof carpentry across Melbourne. Free inspection and a 10 year workmanship warranty.",
    svc_body, 1, SITE + "/services/", current="services/"))

# ---- Service pages
for s in SERVICES:
    blocks = ""
    for h, items in s["body"]:
        blocks += f'<h3 style="margin-top:26px">{h}</h3><ul class="ticks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
    gal = "".join(f'<figure>{pic("../", n, a, w=500, h=500)}</figure>'
                  for n, a in zip(s["gallery"], s["gallery_alt"]))
    others = "".join(f'<li><a href="{o["slug"]}.html"><span class="n">{o["num"]}</span>'
                     f'<span class="t dsp">{o["name"]}</span><span class="d">{o["short"]}</span></a></li>'
                     for o in SERVICES if o["slug"] != s["slug"])
    body = crumbs("../", [("Services", "services/index.html"), (s["name"], "")]) + f"""
<section style="padding-top:22px"><div class="wrap">
<p class="eyebrow">{s['num']} &middot; Services</p><div class="rule"></div>
<h1 class="dsp">{s['h1']}</h1>
<p class="lede">{s['lede']}</p>
</div></section>
<section style="padding:0 0 44px"><div class="wrap">{pic("../", s['hero'], s['hero_alt'], w=1024, h=682)}</div></section>
<section style="padding-top:0"><div class="wrap-wide"><div class="grid2">
<div>{blocks}<p style="margin-top:22px">{s['closing']}</p></div>
<div>{quoteform("../", "Free inspection", f"Tell us about the {s['name'].lower()} you need and we will come and look at it.", sid="q-" + s['slug'])}</div>
</div></div></section>
<section class="band"><div class="wrap-wide"><h2 class="dsp">{s['name']}, on the job</h2><div class="gal">{gal}</div></div></section>
<section><div class="wrap"><p class="eyebrow">Also from Liberty</p><div class="rule"></div><ul class="svc">{others}</ul></div></section>
""" + cta("../")
    schema = [{"@type": "Service", "@id": f"{SITE}/services/{s['slug']}.html#service",
               "name": s["name"], "serviceType": s["name"], "description": s["meta"],
               "provider": {"@id": SITE + "/#business"},
               "areaServed": [{"@type": "City", "name": "Melbourne"}],
               "url": f"{SITE}/services/{s['slug']}.html"}]
    pages.append(page(f"services/{s['slug']}.html", s["title"], s["meta"], body, 1,
                      f"{SITE}/services/{s['slug']}.html", schema, current="services/"))

# ---- Areas index
area_links = "".join(f'<a href="{sl}.html">{n}<span class="pc">{pc}</span></a>' for sl, n, pc, _ in AREAS)
areas_body = crumbs("../", [("Service Areas", "areas/index.html")]) + f"""
<section style="padding-top:26px"><div class="wrap">
<p class="eyebrow">Service areas</p><div class="rule"></div>
<h1 class="dsp">Roofing across Melbourne</h1>
<p class="lede">We work out of Glen Waverley and cover Melbourne and the surrounding areas. If your suburb is not listed, call us anyway. It is usually still a yes.</p>
</div></section>
<section style="padding-top:0"><div class="wrap-wide"><div class="areas">{area_links}</div></div></section>
<section><div class="wrap">{quoteform("../", "Book a free inspection", "Give us the suburb and what the roof is doing.")}</div></section>
""" + cta("../")
pages.append(page("areas/index.html", f"Service Areas | Roofing Across Melbourne | {BIZ['name']}",
    "Liberty Roof Repairs covers Melbourne from our Glen Waverley base, including Mount Waverley, Wheelers Hill, Box Hill, Blackburn, Doncaster, Camberwell, Clayton, Oakleigh, Rowville and Ringwood.",
    areas_body, 1, SITE + "/areas/", current="areas/"))

# ---- Suburb pages
for sl, n, pc, note in AREAS:
    slist = "".join(f'<li><a href="../services/{s["slug"]}.html"><span class="n">{s["num"]}</span>'
                    f'<span class="t dsp">{s["name"]}</span><span class="d">{s["short"]}</span></a></li>' for s in SERVICES)
    nearby = "".join(f'<a href="{sl2}.html">{n2}<span class="pc">{pc2}</span></a>'
                     for sl2, n2, pc2, _ in AREAS if sl2 != sl)
    body = crumbs("../", [("Service Areas", "areas/index.html"), (n, "")]) + f"""
<section style="padding-top:22px"><div class="wrap">
<p class="eyebrow">Service area &middot; {n} {pc}</p><div class="rule"></div>
<h1 class="dsp">Roof Repairs in {n}</h1>
<p class="lede">{note}</p>
</div></section>
<section style="padding:0 0 40px"><div class="wrap">{pic("../", "liberty-roof-repairs-job-site", f"Liberty Roof Repairs site set up outside a home near {n}", w=1024, h=682)}</div></section>
<section style="padding-top:0"><div class="wrap-wide"><div class="grid2">
<div>
<h2 class="dsp">Getting to {n}</h2>
<p>Our yard is on {BIZ['street']}, {BIZ['suburb']}, so {n} is a short run for us. That matters more than it sounds: it is the difference between someone looking at your roof this week and someone booking you in for next month.</p>
<p>We come out, get up on the roof and give you a written, itemised quote before anything is committed to. The inspection costs nothing, and if the roof does not need the work, we will say so.</p>
<ul class="ticks"><li>Free {n} roof inspection and written quote</li><li>24/7 emergency leak call out</li><li>Licensed roof plumbers and carpenters</li><li>Fully insured, {BIZ['warranty']}</li></ul>
<a class="btn btn-ghost" href="../gallery/index.html">See recent work</a>
</div>
<div>{quoteform("../", f"Free quote in {n}", f"Tell us the street and what the roof is doing. We will call you back.", sid="q-" + sl)}</div>
</div></div></section>
<section class="band"><div class="wrap"><p class="eyebrow">What we do in {n}</p><div class="rule"></div><h2 class="dsp">Our services</h2><ul class="svc">{slist}</ul></div></section>
<section><div class="wrap-wide"><p class="eyebrow">Nearby</p><div class="rule"></div><h2 class="dsp">Other suburbs we cover</h2><div class="areas">{nearby}</div></div></section>
""" + cta("../", f"Roof trouble in {n}?")
    schema = [{"@type": "Service", "@id": f"{SITE}/areas/{sl}.html#service",
               "name": f"Roof repairs in {n}", "serviceType": "Roof repair",
               "provider": {"@id": SITE + "/#business"},
               "areaServed": {"@type": "Place", "name": f"{n} VIC {pc}"},
               "url": f"{SITE}/areas/{sl}.html"}]
    pages.append(page(f"areas/{sl}.html", f"Roof Repairs {n} | {BIZ['name']}",
        f"Roof repairs, restorations and leak repairs in {n} VIC {pc}. Family owned Melbourne roofers with {BIZ['years']}+ years' experience. Free inspection and a 10 year workmanship warranty.",
        body, 1, f"{SITE}/areas/{sl}.html", schema, current="areas/"))

# ---- About
about_body = crumbs("../", [("About", "about/index.html")]) + f"""
<section style="padding-top:26px"><div class="wrap">
<p class="eyebrow">About us</p><div class="rule"></div>
<h1 class="dsp">Twenty five years on Melbourne roofs</h1>
<p class="lede">Liberty Roof Repairs is a family owned business committed to making a difference to the community of Melbourne with affordable roofing solutions.</p>
</div></section>
<section style="padding:0 0 44px"><div class="wrap">{pic("../", "roof-maintenance-crew", "Liberty Roof Repairs crew at work on a Melbourne roof", w=1200, h=800)}</div></section>
<section style="padding-top:0"><div class="wrap-wide"><div class="grid2"><div>
<p>For more than {BIZ['years']} years we have built a reputation on a solid foundation of high quality workmanship. We are a trusted partner for roofing in Melbourne and the surrounding areas, and most of our work now comes from people whose neighbours we have already worked for.</p>
<h3 style="margin-top:28px">Impeccable</h3><p class="muted">Our team takes pride in roofing work of the highest quality, so the roof is not only secure but looks the way it should from the street.</p>
<h3>Affordable</h3><p class="muted">Good roofing should be within reach. We price competitively without cutting the parts of the job you cannot see.</p>
<h3>Professional</h3><p class="muted">A highly skilled team, on site when we say we will be, and off site with the property left clean.</p>
<h3>Transparent</h3><p class="muted">Clear communication, honest assessments and detailed quotations, so you know exactly what to expect before anyone climbs a ladder.</p>
<p style="margin-top:26px">At Liberty Roof Repairs we do not just repair roofs, we build trust. That is not a slogan, it is the only reason a business like ours lasts {BIZ['years']} years.</p>
<h3 style="margin-top:28px">The details</h3>
<ul class="ticks"><li>ABN {BIZ['abn']}</li><li>{BIZ['street']}, {BIZ['suburb']} {BIZ['state']} {BIZ['postcode']}</li><li>Licensed roof plumbers and licensed carpenters</li><li>Fully insured and fully registered</li><li>{BIZ['warranty'].capitalize()}</li><li>24/7 emergency roof leak repairs</li></ul>
</div><div>{quoteform("../", "Talk to us", "No obligation, no charge for the visit.", sid="q-about")}</div></div></div></section>
<section class="band"><div class="wrap-wide"><h2 class="dsp">On the tools</h2><div class="gal">""" + "".join(
    f'<figure>{pic("../", n, a, w=500, h=500)}</figure>' for n, a, c in GALLERY[8:16]) + """</div></div></section>
""" + cta("../")
pages.append(page("about/index.html", f"About Us | Family Owned Melbourne Roofers | {BIZ['name']}",
    f"Liberty Roof Repairs is a family owned Melbourne roofing business with more than {BIZ['years']} years' experience. Based in Glen Waverley, fully insured, with a 10 year workmanship warranty.",
    about_body, 1, SITE + "/about/", current="about/"))

# ---- Gallery
gal_all = "".join(f'<figure>{pic("../", n, a, w=500, h=500)}<figcaption>{c}</figcaption></figure>'
                  for n, a, c in GALLERY)
gal_body = crumbs("../", [("Gallery", "gallery/index.html")]) + f"""
<section style="padding-top:26px"><div class="wrap">
<p class="eyebrow">Recent works</p><div class="rule"></div>
<h1 class="dsp">Real roofs, real jobs</h1>
<p class="lede">Every photo below is one of ours, taken on a Melbourne job. Nothing here is a stock image.</p>
</div></section>
<section style="padding-top:0"><div class="wrap-wide"><div class="gal">{gal_all}</div></div></section>
<section><div class="wrap">{quoteform("../", "Want yours to look like this?", "Free inspection, written quote, no obligation.", sid="q-gallery")}</div></section>
""" + cta("../")
pages.append(page("gallery/index.html", f"Gallery of Recent Roofing Works | {BIZ['name']}",
    "Photos from recent Liberty Roof Repairs jobs across Melbourne: roof restorations, valley replacements, leak repairs, metal roofing and full roof replacements.",
    gal_body, 1, SITE + "/gallery/", current="gallery/"))

# ---- Reviews
rev = "".join(f'<blockquote><p class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</p><p>{t}</p><cite>{n}</cite></blockquote>'
              for n, t in REVIEWS)
rev_body = crumbs("../", [("Reviews", "reviews/index.html")]) + f"""
<section style="padding-top:26px"><div class="wrap">
<p class="eyebrow">Reviews</p><div class="rule"></div>
<h1 class="dsp">What Melbourne customers say</h1>
<p class="lede">Reviews left by Liberty Roof Repairs customers.</p>
</div></section>
<section style="padding-top:0"><div class="wrap-wide"><div class="quotes">{rev}</div></div></section>
<section class="band"><div class="wrap"><h2 class="dsp">Why people call us back</h2>
<ul class="ticks"><li>Same day assessment on storm damage where we can</li><li>Written, itemised quotes with nothing added later</li><li>{BIZ['warranty'].capitalize()}</li><li>Licensed roof plumbers and carpenters, fully insured</li><li>The site left clean when we leave</li></ul>
<p><a class="btn btn-ghost" href="../gallery/index.html">See the work behind the reviews</a></p></div></section>
<section><div class="wrap">{quoteform("../", "Join them", "Free inspection and a written quote.", sid="q-reviews")}</div></section>
""" + cta("../")
schema_rev = [{"@type": "Review", "itemReviewed": {"@id": SITE + "/#business"},
               "author": {"@type": "Person", "name": n}, "reviewBody": t,
               "reviewRating": {"@type": "Rating", "ratingValue": "5", "bestRating": "5"}}
              for n, t in REVIEWS]
pages.append(page("reviews/index.html", f"Customer Reviews | {BIZ['name']} Melbourne",
    "Read what Melbourne homeowners say about Liberty Roof Repairs, covering storm damage repairs, roof restorations and leak repairs.",
    rev_body, 1, SITE + "/reviews/", schema_rev, current="reviews/"))

# ---- Contact
contact_body = crumbs("../", [("Contact", "contact/index.html")]) + f"""
<section style="padding-top:26px"><div class="wrap">
<p class="eyebrow">Contact</p><div class="rule"></div>
<h1 class="dsp">Get a free roof inspection</h1>
<p class="lede">Call the office during the day. If water is coming in right now, call the mobile. It is answered 24/7.</p>
</div></section>
<section style="padding-top:22px"><div class="wrap-wide"><div class="grid2">
<div>{quoteform("../", "Request a quote", "We will call you back to book a time that suits.", sid="q-contact")}</div>
<div>
<h2 class="dsp">Direct lines</h2>
<ul class="ticks">
<li><strong>Office</strong><br><a href="tel:{BIZ['phone_office_tel']}">{BIZ['phone_office']}</a></li>
<li><strong>24/7 emergency roof leaks</strong><br><a href="tel:{BIZ['phone_mobile_tel']}">{BIZ['phone_mobile']}</a></li>
<li><strong>Email</strong><br><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
<li><strong>Address</strong><br>{BIZ['street']}, {BIZ['suburb']} {BIZ['state']} {BIZ['postcode']}</li>
<li><strong>ABN</strong><br>{BIZ['abn']}</li>
</ul>
<h3 style="margin-top:26px">Hours</h3>
<p class="muted">Office hours Monday to Saturday. Emergency roof leak call outs 24 hours, seven days.</p>
<h3 style="margin-top:26px">What happens next</h3>
<ol class="steps" style="margin-top:14px">
<li><h3>We call you back</h3><p class="muted">Usually the same day.</p></li>
<li><h3>We inspect the roof</h3><p class="muted">Properly, from up there. Free.</p></li>
<li><h3>You get a written quote</h3><p class="muted">Itemised, with nothing added later.</p></li>
</ol>
</div></div></div></section>
""" + cta("../", "Prefer to just call?", f"The office is on {BIZ['phone_office']} and the 24/7 mobile is {BIZ['phone_mobile']}.")
pages.append(page("contact/index.html", f"Contact | Free Roof Inspection Melbourne | {BIZ['name']}",
    f"Contact Liberty Roof Repairs in Glen Waverley. Office {BIZ['phone_office']}, 24/7 emergency roof leaks {BIZ['phone_mobile']}. Free inspection and written quote across Melbourne.",
    contact_body, 1, SITE + "/contact/", current="contact/"))

# ---- 404
nf = f"""<section style="padding-top:60px"><div class="wrap"><p class="eyebrow">404</p><div class="rule"></div>
<h1 class="dsp">That page has moved</h1><p class="lede">The page you were after is not here. The roof is fine.</p>
<p><a class="btn" href="index.html">Back to the home page</a></p></div></section>"""
pages.append(page("404.html", "Page not found | " + BIZ["name"],
    "The page you were looking for could not be found.", nf, 0, SITE + "/404.html"))

# --------------------------------------------------------------- assets ----
os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
open(os.path.join(ROOT, "assets", "site.css"), "w").write(REST_MIN)
open(os.path.join(ROOT, "assets", "site.js"), "w").write(re.sub(r"\n+", "\n", JS).strip())

urls = []
for p in pages:
    if p == "404.html":
        continue
    u = SITE + "/" + ("" if p == "index.html" else p.replace("index.html", ""))
    prio = "1.0" if p == "index.html" else ("0.8" if p.startswith(("services/", "contact")) else "0.6")
    urls.append(f"<url><loc>{u}</loc><changefreq>monthly</changefreq><priority>{prio}</priority></url>")
open(os.path.join(ROOT, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(urls) + "\n</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(
    f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
open(os.path.join(ROOT, ".nojekyll"), "w").write("")

print(f"{len(pages)} pages written")
for p in pages:
    print(" ", p)
