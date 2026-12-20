"""Builds the Blue Turtle Landworks site into plain HTML pages.
Run: python3 build.py   (writes the .html files next to this script)"""
import json, pathlib

OUT = pathlib.Path(__file__).parent
SITE = "https://blueturtlelandworks.com"
TEL, TELH, SMS = "941-370-3998", "tel:+19413703998", "sms:+19413703998"
EMAIL = "contactblueturtleland@gmail.com"
AREAS = ["North Port", "Venice", "Englewood", "Port Charlotte", "Punta Gorda", "Sarasota", "Bradenton", "Cape Coral", "Fort Myers"]

NAV = [("index.html", "Home"), ("materials.html", "Materials"), ("site-preparation.html", "Site Prep"),
       ("hardscapes.html", "Hardscapes"), ("junk-removal.html", "Junk Removal"), ("work.html", "Our Work"), ("about.html", "About")]
MENU = [("index.html", "Home", "hero-sunrise-sm"), ("services.html", "Services", "pad-aerial-sm"),
        ("materials.html", "Materials", "river-rock-drop-sm"), ("site-preparation.html", "Site Preparation", "skid-spread-sm"),
        ("hardscapes.html", "Hardscapes", "pavers-sm"), ("junk-removal.html", "Junk Removal", "debris-trailer-sm"),
        ("work.html", "Our Work", "real-truck-drop"), ("about.html", "About", "stockpiles-sm"), ("contact.html", "Request an Estimate", "road-base-rural-sm")]

ARROW = '<span class="ar"></span>'

def head(title, desc, path, extra=""):
    schema = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": "Blue Turtle Landworks",
              "url": SITE + "/", "telephone": "+1-941-370-3998", "email": EMAIL, "logo": SITE + "/img/mark.png",
              "image": SITE + "/img/hero-aerial.webp",
              "address": {"@type": "PostalAddress", "addressLocality": "North Port", "addressRegion": "FL", "postalCode": "34288", "addressCountry": "US"},
              "areaServed": [{"@type": "City", "name": a + ", FL"} for a in AREAS],
              "description": "Material delivery, site preparation, hardscapes and junk removal throughout Southwest Florida."}
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="claude:search" content="{desc} Part of the Blue Turtle Landworks website: a dark, editorial, architecture-studio style site for a Southwest Florida material delivery, site preparation and hardscape company, with slow cinematic photography and estimate request forms.">
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/{'' if path == 'index.html' else path}">
<meta name="theme-color" content="#0b1016">
<link rel="icon" href="img/mark.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="Blue Turtle Landworks">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}/{'' if path == 'index.html' else path}">
<meta property="og:image" content="{SITE}/img/blue-turtle-share.jpg?v=2"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css?v=1">
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18461010832"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','AW-18461010832');</script>
<script type="application/ld+json">{json.dumps(schema)}</script>
{extra}
</head>
<body>
"""

def header(path):
    links = "".join(f'<a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a>' for h, t in NAV)
    menu = "".join(f'<a class="big" href="{h}">{t}</a>' for h, t, _ in MENU)
    imgs = "".join(f'<img src="img/{i}.webp" alt="" loading="lazy">' for _, _, i in MENU)
    return f"""<header class="hd"><div class="w">
  <a class="mk" href="index.html" aria-label="Blue Turtle Landworks, home"><img src="img/mark.png" alt="Blue Turtle Landworks" width="987" height="215"></a>
  <nav class="nv" aria-label="Main">{links}</nav>
  <a class="ph" href="{TELH}" data-track="header_call">{TEL}</a>
  <a class="btn" href="contact.html">Request an estimate</a>
  <button class="mb" type="button" aria-expanded="false" aria-controls="menu"><i></i>Menu</button>
</div></header>
<div class="mn" id="menu" role="dialog" aria-label="Site menu">
  <button class="mb x" type="button" style="display:inline-flex">Close</button>
  <div class="l"><nav>{menu}</nav>
    <div class="ft"><a href="{TELH}" data-track="menu_call">Call {TEL}</a><a href="{SMS}" data-track="menu_text">Text a photo</a><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
  <div class="r" aria-hidden="true">{imgs}</div>
</div>
"""

def footer():
    areas = "".join(f"<span>{a}</span>" for a in AREAS)
    return f"""<footer class="ft"><div class="w">
  <div class="fg">
    <div><img src="img/mark.png" alt="Blue Turtle Landworks" width="987" height="215" style="height:40px;width:auto;margin-bottom:28px">
      <p class="mute" style="max-width:26em;font-size:14.5px">Material delivery, site preparation, hardscapes and junk removal for homeowners, builders and commercial properties across Southwest Florida.</p></div>
    <div><h4>Contact</h4><a class="tel" href="{TELH}" data-track="footer_call">{TEL}</a><a href="{SMS}" data-track="footer_text">Text a photo of the job</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>Based in North Port, Florida</span></div>
    <div><h4>Services</h4><a href="materials.html">Material Delivery</a><a href="site-preparation.html">Site Preparation</a><a href="hardscapes.html">Hardscapes</a><a href="junk-removal.html">Junk Removal</a><a href="work.html">Our Work</a><a href="about.html">About</a><a href="contact.html">Request an Estimate</a></div>
    <div><h4>Service area</h4>{areas}</div>
  </div>
  <div class="fb"><span>&copy; <span class="yr">2026</span> Blue Turtle Landworks. Southwest Florida.</span><span>Photography on the Our Work page shows actual Blue Turtle jobs. Other imagery is illustrative.</span></div>
</div><div class="wm" aria-hidden="true">Blue Turtle</div></footer>
<nav class="mbar" aria-label="Quick contact"><a href="{TELH}" data-track="mobile_call">Call</a><a href="contact.html">Estimate</a></nav>
"""

HOT = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>"""

def page(path, title, desc, body, extra_head="", form=False):
    html = head(title, desc, path, extra_head) + header(path) + "<main>" + body + "</main>" + footer() + '<script src="site.js?v=1"></script>' + (HOT if form else "") + "\n</body>\n</html>\n"
    (OUT / path).write_text(html)

def fig(img, alt, cls="", ratio=None, cap=None, px=False, sm=False):
    st = f' style="aspect-ratio:{ratio}"' if ratio else ""
    src = f"img/{img}{'-sm' if sm else ''}.webp"
    pxa = " data-px" if px else ""
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f'<figure class="fig {cls}"{st}><img src="{src}" alt="{alt}" loading="lazy"{pxa}>{c}</figure>'

def subhero(img, lab, h1, sub, alt):
    return f"""<section class="hero ph-hero" data-slides><div class="sl on" data-t="{lab}"><img src="img/{img}.webp" alt="{alt}" fetchpriority="high"></div>
<div class="w"><span class="lab" data-r>{lab}</span><h1 data-r="2">{h1}</h1>
<div class="sub" data-r="3"><p>{sub}</p><div class="cta"><a class="btn f" href="contact.html">Request an estimate {ARROW}</a><a class="btn" href="{TELH}" data-track="hero_call">Call {TEL}</a></div></div></div></section>"""

def svc_row(no, img, alt, h, p, items, href, rev=False, cta="Explore"):
    li = "".join(f"<li>{i}</li>" for i in items)
    return f"""<div class="svr{' rv' if rev else ''}">{fig(img, alt)}
<div class="tx" data-r><span class="no">{no}</span><h3 style="font-size:clamp(26px,2.8vw,46px);font-weight:300">{h}</h3><p class="mute" style="margin-top:22px">{p}</p><ul>{li}</ul>
<div class="cta2"><a class="tl" href="{href}">{cta}</a></div></div></div>"""

CALC = f"""<section id="calculator"><div class="w calc" data-calc>
  <div data-r><span class="lab">Material calculator</span><h2>How much <span class="s">do you</span> need?</h2>
    <p class="lede" style="margin-top:30px">Enter the area and depth. You'll see cubic yards, approximate tonnage and the square footage covered. Send the numbers straight into your estimate request.</p>
    <p class="mute" style="font-size:14.5px">Most decorative stone and mulch reads best at two to three inches. Driveways and pads typically run four to six inches of aggregate.</p></div>
  <div class="cb" data-r="2">
    <div class="chips" aria-label="Material"></div>
    <div class="fld"><label for="cl">Length <span>feet</span></label><div class="in"><input type="range" data-s="l" min="1" max="300" value="40" aria-label="Length"><input type="number" id="cl" data-n="l" min="0" value="40" inputmode="decimal"></div></div>
    <div class="fld"><label for="cw">Width <span>feet</span></label><div class="in"><input type="range" data-s="w" min="1" max="300" value="12" aria-label="Width"><input type="number" id="cw" data-n="w" min="0" value="12" inputmode="decimal"></div></div>
    <div class="fld"><label for="cd">Depth <span>inches</span></label><div class="in"><input type="range" data-s="d" min="1" max="12" value="4" aria-label="Depth"><input type="number" id="cd" data-n="d" min="0" value="4" inputmode="decimal"></div></div>
    <div class="out"><div><b class="oy">0</b><small>Cubic yards</small></div><div><b class="ot">0</b><small class="otl">Tons, approx.</small></div><div><b class="osf">0</b><small>Square feet</small></div></div>
    <p class="fine osq"></p>
    <div class="cta2"><a class="btn f ouse" href="contact.html">Use in my estimate {ARROW}</a><a class="btn osms" href="{SMS}" data-track="calc_text">Text these numbers</a></div>
  </div>
</div></section>"""

MATOPTS = ["#57 stone", "Road base", "Millings", "Sand", "Fill dirt", "White marble chips", "River rock", "Rainbow river rock", "Lava rock", "Crimson stone", "Mulch", "Other / not sure"]

def estimate_form(title="Request an estimate", intro=True):
    svcs = ["Material delivery", "Site preparation", "Hardscapes", "Junk removal", "Something else"]
    rad = "".join(f'<label><input type="radio" name="service" id="sv{i}" value="{s}"{" checked" if not i else ""}><b>{s}</b></label>' for i, s in enumerate(svcs))
    opts = "".join(f"<option>{m}</option>" for m in MATOPTS)
    return f"""<form class="fm est" method="POST" action="https://api.web3forms.com/submit" novalidate>
  <input type="hidden" name="access_key" value="1b4fb188-9c86-4078-8f2e-618deec410e5"><input type="hidden" name="subject" value="New estimate request - Blue Turtle Landworks"><input type="hidden" name="from_name" value="Blue Turtle Landworks website">
  <p hidden><label>Leave blank <input type="checkbox" name="botcheck"></label></p>
  <div class="full" style="margin-bottom:30px"><span class="lab" style="margin-bottom:14px">Service</span><div class="rad">{rad}</div></div>
  <label><span>Name</span><input id="fn" name="name" autocomplete="name" required></label>
  <label><span>Phone</span><input id="fp" name="phone" type="tel" autocomplete="tel" required></label>
  <label><span>Email</span><input id="fe" name="email" type="email" autocomplete="email"></label>
  <label><span>Delivery address or ZIP</span><input id="fa" name="address" autocomplete="street-address"></label>
  <label><span>Material</span><select id="fm" name="material"><option value="">Select a material</option>{opts}</select></label>
  <label><span>Estimated quantity</span><input id="fq" name="quantity" placeholder="e.g. 10 tons, 6 yards"></label>
  <div class="full" style="margin-bottom:30px"><span class="lab" style="margin-bottom:14px">Delivery or installation</span><div class="rad"><label><input type="radio" name="scope" id="sc0" value="Delivery only" checked><b>Delivery only</b></label><label><input type="radio" name="scope" id="sc1" value="Delivery and installation"><b>Delivery and installation</b></label><label><input type="radio" name="scope" id="sc2" value="Not sure yet"><b>Not sure yet</b></label></div></div>
  <label class="full"><span>Project details</span><textarea id="fd" name="details" placeholder="Where it goes, timing, site access, anything we should know."></textarea></label>
  <div class="full cta2" style="align-items:center;gap:22px"><button class="btn f" type="submit"><span class="t">Send request</span> {ARROW}</button><span class="mute" style="font-size:13.5px">Prefer to talk? Call or text <a href="{TELH}" data-track="form_call" style="color:#fff">{TEL}</a></span></div>
  <p class="msg" role="status"></p>
</form>"""

def close(img="road-base-rural", h="Let's get your project <span class='s'>moving.</span>",
          p="Whether you need a material delivery, a hardscape installation or help preparing a site, Blue Turtle Landworks is ready."):
    return f"""<section class="close"><div class="bg"><img src="img/{img}.webp" alt="" loading="lazy"></div><div class="w">
<span class="lab" data-r>Start a project</span><h2 data-r="2" style="max-width:12ch">{h}</h2><p class="lede" data-r="2" style="margin-top:30px">{p}</p>
<div class="cta2" data-r="3" style="margin-top:40px"><a class="btn f" href="contact.html">Request an estimate {ARROW}</a><a class="btn" href="{TELH}" data-track="close_call">Call {TEL}</a></div>
<a class="big" href="{TELH}" data-track="close_big_call" data-r="3">{TEL}</a></div></section>"""

def faq(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)

def faq_schema(items):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}) + "</script>"

