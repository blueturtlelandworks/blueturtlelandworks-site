import re

# ================================================================== v2 PAGES
NAV = [("materials.html", "Materials"), ("land-clearing.html", "Clearing"), ("pavers.html", "Pavers"),
       ("driveways.html", "Driveways"), ("hardscapes.html", "Hardscapes"), ("junk-removal.html", "Hauling"), ("work.html", "Our Work")]
MENU = [("index.html", "Home", "hero-sunrise-sm"), ("materials.html", "Material Delivery", "river-rock-drop-sm"),
        ("land-clearing.html", "Land Clearing", "skid-spread-sm"), ("pavers.html", "Pavers", "pv-drive"), ("paver-gallery.html", "Paver Gallery", "pg-walk-sm"),
        ("driveways.html", "Driveways", "road-base-rural-sm"), ("hardscapes.html", "Rock Beds &amp; Hardscapes", "marble-modern-sm"),
        ("junk-removal.html", "Debris Hauling", "debris-trailer-sm"), ("lawn-care.html", "Lawn Care", "real-lawn"),
        ("work.html", "Our Work", "real-truck-drop"), ("about.html", "Company", "real-night-wide"), ("contact.html", "Request an Estimate", "hero-aerial-sm")]
SERVICES = ["Material delivery", "Land clearing", "Pavers", "Driveways", "Rock beds &amp; hardscapes", "Skid steer work", "Boulders &amp; riprap", "Debris hauling", "Lawn care", "Something else"]

def footer():
    towns = {"Venice", "Port Charlotte", "Punta Gorda", "Englewood", "Sarasota"}
    areas = "".join(f'<a href="{a.lower().replace(" ", "-")}-fl.html">{a}</a>' if a in towns else f"<span>{a}</span>" for a in AREAS)
    return f"""<footer class="ft"><div class="w">
  <div class="fg">
    <div><img src="img/mark.png" alt="Blue Turtle Landworks" width="987" height="215" style="height:42px;width:auto;margin-bottom:28px">
      <p class="mute" style="max-width:26em;font-size:14.5px">Material delivery, land clearing, pavers, driveways and hardscapes for homeowners, builders and commercial properties across Southwest Florida.</p></div>
    <div><h4>Contact</h4><a class="tel" href="{TELH}" data-track="footer_call">{TEL}</a><a href="{SMS}" data-track="footer_text">Text a photo of the job</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>North Port, Florida</span></div>
    <div><h4>Services</h4><a href="materials.html">Material Delivery</a><a href="land-clearing.html">Land Clearing &amp; Fill</a><a href="pavers.html">Pavers</a><a href="driveways.html">Driveways</a><a href="gravel-driveways.html">Gravel Driveways</a><a href="driveway-repair.html">Driveway Repair</a><a href="skid-steer.html">Skid Steer Work</a><a href="boulders-riprap.html">Boulders &amp; Riprap</a><a href="hardscapes.html">Rock Beds &amp; Hardscapes</a><a href="junk-removal.html">Debris Hauling</a><a href="lawn-care.html">Lawn Care</a></div>
    <div><h4>Company</h4><a href="work.html">Our Work</a><a href="paver-gallery.html">Paver Gallery</a><a href="about.html">Company</a><a href="services.html">All Services</a><a href="contact.html">Request an Estimate</a><h4 style="margin-top:28px">Service area</h4>{areas}</div>
  </div>
  <p class="note"><b>A note on our work.</b> Blue Turtle Landworks performs land clearing and brush mulching; yard leveling and low-spot fill; gravel, crushed concrete, shell and dirt shed pads, with the shed permit handled by the owner or shed company; private dirt, gravel and shell driveways and parking pads within your property lines, including regrading existing driveways; and material hauling and delivery. Work that requires a permit begins once the required permits are in place. House pads, commercial work and new-lot grading are referred to licensed, insured operators in our trusted network.</p>
  <div class="fb"><span>&copy; <span class="yr">2026</span> Blue Turtle Landworks. North Port, Florida.</span><span>Photography on the Our Work and Paver Gallery pages show actual jobs by Blue Turtle and our paver installer. Other imagery is illustrative.</span></div>
</div><div class="wm" aria-hidden="true">Blue Turtle</div></footer>
<nav class="mbar" aria-label="Quick contact"><a href="{TELH}" data-track="mobile_call">Call</a><a href="contact.html">Estimate</a></nav>
"""

def estimate_form(preset=None):
    rad = "".join(f'<label><input type="radio" name="service" id="sv{i}" value="{s.replace("&amp;", "&")}"{" checked" if (s == preset or (not preset and not i)) else ""}><b>{s}</b></label>' for i, s in enumerate(SERVICES))
    opts = "".join(f"<option>{m}</option>" for m in MATOPTS)
    return f"""<form class="fm est" method="POST" action="https://api.web3forms.com/submit" novalidate>
  <input type="hidden" name="access_key" value="1b4fb188-9c86-4078-8f2e-618deec410e5"><input type="hidden" name="subject" value="New estimate request - Blue Turtle Landworks"><input type="hidden" name="from_name" value="Blue Turtle Landworks website">
  <p hidden><label>Leave blank <input type="checkbox" name="botcheck"></label></p>
  <div class="full" style="margin-bottom:30px"><span class="lab" style="margin-bottom:14px">Service</span><div class="rad">{rad}</div></div>
  <label><span>Name</span><input id="fn" name="name" autocomplete="name" maxlength="100" required></label>
  <label><span>Phone</span><input id="fp" name="phone" type="tel" autocomplete="tel" maxlength="30" required></label>
  <label><span>Email</span><input id="fe" name="email" type="email" autocomplete="email" maxlength="150"></label>
  <label><span>Property address or ZIP</span><input id="fa" name="address" autocomplete="street-address" maxlength="200"></label>
  <label><span>Material (if any)</span><select id="fm" name="material"><option value="">Select a material</option>{opts}</select></label>
  <label><span>Estimated quantity or size</span><input id="fq" name="quantity" maxlength="120" placeholder="e.g. 20 tons, 12x16 pad, 600 sq ft"></label>
  <div class="full" style="margin-bottom:30px"><span class="lab" style="margin-bottom:14px">Scope</span><div class="rad"><label><input type="radio" name="scope" id="sc0" value="Delivery only" checked><b>Delivery only</b></label><label><input type="radio" name="scope" id="sc1" value="Delivered and installed"><b>Delivered and installed</b></label><label><input type="radio" name="scope" id="sc2" value="Full project"><b>Full project</b></label></div></div>
  <label class="full"><span>Project details</span><textarea id="fd" name="details" maxlength="3000" placeholder="What you're building, site access, timing."></textarea></label>
  <div class="full cta2" style="align-items:center;gap:22px"><button class="btn f" type="submit"><span class="t">Send request</span> {ARROW}</button><span class="mute" style="font-size:13.5px">Or call or text <a href="{TELH}" data-track="form_call" style="color:#fff">{TEL}</a></span></div>
  <p class="msg" role="status"></p>
</form>"""

def form_section(lab, h, p, preset=None, sid="estimate"):
    return f"""<section class="ln" id="{sid}"><div class="w ed" style="align-items:start">
  <div style="grid-column:1/5" data-r><span class="lab">{lab}</span><h2 style="font-size:clamp(30px,3.6vw,60px)">{h}</h2><p class="mute" style="margin-top:26px">{p}</p>
    <a class="d" href="{TELH}" data-track="form_big_call" style="display:block;margin-top:34px;font-size:clamp(26px,2.4vw,40px)">{TEL}</a></div>
  <div style="grid-column:6/13" data-r="2">{estimate_form(preset)}</div></div></section>"""

def hero(slides, lab, h1, sub, cta=None, full=True):
    def m(s, a, i):
        if s.startswith("vid:"):
            _, v, p = s.split(":"); return f'<video src="media/{v}.mp4" poster="img/{p}.webp" muted loop playsinline preload="metadata" aria-label="{a}"></video>'
        return f'<img src="img/{s}.webp" alt="{a}"{" fetchpriority=high" if not i else " loading=lazy"}>'
    sl = "".join(f'<div class="sl{" on" if not i else ""}" data-t="{t}">{m(s, a, i)}</div>' for i, (s, t, a) in enumerate(slides))
    ix = f'<div class="ix" aria-hidden="true"><b>01</b> / {len(slides):02d}<span class="bar"></span><span class="t"></span></div>' if len(slides) > 1 else ""
    c = cta or f'<a class="btn f" href="contact.html">Request an estimate {ARROW}</a><a class="btn" href="{TELH}" data-track="hero_call">{TEL}</a>'
    return f"""<section class="hero{'' if full else ' ph-hero'}" data-slides>{sl}{ix}
<div class="w"><span class="lab" data-r>{lab}</span><h1 data-r="2">{h1}</h1>
<div class="sub" data-r="3"><p>{sub}</p><div class="cta">{c}</div></div></div></section>"""

def marquee(words):
    seq = "".join(f"<span>{w}</span>" for w in words)
    return f'<div class="mq" aria-hidden="true"><div class="tr">{seq}{seq}</div></div>'

def statement(lab, text, link=None):
    out = []
    for tok in text.split(" "):
        if tok.startswith("[[") and tok.endswith("]]"):
            out.append(f'<span class="chip"><img src="img/{tok[2:-2]}.webp" alt="" loading="lazy"></span>')
        elif tok.startswith("_") and tok.endswith("_"):
            out.append(f'<span class="wd s">{tok[1:-1].replace("~", " ")}</span>')
        else:
            out.append(f'<span class="wd">{tok}</span>')
    l = f'<a class="tl" href="{link[0]}" style="margin-top:50px">{link[1]}</a>' if link else ""
    return f'<section><div class="w"><span class="lab" data-r>{lab}</span><p class="stm">{" ".join(out)}</p>{l}</div></section>'

def story(chs, lab="The process"):
    c = "".join(f'<div class="ch{" on" if not i else ""}" data-h="{h}" data-p="{p}"><img src="img/{im}.webp" alt="{alt}" loading="lazy"></div>' for i, (im, n, h, p, alt) in enumerate(chs))
    nv = "".join(f'<span{" class=on" if not i else ""}>{n}</span>' for i, (_, n, _, _, _) in enumerate(chs))
    return f"""<section class="story" style="--n:{len(chs)}"><div class="pin">{c}
<div class="nav" aria-hidden="true">{nv}</div>
<div class="tx"><span class="lab">{lab}</span><div class="sw"><span class="k">01</span><h2>{chs[0][2]}</h2><p>{chs[0][3]}</p></div></div></div></section>"""

def media(im, alt):
    if im.startswith("vid:"):
        _, v, p = im.split(":"); return f'<video src="media/{v}.mp4" poster="img/{p}.webp" muted loop playsinline preload="metadata" data-auto aria-label="{alt}"></video>'
    return f'<img src="img/{im}.webp" alt="{alt}" loading="lazy">'

def hrun(lab, h, items, link=("services.html", "All services")):
    p = "".join(f'<a class="pnl" href="{hr}">{media(im, alt)}<span class="n">{i+1:02d}</span><div class="c"><small>{sm}</small><h3>{tt}</h3><p>{d}</p></div></a>' for i, (c, hr, im, sm, tt, d, alt) in enumerate(items))
    return f'<section class="hs"><div class="pin"><div class="hd2"><div><span class="lab">{lab}</span><h2>{h}</h2></div><a class="tl" href="{link[0]}">{link[1]}</a></div><div class="rail">{p}</div><div class="prog"><i></i></div></div></section>'

STONES = [("in-marble", "st-marble", "White Marble Chips", "Bright, clean and architectural. Reads crisp against stucco and dark borders."),
          ("in-river", "st-river", "River Rock", "Smooth, rounded stone in warm natural tones. Sheds water and keeps its look for years."),
          ("in-rainbow", "st-rainbow", "Rainbow River Rock", "Multi-tone pebble with warmth. Softens beds around palms and pool cages."),
          ("in-saltpepper", "st-saltpepper", "Salt &amp; Pepper Granite", "Speckled black-and-white crushed granite. High contrast and modern."),
          ("in-57", "st-57", "#57 Stone", "Angular gray stone for paths, drives, drainage and pads."),
          ("in-shell", "st-shell", "Shell", "Classic Florida white shell for bright paths and side yards."),
          ("real-slate", "st-slate", "Black Slate", "Dark, flat-chipped slate. Dramatic against white stucco."),
          ("in-lava", "st-lava", "Lava Rock", "Lightweight volcanic rock in deep red-brown.")]
def picker(lab="Decorative stone", h="Choose <span class='s'>your stone.</span>", cta=("materials.html#estimate", "Price this stone")):
    ii = "".join(f'<img class="i" src="img/{a}.webp" alt="{n} installed" loading="lazy">' for a, s, n, d in STONES)
    cc = "".join(f'<img src="img/{s}.webp" alt="{n} close-up" loading="lazy">' for a, s, n, d in STONES)
    li = "".join(f'<li><button type="button" data-d="{d}" data-m="{n.replace("&amp;", "&")}" aria-pressed="{str(not i).lower()}"><small>{i+1:02d}</small>{n}</button></li>' for i, (a, s, n, d) in enumerate(STONES))
    return f"""<section class="pick"><div class="st">{ii}<div class="cl">{cc}</div></div>
<div class="ls"><span class="lab" data-r>{lab}</span><h2 data-r="2" style="font-size:clamp(32px,3.6vw,62px)">{h}</h2><ol>{li}</ol><p class="ds"></p><div class="bar2"><i></i></div>
<div class="cta2" style="margin-top:30px"><a class="btn f go2" href="{cta[0]}">{cta[1]} {ARROW}</a><a class="btn" href="hardscapes.html">Rock bed installs</a></div></div></section>"""

def estimate_doc():
    ph = [("01 Clear", "Brush and overgrowth cleared from the drive and pad footprint, debris hauled off."), ("02 Base", "Road base delivered and placed in lifts, compacted to carry the load."),
          ("03 Build", "Driveway shaped and compacted to depth. Gravel shed pad framed in timber, leveled and compacted."), ("04 Finish", "#57 top stone spread, edges cleaned up, site left swept.")]
    rows = [("Materials", "Road base for strength, #57 crushed stone for the finish layer, pressure-treated timber for the pad frame."),
            ("Quantities", "Tonnage figured from length, width and depth for each area, confirmed before the first load so the number doesn't drift on you."),
            ("Schedule", "Material delivered on day one. Clearing, base and finish scheduled back to back."),
            ("Payment", "Cash, cashier's check or Zelle. No personal checks."),
            ("Site requirements", "Clear access for delivery trucks and equipment. Drive path and pad corners marked."),
            ("Not included", "Survey, the shed itself, the shed permit (handled by the owner or shed company) and utilities, unless listed on your estimate.")]
    p = "".join(f"<div><b>{a}</b><span>{c}</span></div>" for a, c in ph)
    r = "".join(f"<tr><td>{a}</td><td>{c}</td></tr>" for a, c in rows)
    bd = "border-color:rgba(20,26,33,.14)"
    items = [("01", "Phased scope", "The job broken into the order it actually happens."), ("02", "Material spec", "What stone or fill, where it goes and why."),
             ("03", "Quantity logic", "How the tonnage was figured, so it holds up."), ("04", "Terms in writing", "Schedule, payment, site needs and exclusions.")]
    why = "".join(f'<li style="{bd}{";border-bottom:1px solid rgba(20,26,33,.14)" if k == "04" else ""}"><i>{k}</i><div><b>{t}</b><span style="color:#5c5649">{d}</span></div></li>' for k, t, d in items)
    return f"""<section class="bone"><div class="w ed" style="align-items:start">
  <div style="grid-column:1/6" data-r="l"><span class="lab">The estimate</span><h2 style="font-size:clamp(30px,3.6vw,60px)">You'll know exactly <span class="s">what you're buying.</span></h2>
    <p class="lede" style="margin-top:26px">No one-line "pad, $X" quotes. Every Blue Turtle estimate spells out what gets done, in what order, with what material, on what schedule, and when you pay.</p>
    <ul class="why" style="margin-top:30px">{why}</ul></div>
  <div style="grid-column:7/13" data-r="r"><div class="doc">
    <div class="dh"><img src="img/mark.png" alt="Blue Turtle Landworks"><div>Sample estimate<br>Gravel driveway &amp; shed pad</div></div>
    <h4>Scope, in sequence</h4><div class="ph2">{p}</div>
    <h4>Details</h4><table>{r}</table>
    <p class="ft2">Illustrative example. Every estimate is written for your property and signed before work is scheduled.</p></div></div>
</div></section>"""

def seq(lab, h, steps):
    s = "".join(f"<div><b>{i+1:02d}</b><h3>{a}</h3><p>{c}</p></div>" for i, (a, c) in enumerate(steps))
    return f'<section><div class="w"><div class="sp"><div data-r="l"><span class="lab">{lab}</span><h2>{h}</h2></div></div><div class="seq" data-r>{s}</div></div></section>'

def tiles(items):
    t = "".join(f'<a class="tile {c}" href="{h}">{media(im, alt)}<span class="go" aria-hidden="true"></span><div class="c"><small>{sm}</small><h3>{tt}</h3><p>{p}</p></div></a>' for c, h, im, sm, tt, p, alt in items)
    return f'<div class="tiles">{t}</div>'

def band(media, lab, h, p, tag=None, cta=True, video=False, poster=None):
    m = f'<video src="media/{media}.mp4" poster="img/{poster}.webp" muted loop playsinline preload="metadata" data-auto aria-hidden="true"></video>' if video else f'<img src="img/{media}.webp" alt="" loading="lazy">'
    tg = f'<span class="tag">{tag}</span>' if tag else ""
    c = f'<div class="cta2" data-r="3" style="margin-top:34px"><a class="btn f" href="contact.html">Request an estimate {ARROW}</a></div>' if cta else ""
    return f'<section class="band">{m}{tg}<div class="w"><span class="lab" data-r>{lab}</span><h2 data-r="2" style="max-width:16ch">{h}</h2><p class="lede" data-r="2" style="margin-top:24px">{p}</p>{c}</div></section>'

def gallery(lab, h, items):
    f = "".join(f'<figure class="{k}">' + (f'<video src="media/{s}.mp4" poster="img/{s2}.webp" muted loop playsinline preload="metadata" data-auto></video>' if k.startswith("v ") or k == "vv" else f'<img src="img/{s}.webp" alt="{c}" loading="lazy">') + f'<figcaption>{c}</figcaption></figure>' for k, s, s2, c in items)
    return f"""<section style="padding-bottom:clamp(80px,10vw,150px)"><div class="w sp" style="margin-bottom:clamp(36px,4vw,60px)"><div data-r><span class="lab">{lab}</span><h2>{h}</h2></div>
<div class="hgc" data-r="2"><button class="p" type="button" aria-label="Previous">&larr;</button><button class="n" type="button" aria-label="Next">&rarr;</button></div></div>
<div class="hg"><div class="tr">{f}</div></div></section>"""

def g(s, cap, k="h"):
    return (k, s, None, cap)

def chap(num, im, h, p, items, rev=False, cta="Request an estimate", href="contact.html", alt=""):
    li = "".join(f"<li>{i}</li>" for i in items)
    return f"""<section class="chap{' rv' if rev else ''}"><div class="im"><img class="kb" src="img/{im}.webp" alt="{alt or re.sub('<[^>]+>','',h).replace('&amp;','and')}" loading="lazy"></div>
<div class="tx" data-r="{'l' if rev else 'r'}"><span class="num">{num}</span><h2 style="font-size:clamp(30px,3.4vw,58px)">{h}</h2><p class="lede" style="margin-top:24px">{p}</p>{f'<ul>{li}</ul>' if items else ''}
<div class="cta2" style="margin-top:{'0' if items else '30px'}"><a class="btn" href="{href}">{cta} {ARROW}</a></div></div></section>"""

def fsv(v, alt):
    return f'<section class="fsv" aria-label="{alt}"><video src="media/{v}.mp4" poster="img/{v}.webp" muted loop playsinline preload="metadata" data-auto aria-label="{alt}"></video><span class="tag3">Process shown in 3D</span></section>'

def cine(scenes, lab, note):
    """Full-screen, scroll-driven showcase: one pinned stage, the camera tilts and pushes through each photo."""
    sc = "".join(f'<figure class="cs{" on" if not i else ""}" data-pos="{pos.split()[0]}" data-to="{pos.split()[1]}"><img src="img/{im}.webp" srcset="img/{im}-sm.webp 1125w, img/{im}.webp 1932w" sizes="(max-width:767px) 130vh, 100vw" alt="{alt}" loading="{"eager" if not i else "lazy"}"><figcaption><span class="no">{i+1:02d} / {len(scenes):02d}</span><h2>{h}</h2><p>{p}</p></figcaption></figure>' for i, (im, pos, h, p, alt) in enumerate(scenes))
    return f'<section class="cine" style="--n:{len(scenes)}" aria-label="{lab}"><div class="stage">{sc}<h1 class="lab">{lab}</h1><span class="by">{note}</span><i class="pg" aria-hidden="true"></i></div></section>'

def faq_block(items):
    return f"""<section class="ln"><div class="w ed" style="align-items:start"><div style="grid-column:1/5" data-r><span class="lab">Questions</span><h2 style="font-size:clamp(30px,3.6vw,60px)">Good <span class="s">to know.</span></h2></div><div class="fq" style="grid-column:6/13" data-r="2">{faq(items)}</div></div></section>"""

def service_schema(name, desc, path):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": name, "description": desc, "url": f"{SITE}/{path}", "provider": {"@type": "HomeAndConstructionBusiness", "name": "Blue Turtle Landworks", "telephone": "+1-941-370-3998", "url": SITE + "/"}, "areaServed": [{"@type": "City", "name": a + ", FL"} for a in AREAS]}) + "</script>"

DRIVE_LINKS = [("gravel-driveways.html", "Gravel driveways", "New installs, base to top stone."), ("driveway-repair.html", "Driveway repair", "Ruts, potholes and washouts regraded."), ("skid-steer.html", "Skid steer work", "Grading, spreading and clearing."), ("boulders-riprap.html", "Boulders &amp; riprap", "Delivered and set in place."), ("pavers.html", "Pavers", "Driveways, patios and pool decks.")]
def related(path, lab="More services"):
    a = "".join(f'<a href="{h}"><b>{t}</b><span>{d}</span></a>' for h, t, d in DRIVE_LINKS if h != path)
    return f'<section><div class="w"><span class="lab" data-r>{lab}</span><div class="svl" data-r="2">{a}</div></div></section>'

def facts(items):
    return '<div class="facts" data-r>' + "".join(f"<div><b>{a}</b><small>{b}</small></div>" for a, b in items) + "</div>"

def cities():
    return f'<section><div class="w"><span class="lab" data-r>Service area</span><div class="cities" data-r="2">{"".join(f"<span>{a}</span>" for a in AREAS)}</div><p class="mute" data-r="3" style="margin-top:40px">Based in North Port. Working the length of Southwest Florida, from Fort Myers to Bradenton.</p></div></section>'

def close(img="hero-sunrise", h="Let's get your project <span class='s'>moving.</span>",
          p="Tell us what you're building. You'll have a clear estimate before anything is loaded."):
    return f"""<section class="close"><div class="bg"><img src="img/{img}.webp" alt="" loading="lazy"></div><div class="w">
<span class="lab" data-r>Start a project</span><h2 data-r="2" style="max-width:13ch;font-size:clamp(38px,6vw,104px)">{h}</h2><p class="lede" data-r="2" style="margin-top:30px">{p}</p>
<div class="cta2" data-r="3" style="margin-top:40px"><a class="btn f" href="contact.html">Request an estimate {ARROW}</a><a class="btn" href="{SMS}" data-track="close_text">Text a photo</a></div>
<a class="big" href="{TELH}" data-track="close_big_call" data-r="3">{TEL}</a></div></section>"""

SVC_TILES = [
    ("t7", "materials.html", "vid:drive:real-drive-poster", "Material delivery", "Stone, fill <span class='s'>&amp;</span> base", "#57, road base, millings, sand, fill and decorative stone, dropped on a tarp exactly where you point.", "Blue Turtle dump trailer dropping gravel on a driveway"),
    ("t5", "land-clearing.html", "skid-level", "Land clearing &amp; fill", "Clearing <span class='s'>&amp;</span> fill", "Lots cleared, brush mulched and fill dirt delivered by the ton.", "Skid steer leveling fill"),
    ("t5", "pavers.html", "pv-drive", "Pavers", "Paver <span class='s'>installations</span>", "Driveways, patios, pool decks and walkways, installed and sealed.", "Paver driveway at a luxury home"),
    ("t7", "driveways.html", "hero-aerial", "Driveways", "Gravel <span class='s'>&amp;</span> paver drives", "From a quarter-mile rural entry to a front drive that finishes the house.", "Aerial view of a new gravel driveway"),
    ("t4", "hardscapes.html", "marble-modern", "Hardscapes", "Rock beds <span class='s'>&amp;</span> pads", "Stone bed installs, shed pads, fire pits.", "White marble chip beds at a modern home"),
    ("t4", "junk-removal.html", "debris-trailer", "Debris hauling", "Property <span class='s'>debris</span>", "Yard debris, cleanouts and hauling, gone in a trip.", "Dump trailer loaded with debris"),
    ("t4", "lawn-care.html", "real-lawn", "Lawn care", "Lawn <span class='s'>care</span>", "Mowing, edging, trimming and blow-off on a set schedule.", "Commercial zero-turn mower on a freshly cut lawn"),
]
MQ = ["Land clearing", "<i>&middot;</i>", "Fill dirt", "<i>&middot;</i>", "Material delivery", "<i>&middot;</i>", "Pavers", "<i>&middot;</i>", "Driveways", "<i>&middot;</i>", "Hardscapes", "<i>&middot;</i>", "Hauling", "<i>&middot;</i>"]

# ------------------------------------------------------------------ HOME
home = hero([("hero-sunrise", "Southwest Florida", "Truck and dump trailer on a country road at sunrise"),
             ("skid-spread", "Fill dirt", "Track loader spreading fill on a cleared lot"),
             ("hero-aerial", "Driveways", "Aerial view of a new gravel driveway and building pad"),
             ("pv-drive", "Pavers", "Paver driveway at a luxury home"),
             ("vid:v-slate:real-slate", "Material delivery", "Blue Turtle trailer dumping slate on a tarp"),
             ("land-clearing", "Land clearing", "Forestry mulcher clearing palmetto")],
            "Blue Turtle Landworks &nbsp;·&nbsp; Southwest Florida", "The material behind every project.<br><span class='s'>Delivered by a name you trust.</span>",
            "Material delivery, land clearing, pavers and driveways throughout Southwest Florida.",
            f'<a class="btn f" href="materials.html">Order material {ARROW}</a><a class="btn" href="services.html">Explore our services</a>')
home += marquee(MQ)
home += f"""<section id="delivery" style="padding-bottom:clamp(50px,6vw,90px)"><div class="w ed" style="align-items:end"><div style="grid-column:1/8" data-r="l"><span class="lab">Material delivery</span><h2>Stone, fill <span class="s">&amp; base,</span> delivered.</h2></div>
<div style="grid-column:8/13" data-r="r"><p class="lede">#57, road base, millings, fill dirt, sand, decorative stone and mulch, tarped and dropped exactly where you point. Pick your material, size the order and send it over.</p>
<div class="cta2" style="margin-top:26px"><a class="btn f" href="materials.html">Order material {ARROW}</a><a class="btn" href="#calculator">Calculator</a></div></div></div></section>"""
home += band("v-pile", "Actual footage", "Tarp down. <span class='s'>Then the drop.</span>", "Every load lands on a tarp, exactly where you asked for it.", tag="Real job", video=True, poster="real-pile")
home += f"""<section class="band drop"><video class="vw" src="media/v-drop-wide.mp4" poster="img/real-drop-wide.webp" muted loop playsinline preload="metadata" data-auto aria-label="Blue Turtle dump trailer dropping a full load of stone"></video><video class="vt" src="media/v-drop-tall.mp4" poster="img/real-drop-tall.webp" muted loop playsinline preload="metadata" data-auto aria-hidden="true"></video><span class="tag">Latest drop</span><div class="w"><span class="lab" data-r>Straight off the trailer</span><h2 data-r="2" style="max-width:16ch">Watch it <span class='s'>drop.</span></h2><p class="lede" data-r="2" style="margin-top:24px">A full load of stone, tipped right where the customer pointed. One flat price for the whole order.</p><div class="cta2" data-r="3" style="margin-top:34px"><a class="btn f" href="materials.html">Order material {ARROW}</a><a class="btn" href="tel:+19413703998" data-track="drop_call">941-370-3998</a></div></div></section>"""
home += picker()
home += CALC
home += f"""<section class="band"><img src="img/pv-drive.webp" alt="" loading="lazy"><div class="w"><span class="lab" data-r>Pavers</span><h2 data-r="2" style="max-width:16ch">Laid tight. <span class='s'>Sealed to last.</span></h2>
<p class="lede" data-r="2" style="margin-top:24px">Paver driveways, patios, pool decks and walkways, installed and sealed over a properly built base.</p>
<div class="cta2" data-r="3" style="margin-top:34px"><a class="btn f" href="pavers.html">See paver work {ARROW}</a><a class="btn" href="contact.html?service=Pavers">Paver estimate</a></div></div></section>"""
home += f"<section style='padding:4px 0 0'>{tiles([('t4', 'pavers.html', 'pavers', 'Pavers', 'Pool decks', 'Travertine-tone decks that stay cool underfoot.', 'Sealed paver pool deck'), ('t4', 'pavers.html', 'pv-patio', 'Pavers', 'Patios', 'Outdoor rooms finished to the standard of the house.', 'Paver patio'), ('t4', 'pavers.html', 'pv-walk', 'Pavers', 'Walkways <span class=\'s\'>&amp;</span> borders', 'Entry walks and borders that tie it together.', 'Paver walkway')])}</section>"
home += statement("The company", "Southwest Florida is built on stone, fill and level ground. [[stone-macro-sm]] We deliver all three, and the crew to put them to work: _lots~cleared,_ _fill~delivered,_ _drives~laid,_ [[pv-drive]] _pavers~set_ and sealed.", ("about.html", "The company"))
home += story([("land-clearing", "Clear", "Raw land, <span class='s'>opened up.</span>", "Palmetto, brush and overgrowth cleared to the ground so the lot can be surveyed, filled and built.", "Forestry mulcher clearing brush"),
               ("skid-spread", "Fill", "Fill by the load. <span class='s'>Staged to build.</span>", "Fill delivered by the load and staged for licensed operators, whose tracked machines leave a clean, compacted surface.", "Track loader grading fill"),
               ("hero-delivery", "Deliver", "Any size <span class='s'>order.</span>", "From a few yards for a front bed to hundreds of tons for a new homesite, tarped and dropped exactly where the crew needs it.", "Truck and trailer backing in with #57 stone"),
               ("hero-aerial", "Build", "Drives and pads, <span class='s'>dead level.</span>", "Private driveways, parking pads and shed pads shaped, compacted and ready for what goes on top.", "Aerial view of a building pad"),
               ("pavers", "Finish", "The part <span class='s'>everyone sees.</span>", "Pavers, decorative stone and clean borders that make the property look finished.", "Sealed paver patio")], "From raw land to finished property")
home += hrun("Services", "What we <span class='s'>build.</span>", SVC_TILES)
home += gallery("The work", "Pads, drives <span class='s'>&amp; drops.</span>", [g("skid-bucket", "A loader carrying fill across the lot"), g("real-night-v", "After-hours delivery", "v"), g("skid-57", "#57 stone, bucketed to a low spot"), g("stockpiles", "Sourced from local supply yards", "v"), g("commercial-delivery", "Job-site delivery", "v"), g("road-base-rural", "Rural drive"), g("stone-macro", "#57 stone", "s"), g("gravel-drive", "Gravel driveway"), g("shed-pad", "Shed pad", "v"), g("fire-pit", "Fire pit", "v"), g("crimson-stone", "Crimson stone", "v"), g("cleared-lot", "Cleared lot")])
home += f'<section style="padding-top:0"><div class="w">{facts([("Any size", "A few yards for a front bed to hundreds of tons for a new homesite, priced as one delivery."), ("9", "Cities served across Southwest Florida, from Fort Myers to Bradenton."), ("1 call", "From the first quote to the final drop, you deal with the owner."), ("Same day", "Estimates for most delivery requests sent with a photo.")])}</div></section>'
home += estimate_doc()
home += f"""<section class="bone"><div class="w">
  <div class="sp"><div data-r><span class="lab">Our work</span><h2>Real jobs. <span class="s">Real drops.</span></h2></div>
    <p data-r="2" style="max-width:28em;margin:0">Shot on site by our team: deliveries, drops and finished installs.</p></div>
  <div class="ed" style="align-items:stretch">
    <figure class="fig" style="grid-column:1/8;min-height:460px"><video src="media/v-slate.mp4" poster="img/real-slate.webp" muted loop playsinline preload="metadata" data-auto aria-label="Black slate dumped onto a tarp"></video><figcaption>Delivery &nbsp;·&nbsp; Black slate, tarp down</figcaption></figure>
    <div style="grid-column:8/13;display:grid;gap:clamp(20px,3vw,48px)">{fig('real-truck-drop', 'Blue Turtle truck and trailer dropping gravel on a tarp', ratio='4/3', cap='Delivery &nbsp;·&nbsp; #57 stone')}{fig('real-river-front', 'Finished river rock installation', ratio='4/3', cap='Install &nbsp;·&nbsp; River rock')}</div>
    <figure class="fig" style="grid-column:1/13;aspect-ratio:21/9"><img src="img/real-night-wide.webp" alt="Blue Turtle truck and dump trailer lit up at night" loading="lazy"><figcaption>Delivery &nbsp;·&nbsp; After hours</figcaption></figure>
  </div>
  <div style="margin-top:60px" data-r><a class="btn" href="work.html">View our work {ARROW}</a></div>
</div></section>"""
home += f"""<section><div class="w">
  <div class="ed" style="margin-bottom:clamp(60px,8vw,120px)"><div style="grid-column:1/10" data-r><span class="lab">Why Blue Turtle</span><h2>The right materials. The right people. <span class="s">The right result.</span></h2></div></div>
  <div class="pr" data-r>
    <div><h3>Tarps before stone</h3><p>Every driveway drop lands on a tarp. Your concrete stays clean.</p></div>
    <div><h3>Quoted before we load</h3><p>You approve the number first. No line items you didn't see coming.</p></div>
    <div><h3>Sized to the job</h3><p>A few yards or a few hundred tons, delivered on a schedule you can plan around.</p></div>
    <div><h3>Drop windows you can plan on</h3><p>Builders get a time they can schedule a crew around.</p></div>
    <div><h3>The owner answers</h3><p>One number, the person responsible for your job.</p></div>
    <div><h3>Homes to job sites</h3><p>Front-yard rock beds to multi-load building pads.</p></div>
  </div></div></section>"""
home += cities() + close()
page("index.html", "Blue Turtle Landworks | Material Delivery, Land Clearing, Pavers & Driveways, Southwest Florida",
     "Land clearing, fill dirt, pad material, gravel and paver driveways, pavers, and #57 stone, fill dirt and decorative stone delivery across Southwest Florida. Based in North Port. 941-370-3998.", home)

# ------------------------------------------------------------------ SERVICES
steps = [("Request", "Call, text a photo or send the estimate form."), ("Estimate", "A clear number before anything is loaded or started."),
         ("Schedule", "A date and drop window that fit your project."), ("Deliver &amp; build", "Placed where you want it, or built and finished.")]
services = hero([("hero-aerial", "Services", "Aerial view of a new gravel driveway")], "Services", "Everything from <span class='s'>the ground up.</span>",
                "Seven disciplines, one company, one phone number.", full=False)
services += f"<section style='padding:4px 0'>{tiles([(('t6' if i < 2 else c), *rest) for i, (c, *rest) in enumerate(SVC_TILES)])}</section>"
services += f"""<section class="bone"><div class="w"><div class="sp"><div data-r><span class="lab">How it works</span><h2>Four steps. <span class="s">No guesswork.</span></h2></div></div>
<div class="facts" style="border-color:rgba(20,26,33,.14)" data-r>{''.join(f'<div style="border-color:rgba(20,26,33,.14)"><span class="lab" style="margin-bottom:16px">Step {i+1}</span><b style="font-size:clamp(26px,2.6vw,44px)">{h}</b><small style="color:#5c5649">{p}</small></div>' for i, (h, p) in enumerate(steps))}</div></div></section>"""
services += related("", "Popular jobs")
services += close("hero-aerial")
page("services.html", "Services | Material Delivery, Land Clearing, Pavers & Driveways | Blue Turtle Landworks",
     "Material delivery, site work materials, pavers, gravel and paver driveways, rock beds and hardscapes, debris hauling and lawn care across Southwest Florida.", services)

# ------------------------------------------------------------------ MATERIALS
agg = [("m-57", "#57 Stone", "Driveways, drainage, pads and base"), ("road-base-rural-sm", "Road Base", "Compacts hard for drives and pads"),
       ("stockpiles-sm", "Millings", "Recycled asphalt for durable drives"), ("m-sand", "Sand", "Fill, leveling and paver base"), ("m-dirt", "Fill Dirt", "Pads, low spots and backfill")]
lnd = [("st-marble", "White Marble Chips", "Bright, clean and architectural"), ("st-river", "River Rock", "Smooth, natural warm tones"),
       ("st-rainbow", "Rainbow River Rock", "Mixed multi-tone stone"), ("st-saltpepper", "Salt &amp; Pepper Granite", "Speckled black and white"),
       ("st-tahitian", "Tahitian Granite", "Pink and gray crushed granite"), ("st-slate", "Black Slate", "Dark, flat-chipped slate"),
       ("st-lava", "Lava Rock", "Lightweight, deep red-brown"), ("crimson-stone-sm", "Crimson Stone", "Rich red accent stone"),
       ("st-shell", "Shell", "Classic Florida white"), ("m-mulch", "Mulch", "Several varieties available")]
mfaq = [("How much material do I need?", "Use the calculator on this page for a planning number, then send it with your request. We confirm the exact quantity with your estimate."),
        ("Ton or yard?", "Aggregates such as #57 stone, road base, millings, sand and fill dirt are sold by the ton. Decorative stone and mulch are sold by the yard."),
        ("How big an order can you handle?", "Any size, from a few yards for a single bed to hundreds of tons for a new homesite. Large orders are scheduled around your project and priced as one delivery."),
        ("Can you spread or install it?", "Yes. Choose delivery only, or delivered and installed, with fabric under stone where it belongs."),
        ("Where can you drop it?", "Driveway, side yard or beside the work area. On driveways a tarp goes down first."),
        ("Do you deliver to job sites?", "Yes. Builders, contractors and commercial sites, including repeat deliveries scheduled around the project."),
        ("What areas do you deliver to?", "Southwest Florida, from Fort Myers to Bradenton, based out of North Port.")]
mat = hero([("vid:v-slate:real-slate", "Material delivery", "Blue Turtle trailer dumping slate on a tarp"), ("stockpiles", "Sourced locally", "Stockpiles of stone, base, millings and sand"),
            ("real-night-hero", "Any hour", "Blue Turtle truck and dump trailer lit up at night")], "Material delivery",
           "Gravel, stone <span class='s'>&amp; fill dirt delivery.</span>", "Aggregates by the ton, decorative stone and mulch by the yard. Tarped, dropped and placed where you point.", full=False)
mat += marquee(["#57 Stone", "<i>&middot;</i>", "Road Base", "<i>&middot;</i>", "Millings", "<i>&middot;</i>", "Fill Dirt", "<i>&middot;</i>", "Sand", "<i>&middot;</i>", "White Marble", "<i>&middot;</i>", "River Rock", "<i>&middot;</i>", "Lava Rock", "<i>&middot;</i>", "Mulch", "<i>&middot;</i>"])
mat += f"""<section id="showroom"><div class="w">
  <div class="sp"><div data-r><span class="lab">Material showroom</span><h2>Pick your <span class="s">material.</span></h2></div>
    <div class="tabs" role="tablist" data-r="2"><button role="tab" aria-selected="true" data-g="ton">Aggregates · by the ton</button><button role="tab" aria-selected="false" data-g="yd">Stone &amp; mulch · by the yard</button></div></div>
  <div class="shw" data-r><ul class="ml" id="mlist"></ul>
    <div class="stage"><div class="stg" id="stg"></div>
      <div class="sti"><div><span class="lab" id="sgu" style="margin-bottom:10px"></span><h3 class="d" id="sgn" style="font-size:clamp(26px,2.6vw,44px)"></h3><p class="mute" id="sgd" style="margin:12px 0 0"></p></div>
      <a class="btn f" id="sgo" href="#estimate">Get this delivered {ARROW}</a></div></div></div>
</div></section>
<script>window.BT_MATS={json.dumps([{'g': 'ton', 'i': i, 'n': n, 'd': d} for i, n, d in agg] + [{'g': 'yd', 'i': i, 'n': n, 'd': d} for i, n, d in lnd])};</script>"""
mat += band("v-slate", "Actual footage", "Tarp down. <span class='s'>Then the stone.</span>", "Black slate dropped on a protected driveway. Every delivery, every time.", tag="Real job", video=True, poster="real-slate")
mat += f"""<section><div class="w ed" style="align-items:center">
  <div style="grid-column:1/6" data-r><span class="lab">Ordering</span><h2 style="font-size:clamp(30px,3.6vw,60px)">Text it. <span class="s">We haul it.</span></h2>
    <div class="pr" style="grid-template-columns:1fr;margin-top:36px">
      <div><h3>01 &nbsp; Send the details</h3><p>Material, rough quantity and address. A photo of the drop spot helps.</p></div>
      <div style="padding-left:0;border-left:0"><h3>02 &nbsp; Approve the estimate</h3><p>A clear number before anything is loaded.</p></div>
      <div style="padding-left:0;border-left:0"><h3>03 &nbsp; Loaded and dropped</h3><p>Loaded at the yard, placed exactly where you asked.</p></div></div>
    <div class="cta2" style="margin-top:34px"><a class="btn" href="{SMS}" data-track="mat_text">Text a photo</a></div></div>
  <figure class="fig" style="grid-column:7/13;aspect-ratio:3/4"><video src="media/v-load.mp4" poster="img/real-load.webp" muted loop playsinline preload="metadata" data-auto aria-label="Trailer being loaded at the yard"></video><figcaption>Actual job &nbsp;·&nbsp; Loading at the yard</figcaption></figure>
</div></section>"""
mat += chap("For builders", "commercial-delivery", "Job-site delivery, <span class='s'>on schedule.</span>", "Contractors and property managers get repeat drops and windows a crew can plan around, sized to the job, from a single load to a full fill order.", ["Repeat deliveries", "Drop windows", "Multi-load orders", "Base, fill and stone"])
mat += picker("Installed", "See it <span class='s'>in a bed.</span>", ("#estimate", "Price this stone"))
mat += CALC
mat += gallery("Stone &amp; texture", "In the <span class='s'>details.</span>", [g("stone-macro", "#57 stone", "v"), g("marble-yard", "White marble"), g("rainbow-rock", "Rainbow river rock", "v"), g("crimson-stone", "Crimson &amp; lava", "v"), g("mulch-load", "Mulch", "v"), g("stockpiles", "Sourced from local supply yards", "v")])
mat += form_section("Request a quote", "Tell us <span class='s'>what you need.</span>", "Material, quantity and location are enough to start. A photo of the drop spot helps.", "Material delivery")
mat += f"""<section class="ln"><div class="w ed" style="align-items:start"><div style="grid-column:1/5" data-r><span class="lab">Questions</span><h2 style="font-size:clamp(30px,3.6vw,60px)">Good <span class="s">to know.</span></h2></div>
  <div class="fq" style="grid-column:6/13" data-r="2">{faq(mfaq)}</div></div></section>"""
page("materials.html", "Gravel, #57 Stone, Fill Dirt & Decorative Stone Delivery | North Port & SWFL | Blue Turtle Landworks",
     "#57 stone, road base, millings, sand, fill dirt, white marble chips, river rock, lava rock and mulch delivered across North Port, Venice and Southwest Florida. Delivery and installation available.", mat, extra_head=faq_schema(mfaq), form=True)

# ------------------------------------------------------------------ LAND CLEARING & FILL
sfaq = [("What does land clearing include?", "Palmetto, brush and overgrowth cleared from the lot or work area, then mulched in place or loaded and hauled off the property."),
        ("Do you mulch it or haul it?", "Either. Brush can be mulched in place for a clean, natural finish, or hauled off entirely. We'll recommend what suits the lot."),
        ("Do you deliver fill dirt?", "Yes. Fill dirt and sand by the ton, from a few yards for low spots to multi-load orders for a new homesite, scheduled around your project."),
        ("Do you build pads?", "We build gravel, crushed concrete, shell and dirt shed pads, plus private driveways and parking pads within your property lines. House pads, commercial work and new-lot grading are referred to licensed, insured operators in our network, and we supply the fill and stone.")]
site = hero([("land-clearing", "Land clearing", "Forestry mulcher clearing palmetto and brush"), ("cleared-lot", "Cleared lot", "Freshly cleared Florida lot"), ("skid-spread", "Fill dirt", "Track loader spreading fill on a lot")],
            "Land clearing &amp; fill", "Land clearing <span class='s'>&amp; fill dirt.</span>", "Land clearing, brush mulching, yard leveling and fill dirt delivery for homesites and acreage across Southwest Florida.", full=False)
site += statement("Land clearing", "Palmetto, brush and overgrowth, _cleared_ to the ground. Mulched in place or _hauled~off,_ with fill delivered by the ton when the lot needs it.")
site += seq("How a clearing job runs", "In the order <span class='s'>it happens.</span>", [
    ("Walk &amp; mark", "We walk the property and mark what's cleared, what stays and where access runs."),
    ("Clear", "Palmetto, brush and overgrowth taken down to the ground."),
    ("Mulch or haul", "Debris mulched in place for a natural finish, or loaded and hauled off."),
    ("Fill", "Fill dirt or sand delivered by the ton where low spots need it."),
    ("Clean finish", "Site raked out and left clean, ready for the next step.")])
site += chap("01", "land-clearing", "Land <span class='s'>clearing</span>", "Palmetto, brush and overgrowth cleared so the lot can be surveyed, filled and built, with the debris mulched in place or hauled off.", ["Lot clearing", "Brush mulching", "Overgrowth removal", "Access paths"], href="contact.html?service=Land%20clearing")
site += chap("02", "cleared-lot", "Brush <span class='s'>mulching</span>", "Brush ground down and spread across the lot as a clean, natural layer that holds the soil and keeps weeds down.", ["Mulched in place", "Natural finish", "Erosion control"], rev=True, href="contact.html?service=Land%20clearing")
site += band("skid-spread", "Fill dirt", "Fill by the load. <span class='s'>Any size order.</span>", "Fill dirt and sand delivered by the ton, from a few yards to hundreds of tons.", cta=False)
site += chap("03", "skid-level", "Yard leveling <span class='s'>&amp; fill</span>", "Low spots filled and the yard brought back to level, with fill dirt and sand delivered by the ton for anything from a soft corner to a multi-load order.", ["Yard leveling", "Low-spot fill", "Fill dirt by the ton", "Sand"], href="contact.html?service=Land%20clearing", cta="Request an estimate")
site += chap("04", "shed-pad", "Driveways <span class='s'>&amp; pads</span>", "Private driveways, parking pads and shed pads, framed, compacted and built on a properly prepped base.", ["Private driveways", "Parking pads", "Shed pads", "Driveway regrading"], rev=True, href="driveways.html", cta="Driveways")
site += chap("05", "cleanup", "Job-site <span class='s'>cleanup</span>", "Debris and leftover material removed, leaving a clean site for the next phase.", ["Debris removal", "Final cleanup", "Haul-off"], href="junk-removal.html", cta="Debris hauling")
site += gallery("In the field", "Clearing <span class='s'>&amp; fill.</span>", [g("land-clearing", "Brush and palmetto, coming down"), g("cleared-lot", "A lot, opened up"), g("skid-bucket", "A loader carrying fill across the lot"), g("skid-level", "Fresh fill, worked level"), g("skid-57", "#57 stone, bucketed to a low spot"), g("cleanup", "Cleared and swept")])
site += form_section("Clearing estimate", "Tell us about <span class='s'>the property.</span>", "Location, rough acreage, what's being cleared and what stays. Photos help.", "Land clearing")
site += f"""<section class="ln"><div class="w ed" style="align-items:start"><div style="grid-column:1/5" data-r><span class="lab">Questions</span><h2 style="font-size:clamp(30px,3.6vw,60px)">Good <span class="s">to know.</span></h2></div><div class="fq" style="grid-column:6/13" data-r="2">{faq(sfaq)}</div></div></section>"""
page("land-clearing.html", "Land Clearing, Brush Mulching & Fill Dirt | Southwest Florida | Blue Turtle Landworks",
     "Land clearing, brush mulching, overgrowth removal and fill dirt delivery for homesites and acreage in North Port, Port Charlotte, Venice and Southwest Florida.", site, extra_head=faq_schema(sfaq), form=True)

# ------------------------------------------------------------------ PAVERS
pfaq = [("What paver work do you do?", "Paver driveways, patios, pool decks, walkways, borders and paver pads, plus cleaning and sealing."),
        ("Who will I deal with?", "Blue Turtle. You get one estimate, one schedule and one point of contact for the whole project."),
        ("Do you seal pavers?", "Yes. Sealing protects color and joints and gives a finished look, on new installs or existing pavers."),
        ("Is the base included?", "Yes. Excavation, base stone and compaction are part of every paver estimate. It's what keeps a paver surface level for years.")]
pav = hero([("pv-drive", "Pavers", "Paver driveway at a luxury home"), ("pavers", "Pool decks &amp; patios", "Sealed paver patio behind a pool home"), ("pv-patio2", "Patios", "Gray paver patio")],
           "Pavers", "Paver installation <span class='s'>&amp; sealing.</span>", "Paver driveways, patios, pool decks and walkways, installed and sealed over a properly built base.", full=False)
pav += fsv("v3d-pavers", "How a paver patio is built, shown in 3D")
pav += chap("", "pg-walk", "See the <span class='s'>real work</span>", "Walkways, a covered lanai, a fire pit and a terrace, all laid by our lead paver installer.", [], href="paver-gallery.html", cta="Open the paver gallery", alt="Paver walkway leading to the front door of a Florida home")
pav += statement("Pavers", "A paver surface lives or dies by what's underneath. Every job starts with a [[m-57]] _compacted~base,_ screeded true, then every paver set tight with a border that _never~drifts._")
pav += seq("How pavers are built", "What's under <span class='s'>the surface.</span>", [
    ("Excavate", "Soil and roots removed to the depth the load requires, driveways deeper than patios."),
    ("Base", "Crushed stone base placed in lifts and compacted. This is the layer that keeps it level for years."),
    ("Screed", "A bedding layer of sand screeded true to the slope water needs to run."),
    ("Lay &amp; border", "Pavers set tight in pattern, cuts made clean, soldier-course border locked in."),
    ("Sand &amp; seal", "Joint sand swept and compacted in, then sealed for color and protection.")])
pav += chap("01", "pv-drive", "Paver <span class='s'>driveways</span>", "The first thing anyone sees. Laid over a compacted aggregate base and finished with a soldier-course border.", ["New driveways", "Driveway extensions", "Gravel-to-paver upgrades", "Borders and aprons"], href="contact.html?service=Pavers")
pav += chap("02", "pavers", "Patios <span class='s'>&amp; pool decks</span>", "Outdoor living space that stays cool underfoot and level for years.", ["Patios", "Pool decks", "Lanai extensions", "Seat walls"], rev=True, href="contact.html?service=Pavers")
pav += band("pv-patio", "Pavers", "Outdoor rooms, <span class='s'>built properly.</span>", "Patios and gathering spaces finished to the standard of the house.", cta=False)
pav += chap("03", "pv-walk", "Walkways <span class='s'>&amp; borders</span>", "Entry walks, garden paths and borders that tie the property together.", ["Front walks", "Garden paths", "Bed borders"], href="contact.html?service=Pavers")
pav += chap("04", "pv-patio2", "Cleaning <span class='s'>&amp; sealing</span>", "Restores color, locks the joint sand and protects the surface from Florida sun and rain.", ["New install sealing", "Existing paver restoration", "Joint sand"], rev=True, href="contact.html?service=Pavers")
pav += gallery("Paver work", "Finished <span class='s'>surfaces.</span>", [g("pv-drive", "Driveway"), g("pavers", "Pool deck"), g("pv-patio", "Patio"), g("pv-walk", "Walkway", "v"), g("pv-red", "Border detail", "v"), g("pv-patio2", "Patio")])
pav += form_section("Paver estimate", "Plan your <span class='s'>paver project.</span>", "Rough square footage, the area and a photo or two. We'll recommend pavers, base and border.", "Pavers")
pav += f"""<section class="ln"><div class="w ed" style="align-items:start"><div style="grid-column:1/5" data-r><span class="lab">Questions</span><h2 style="font-size:clamp(30px,3.6vw,60px)">Good <span class="s">to know.</span></h2></div><div class="fq" style="grid-column:6/13" data-r="2">{faq(pfaq)}</div></div></section>"""
# every photo on this page fills the screen, words on top
pav = pav.replace('class="chap', 'class="chap fu').replace('class="band"', 'class="band fu"').replace('hero ph-hero"', 'hero ph-hero fu"')
pav = pav.replace('<section style="padding-bottom:clamp(80px,10vw,150px)">', '<section class="hgfu">')
page("pavers.html", "Paver Driveways, Patios & Pool Decks | Paver Sealing | Southwest Florida | Blue Turtle Landworks",
     "Paver driveways, patios, pool decks and walkways installed and sealed in North Port, Venice, Port Charlotte and across Southwest Florida.", pav, extra_head=faq_schema(pfaq), form=True)

# ------------------------------------------------------------------ DRIVEWAYS
opts = [("#57 stone", "Clean, crisp and drains fast. The classic Florida gravel drive."), ("Road base", "Compacts nearly as hard as pavement. Built for daily traffic."),
        ("Millings", "Recycled asphalt that binds and darkens over time. Low dust, low cost."), ("Pavers", "The finished, permanent option that adds value to the home.")]
drv = hero([("hero-aerial", "Driveways", "Aerial view of a new gravel driveway"), ("road-base-rural", "Rural entries", "New road base driveway through pasture"), ("gravel-drive", "Gravel drives", "Freshly installed gravel driveway")],
           "Driveways", "Gravel, shell <span class='s'>&amp; paver driveways.</span>", "Private dirt, gravel, shell, road base and paver driveways and parking pads, from front drives to long rural entries.", full=False)
drv += f"""<section><div class="w"><div class="sp"><div data-r><span class="lab">Choose your surface</span><h2>Four ways <span class="s">to build it.</span></h2></div></div>
{facts([(a, b) for a, b in opts])}</div></section>"""
drv += chap("01", "gravel-drive", "Gravel <span class='s'>driveways</span>", "Private driveways and parking pads within your property lines. Base prepped, stone spread to depth and compacted, with edges that hold. Existing drives regraded and re-topped.", ["New gravel drives", "Driveway regrading", "Re-topping", "Parking pads"], href="contact.html?service=Driveways")
drv += chap("02", "road-base-rural", "Rural <span class='s'>entries</span>", "Long drives across acreage, built on road base or millings to handle trucks and trailers.", ["Long entries", "Farm and ranch drives", "Turnarounds", "Equipment access"], rev=True, href="contact.html?service=Driveways")
drv += band("hero-aerial", "Driveways", "Built for <span class='s'>the trucks.</span>", "Base thickness matched to what will drive on it, from cars to loaded trailers.", cta=False)
drv += chap("03", "pv-drive", "Paver <span class='s'>driveways</span>", "The permanent upgrade. Laid over a compacted base and sealed.", ["New paver drives", "Gravel-to-paver upgrades", "Sealing"], href="pavers.html", cta="Paver driveways")
drv += chap("04", "skid-57", "Base <span class='s'>&amp; prep</span>", "Base stone delivered, spread and compacted to depth, so the surface lasts.", ["Clearing", "Base stone", "Compaction"], rev=True, href="contact.html?service=Driveways")
drv += fsv("v3d-gravel", "How a new gravel driveway is built, shown in 3D")
drv += related("driveways.html", "Driveways and site work")
drv += form_section("Driveway estimate", "Tell us about <span class='s'>the drive.</span>", "Length, width, the surface you want and a photo. We'll quote material, base and install.", "Driveways")
page("driveways.html", "Gravel, Road Base & Paver Driveways | Southwest Florida | Blue Turtle Landworks",
     "Gravel, #57 stone, road base, millings and paver driveways built in North Port, Venice, Port Charlotte and across Southwest Florida, from front drives to rural entries.", drv, form=True)

# ------------------------------------------------------------------ SEARCH LANDING PAGES
def landing(path, title, desc, name, top, body, qs, lab, h, p, preset):
    b = top + body + faq_block(qs) + related(path) + cities() + form_section(lab, h, p, preset)
    page(path, title, desc, b, extra_head=service_schema(name, desc, path) + faq_schema(qs), form=True)

gq = [("What goes under a gravel driveway?", "Grass and soft topsoil come out first, then the ground is shaped so water runs off. Road base goes down and gets packed tight, and #57 stone goes on top. Skipping the base is why most gravel drives rut."),
      ("How much gravel do I need?", "As a planning number, a 12 by 50 foot drive at 4 inches deep takes about 7.5 cubic yards. Send your length and width and we'll confirm the exact quantity with your estimate."),
      ("Which stone is best for a driveway?", "#57 stone drains fast and looks clean. Road base packs harder and suits heavy trucks and trailers. Shell gives you the classic Florida look. Many drives use road base underneath with #57 on top."),
      ("Can you put gravel over grass?", "You can, but it sinks into the soil and the grass grows back through it. Stripping the sod and laying a base first is what makes it last."),
      ("How do I get a price?", "Text the length, the width and a few photos to 941-370-3998. You approve the number before anything is loaded.")]
gb = fsv("v3d-gravel", "How a new gravel driveway is built: sod out, base packed, #57 stone on top")
gb += seq("How it's built", "Three steps, <span class='s'>done right.</span>", [("Dig it out", "Sod and soft topsoil come out and the ground is graded so water runs off."), ("Pack the base", "Road base goes down and gets packed. This is the layer that carries the weight."), ("Top it", "#57 stone spread to depth and leveled, with clean edges.")])
gb += chap("01", "real-gravel-drive", "A gravel drive <span class='s'>we installed</span>", "A real Blue Turtle job: #57 stone laid between timber borders and leveled out clean.", ["#57 stone", "Timber borders", "Leveled by our crew"], href="contact.html?service=Driveways", alt="Gravel driveway with timber borders installed by Blue Turtle Landworks")
gb += chap("02", "real-57-drop", "Stone and labor, <span class='s'>one call</span>", "We deliver the stone and build the drive, so you're not lining up a hauler and a crew separately. Want it dropped so you can spread it yourself? We do that too.", ["#57 stone", "Road base", "Crushed concrete", "Shell"], rev=True, href="materials.html", cta="See materials", alt="Dump trailer unloading #57 stone on a Southwest Florida property")
landing("gravel-driveways.html", "Gravel Driveway Installation | North Port, Venice & Port Charlotte FL | Blue Turtle Landworks",
        "Gravel driveway installation in North Port, Venice, Port Charlotte and Punta Gorda. Sod out, base packed, #57 stone, shell or crushed concrete on top. Call or text 941-370-3998.", "Gravel driveway installation",
        hero([("gravel-drive", "Gravel driveways", "New gravel driveway at a Southwest Florida home"), ("road-base-rural", "Rural drives", "Gravel drive running to a barn")], "Gravel driveways", "Gravel driveway installation <span class='s'>in North Port &amp; Southwest Florida.</span>", "Tired of ruts in your yard? Make it a driveway. Dug out, base packed and topped with stone.", full=False),
        gb, gq, "Driveway estimate", "Get a price on <span class='s'>your driveway.</span>", "Send the length, the width and a photo. We'll price the dig-out, base and stone together.", "Driveways")

rq = [("Can my old driveway be fixed, or do I need a new one?", "Most worn dirt, shell and gravel drives can be regraded and topped with fresh material. If the base is gone or the ground stays soft, we'll tell you that up front."),
      ("Why do the potholes keep coming back?", "Usually because water sits on the drive. Filling the hole doesn't fix that. Cutting the surface down, reshaping it so water runs off and packing new material does."),
      ("What material do you use for repairs?", "Road base, crushed concrete, #57 stone or shell, depending on what's there now and what drives on it."),
      ("Do you repair private roads and long rural drives?", "Yes, private drives and roads inside your property lines. We don't do public roads or right-of-way work."),
      ("How do I get a price?", "Text a few photos of the worst spots plus the rough length and width to 941-370-3998.")]
rb = fsv("v3d-repair", "How a rutted road is repaired: ruts cut, new rock spread, packed down")
rb += seq("How it's fixed", "Not just <span class='s'>filling holes.</span>", [("Cut the ruts", "High spots, washboard and pothole edges get cut down and the surface is regraded."), ("Bring in new rock", "Fresh material goes down edge to edge, not just in the holes."), ("Pack it down", "Rolled in tight and shaped so rain runs off instead of sitting.")])
rb += chap("01", "road-base-rural", "Driveways <span class='s'>&amp; private roads</span>", "Dirt, shell, gravel and road base drives, from a short front drive to a long run back to the barn.", ["Ruts and washboard", "Potholes", "Soft and low spots", "Regrading and re-topping"], href="contact.html?service=Driveways", alt="Rural gravel road at a Southwest Florida property")
rb += chap("02", "real-57-drop", "Fresh rock, <span class='s'>brought in</span>", "We bring the material with us, so the grading and the new rock are one job and one price.", ["Road base", "Crushed concrete", "#57 stone", "Shell"], rev=True, href="materials.html", cta="See materials", alt="Dump trailer unloading #57 stone on a customer's property")
landing("driveway-repair.html", "Gravel & Dirt Driveway Repair | Ruts & Potholes | North Port & Port Charlotte FL | Blue Turtle Landworks",
        "Gravel, shell and dirt driveway repair in North Port, Port Charlotte, Venice and Punta Gorda. Ruts and potholes cut out, regraded and re-topped. Call or text 941-370-3998.", "Gravel driveway repair",
        hero([("road-base-rural", "Driveway repair", "Freshly graded rural drive")], "Driveway repair", "Gravel &amp; dirt driveway repair <span class='s'>in Southwest Florida.</span>", "Ruts, potholes and washouts cut out, regraded and topped with fresh rock.", full=False),
        rb, rq, "Repair estimate", "Show us <span class='s'>the worst of it.</span>", "Send photos of the bad spots and the rough length and width. We'll price the grading and the rock together.", "Driveways")

kq = [("What can you do with a skid steer?", "Spread and level stone or dirt, regrade driveways, strip sod, clear brush, move material around the property and load debris."),
      ("Do you bring the operator?", "Yes. This is a service, not a machine rental. The equipment and the operator come with the job."),
      ("Can you deliver the material and spread it?", "Yes, that's the most common job. Dirt, stone or shell gets delivered and spread in the same project."),
      ("Do you do house pads or new-lot grading?", "We refer house pads, commercial work and new-lot grading to licensed, insured operators we work with. Tell us about the job and we'll point you the right way."),
      ("How do I get a price?", "Text photos and a short description to 941-370-3998. Tell us how wide the gate or access point is.")]
kb = seq("What we do", "Heavy work, <span class='s'>handled.</span>", [("Grade", "Private driveways and yards leveled, with low spots filled."), ("Spread", "Stone, dirt, shell and road base moved off the pile and laid to depth."), ("Clear", "Brush and overgrowth cut back, sod stripped, debris loaded.")])
kb += fsv("v3d-repair", "Skid steer regrading a rutted road and packing new rock")
kb += chap("01", "skid-level", "Grading <span class='s'>&amp; leveling</span>", "Rutted drives, low yards and uneven ground brought back to a smooth surface that drains.", ["Driveway regrading", "Yard leveling", "Low-spot fill", "Shed pads"], href="contact.html?service=Skid%20steer%20work", alt="Skid steer leveling fill")
kb += chap("02", "skid-57", "Material moved <span class='s'>and spread</span>", "Got a pile sitting in the yard? We'll put it where it belongs. Or have us deliver it and spread it in one job.", ["#57 stone", "Fill dirt", "Road base", "Shell"], rev=True, href="contact.html?service=Skid%20steer%20work", alt="Track loader carrying a bucket of gravel")
kb += chap("03", "land-clearing", "Brush <span class='s'>&amp; overgrowth</span>", "Palmetto and brush cleared so you can use the property again.", ["Brush clearing", "Sod stripping", "Debris loading"], href="land-clearing.html", cta="Land clearing", alt="Machine clearing palmetto and brush")
landing("skid-steer.html", "Skid Steer Service | Grading, Spreading & Clearing | North Port FL | Blue Turtle Landworks",
        "Skid steer service with operator in North Port, Venice, Port Charlotte and Punta Gorda. Driveway grading, yard leveling, material spreading and brush clearing. 941-370-3998.", "Skid steer service",
        hero([("skid-bucket", "Skid steer work", "Skid steer carrying fill"), ("skid-spread", "Grading", "Track loader spreading dirt at sunset")], "Skid steer work", "Skid steer service <span class='s'>in North Port &amp; Southwest Florida.</span>", "Grading, spreading and clearing, with the equipment, the operator and the material in one call.", full=False),
        kb, kq, "Skid steer estimate", "Tell us <span class='s'>what needs moving.</span>", "Photos, a rough size and your access width get you a price fastest.", "Skid steer work")

bq = [("What is riprap used for?", "Riprap is heavy broken rock laid along a pond bank, ditch or slope to help stop water from carrying the soil away. It's usually laid over filter fabric so dirt doesn't wash out from behind it."),
      ("Can you place the boulders or just drop them?", "Either one. Tell us where they're going and how a machine can get to the spot, and we'll price delivery only or delivery and placement."),
      ("How big are the boulders?", "Sizes depend on what the supply yards have. Tell us the size range you want, such as 16 to 30 inches, and we'll source to it."),
      ("Do I need a permit to put riprap on my shoreline?", "You might. Work on canals, lakes and wetlands can need approval from your city, county, HOA or the state. Check that before you order, and we'll work from what's approved."),
      ("How do I get a price?", "Text a photo of the area, the rough length and the sizes you like to 941-370-3998.")]
bb = fsv("v3d-rock", "How a rock bed with boulders is installed: bed carved, fabric laid, rock and boulders set")
bb += seq("What we bring", "Rock with <span class='s'>some weight.</span>", [("Boulders", "Accent boulders for entries, beds, fountains and driveway edges."), ("Riprap", "Heavy broken rock for pond banks, ditches and slopes that keep washing out."), ("River rock &amp; screenings", "The smaller material that finishes the job, on the same order.")])
bb += chap("01", "real-river-front", "Finished <span class='s'>rock beds</span>", "A real Blue Turtle install: river rock laid in a clean curved bed across the front of the home.", ["River rock", "Clean curved edges", "Boulders on request"], href="hardscapes.html", cta="Rock beds", alt="River rock bed installed by Blue Turtle Landworks in front of a home")
bb += chap("02", "real-57-lake", "Ranches, ponds <span class='s'>&amp; big properties</span>", "Mixed loads for bigger properties: boulders, riprap, stone and screenings on one order, dropped where you point.", ["Pond banks", "Fountains", "Horse areas", "Drainage"], rev=True, href="contact.html?service=Boulders%20%26%20riprap", alt="Stone delivered beside a lake on a Southwest Florida property")
landing("boulders-riprap.html", "Boulders & Riprap Delivery and Placement | North Port & Punta Gorda FL | Blue Turtle Landworks",
        "Boulder and riprap delivery and placement in North Port, Punta Gorda, Port Charlotte and Venice, for pond banks, erosion, fountains and rock beds. Call or text 941-370-3998.", "Boulder and riprap delivery",
        hero([("in-tree", "Boulders &amp; riprap", "Rock bed with palms at a Florida home"), ("stone-macro", "Broken stone", "Close-up of heavy angular stone")], "Boulders &amp; riprap", "Boulders &amp; riprap <span class='s'>delivered and set in Southwest Florida.</span>", "Accent boulders for the front of the house. Heavy rock for the bank that keeps washing out.", full=False),
        bb, bq, "Rock estimate", "Tell us <span class='s'>where it's going.</span>", "A photo, the rough length and the sizes you like. We'll price delivery, or delivery and placement.", "Boulders &amp; riprap")

# ------------------------------------------------------------------ PAVER GALLERY (pavers only, kept apart from delivery work)
gal = cine([
    ("pg-walk", "42% .34", "The front <span class='s'>walk</span>", "Warm, mixed-tone pavers set on the diagonal, held by a matching border.", "Paver walkway leading to the front door of a Florida home"),
    ("pg-lanai", "78% .12", "The covered <span class='s'>lanai</span>", "Tumbled pavers in slate and rust, run wall to wall.", "Tumbled paver floor under a covered lanai"),
    ("pg-firepit", "50% .05", "The fire <span class='s'>pit</span>", "A herringbone path that opens into a full circle.", "Herringbone paver path leading to a round fire pit"),
    ("pg-pad", "50% .38", "The <span class='s'>terrace</span>", "Soft gray field. Charcoal edge.", "Gray paver terrace and path with a charcoal border")],
    "Paver gallery", "Laid by our lead paver installer")
gal += form_section("Paver estimate", "Picture yours <span class='s'>next.</span>", "Tell us the space and send a photo. Every paver job is quoted in person so the base, the edges and the layout are right.", "Pavers")
page("paver-gallery.html", "Paver Gallery | Walkways, Lanais, Patios & Fire Pits | Blue Turtle Landworks",
     "Real paver walkways, lanais, terraces and fire pit surrounds laid by our lead paver installer in Southwest Florida. Call or text 941-370-3998.", gal, form=True)

# ------------------------------------------------------------------ TOWN PAGES (linked from the footer only)
def town(name, title, desc, slides, h1, sub, body, qs, h, p, preset=""):
    path = name.lower().replace(" ", "-") + "-fl.html"
    schema = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Service", "name": f"Material delivery, driveways and hardscapes in {name}, FL", "description": desc, "url": f"{SITE}/{path}", "provider": {"@type": "HomeAndConstructionBusiness", "name": "Blue Turtle Landworks", "telephone": "+1-941-370-3998", "url": SITE + "/"}, "areaServed": {"@type": "City", "name": f"{name}, FL"}}) + "</script>"
    b = hero(slides, f"{name}, Florida", h1, sub, full=False) + body + faq_block(qs) + related("", f"What we do in {name}") + form_section(f"{name} estimate", h, p, preset)
    page(path, title, desc, b, extra_head=schema + faq_schema(qs), form=True)

t = statement("Venice, Florida", "Rock beds that hold their shape, driveways that drain, and stone [[in-river]] dropped where you want it. From the island to the neighborhoods east of the interstate.")
t += fsv("v3d-rock", "How a rock bed is installed: bed carved, fabric laid, rock and boulders set")
t += chap("01", "real-river-front", "River rock, <span class='s'>installed</span>", "We recently put in tan river rock around the lanai beds at a Venice home. Beds cleaned up, rock spread to depth and the edges left sharp. It's one of the best swaps for mulch that floats off every rainy season.", ["River rock", "White marble chip", "Lava and rainbow rock", "Landscape fabric"], href="contact.html?service=Rock%20beds%20%26%20hardscapes", alt="River rock bed installed by Blue Turtle Landworks in front of a Florida home")
t += chap("02", "pv-drive", "Paver driveways <span class='s'>&amp; lanais</span>", "Driveways, walkways, patios and pool decks, laid by an installer with 20 years in the trade. Already have pavers that look tired? Ask about sealing.", ["Paver driveways", "Pool decks and lanais", "Walkways", "Paver sealing"], rev=True, href="pavers.html", cta="See pavers", alt="Paver driveway at a Southwest Florida home")
town("Venice", "Rock, Gravel Driveways & Pavers in Venice FL | Delivery & Install | Blue Turtle Landworks",
     "River rock, #57 stone, gravel driveways and pavers in Venice, FL. Delivered or fully installed by a local North Port crew. Call or text 941-370-3998.",
     [("marble-modern", "Rock beds", "White stone beds at a modern Florida home"), ("rainbow-rock", "River rock", "Rock bed under palms with clean edging")],
     "Rock, driveways &amp; pavers <span class='s'>in Venice, FL.</span>", "Decorative stone, gravel driveways and paver work, delivered or fully installed.", t,
     [("Do you deliver river rock in Venice?", "Yes. River rock, #57 stone, white marble chip, shell, fill dirt and mulch, dropped in one spot or spread for you."),
      ("Can you take the old mulch out first?", "Yes. We can clear the old mulch, lay fabric and put rock down in the same job."),
      ("My neighborhood has an HOA. Does that matter?", "It can. Many Venice communities have rules on rock color, driveway material and edging. Check with yours first, and we'll work from what they approve."),
      ("How do I get a price for Venice?", "Text the length, width and a photo to 941-370-3998. If you don't know how much you need, we'll do the math.")],
     "Got a project <span class='s'>in Venice?</span>", "Send the size and a photo. You'll get one clear price for the material and the work.")

t = fsv("v3d-gravel", "How a new gravel driveway is built: sod out, base packed, #57 stone on top")
t += statement("Port Charlotte, Florida", "Quarter-acre lots, canals and a rainy season that finds every low spot. We build drives [[gravel-drive]] and parking pads that stay put when the water comes.")
t += seq("Start to finish", "A drive that <span class='s'>stays put.</span>", [("Strip it", "Sod and soft topsoil come out so the stone has something firm to sit on."), ("Build the base", "Road base goes down in layers and gets packed tight."), ("Finish it", "#57 stone, shell or crushed concrete on top, leveled with clean edges.")])
t += chap("01", "hero-delivery", "Room for the boat, <span class='s'>the RV, the work truck</span>", "Parking on the grass turns a side yard into ruts. A gravel pad inside your property line fixes that, and it costs less than paving it.", ["Side-yard parking pads", "Boat and RV pads", "Second driveways", "Shed pads"], href="contact.html?service=Driveways", alt="Dump trailer of gravel arriving at a Florida home")
t += chap("02", "stockpiles", "Fill dirt <span class='s'>&amp; stone</span>", "Low spots that hold water, washed-out edges, beds that need rock. We bring the material and can spread it while we're there.", ["Fill dirt", "Topsoil", "#57 stone", "Road base"], rev=True, href="materials.html", cta="See materials", alt="Stockpiles of dirt and stone at sunset")
town("Port Charlotte", "Gravel Driveways & Fill Dirt Delivery in Port Charlotte FL | Blue Turtle Landworks",
     "Gravel driveways, parking pads, fill dirt and #57 stone in Port Charlotte, FL. Delivered or installed by a crew based next door in North Port. 941-370-3998.",
     [("gravel-drive", "Gravel driveways", "Gravel driveway at a Southwest Florida home"), ("hero-delivery", "Delivery", "Dump trailer of gravel in a Florida neighborhood")],
     "Gravel driveways &amp; fill dirt <span class='s'>in Port Charlotte, FL.</span>", "Driveways, parking pads and material delivery, from a crew right next door in North Port.", t,
     [("Can you build a parking pad for my boat or RV?", "Yes, inside your property line. We strip the grass, pack a base and top it with stone. Check county and any deed rules on where you can park it."),
      ("What about the part of the driveway by the road?", "The strip between your property line and the road usually belongs to the county, and work there, including the culvert, can need a permit. We build the private side and tell you up front what isn't ours to touch."),
      ("Do you deliver fill dirt in Port Charlotte?", "Yes. Send the length, width and how deep the low spot is, and we'll work out how much you need."),
      ("How soon can you get here?", "We're based in North Port, so Port Charlotte is a short run. Text 941-370-3998 for open days.")],
     "Got a project <span class='s'>in Port Charlotte?</span>", "Send the size and a photo of the spot. We'll price the dig-out, the base and the stone together.", "Driveways")

t = statement("Punta Gorda, Florida", "Out here a job can be a front bed, a pond bank or a quarter mile of road. [[stone-macro]] We bring the rock to match, from pea-size screenings to boulders.")
t += chap("01", "real-57-lake", "Ponds, banks <span class='s'>&amp; washouts</span>", "We recently delivered a mixed load to a Punta Gorda property: riprap, boulders, river rock and screenings, all on one order. When a bank keeps washing out, heavy rock is what slows it down.", ["Riprap", "Boulders", "River rock", "Screenings"], href="boulders-riprap.html", cta="Boulders &amp; riprap", alt="Stone delivered beside water on a Southwest Florida property")
t += fsv("v3d-repair", "How a rutted road is repaired: ruts cut, new rock spread, packed down")
t += chap("02", "real-57-drop", "#57 stone, <span class='s'>dropped or spread</span>", "We've dropped #57 in Punta Gorda, too. Use it on a drive, around a barn or anywhere water sits. Tell us where the truck can get in and where you want the pile.", ["#57 stone", "Road base", "Crushed concrete", "Fill dirt"], rev=True, href="materials.html", cta="See materials", alt="Dump trailer unloading #57 stone")
t += chap("03", "land-clearing", "Brush <span class='s'>&amp; overgrowth</span>", "Palmetto creeping in on the fence line or the back half of the lot? We clear it so you can use the land again.", ["Brush clearing", "Private road regrading", "Debris hauling"], href="land-clearing.html", cta="Land clearing", alt="Machine clearing palmetto and brush")
town("Punta Gorda", "Riprap, Boulders, #57 Stone & Road Repair in Punta Gorda FL | Blue Turtle Landworks",
     "Riprap, boulders, #57 stone, private road repair and brush clearing in Punta Gorda, FL, for homes, ranches and acreage. Call or text 941-370-3998.",
     [("road-base-rural", "Acreage", "Gravel road on a rural Florida property"), ("hero-aerial", "Material", "Aerial view of material and equipment")],
     "Stone, riprap &amp; road repair <span class='s'>in Punta Gorda, FL.</span>", "Material and machine work for homes, ranches and acreage.", t,
     [("Do you deliver riprap and boulders in Punta Gorda?", "Yes. We can drop them or set them in place for you. Placement is priced with the job."),
      ("Can you fix a private dirt or shell road?", "Yes. We cut down the ruts, bring in new rock and pack it. Private roads inside your property lines only."),
      ("Do I need a permit for rock along the water?", "You might. Work along canals, ponds that connect to other water, and wetlands can need approval from the city, county or state. Check first, and we'll work from what's approved."),
      ("Can you handle a mixed order?", "Yes. Tell us each material and roughly how much, and we'll put it on one quote.")],
     "Got a project <span class='s'>in Punta Gorda?</span>", "Tell us the material, the rough amount and how we get in. Photos help.")

t = statement("Englewood, Florida", "Sandy yards, salt air and shell driveways. [[in-shell]] Coastal properties call for simple materials that drain fast and look right near the water.")
t += chap("01", "in-shell", "Shell <span class='s'>&amp; stone</span>", "Shell is the classic Gulf Coast look, and it's easy to top off when it thins out. Want something that moves around less? #57 over a packed base is the workhorse.", ["Washed shell", "#57 stone", "Crushed concrete", "Driveway top-offs"], href="contact.html?service=Material%20delivery", alt="Shell and stone walkway leading to a Florida entry")
t += chap("02", "real-truck-drop", "Easy on <span class='s'>tight lots</span>", "Narrow side yards and short driveways don't leave much room. Text us a photo of the access and we'll plan the drop before we load. We can put a tarp down under the pile, too.", ["Tarp under the pile", "Drop where you point", "Spreading available"], rev=True, href="materials.html", cta="See materials", alt="Dump trailer unloading stone onto a tarp")
t += band("dusk-finish", "Beds &amp; borders", "Rock beds that shrug off <span class='s'>summer rain.</span>", "Mulch washes away and fades. River rock, marble chip and lava rock stay put, and we can install them over fabric with a clean edge.")
t += chap("03", "fire-pit", "Fire pits <span class='s'>&amp; patios</span>", "A stone fire pit on a gravel base, or a paver patio off the back door. Somewhere to sit when the sun goes down.", ["Fire pits", "Paver patios", "Walkways"], href="hardscapes.html", cta="Hardscapes", alt="Stone fire pit with chairs at dusk")
town("Englewood", "Shell, Gravel & Rock Delivery in Englewood FL | Driveways & Rock Beds | Blue Turtle Landworks",
     "Shell, #57 stone, river rock and mulch delivered in Englewood, FL. Shell and gravel driveways, rock beds and fire pits installed. Call or text 941-370-3998.",
     [("dusk-finish", "Rock beds", "Rock beds lit at dusk at a Florida home"), ("hero-sunrise", "Delivery", "Delivery at sunrise")],
     "Shell, stone &amp; rock beds <span class='s'>in Englewood, FL.</span>", "Coastal materials delivered to your driveway, or installed start to finish.", t,
     [("Do you deliver shell in Englewood?", "Yes, along with #57 stone, river rock, marble chip, fill dirt and mulch."),
      ("My shell driveway is getting thin. Can you just top it off?", "Usually, yes. If it's rutted or holding water, we'll regrade it first so the new shell doesn't sink into the same holes."),
      ("Can you get into a narrow lot?", "Most of the time. Send a photo of the driveway, plus any low wires or branches, and we'll tell you where we can drop."),
      ("How do I know how much I need?", "Send the length, width and how deep you want it. We'll do the math and give you one price.")],
     "Got a project <span class='s'>in Englewood?</span>", "Send the size and a photo of the access. We'll tell you what fits and what it costs.")

t = fsv("v3d-pavers", "How a paver patio is built, shown in 3D")
t += statement("Sarasota, Florida", "The finish matters here. Straight lines, clean edges and stone [[in-marble]] that suits the house it sits in front of.")
t += chap("01", "pv-patio", "Pavers, <span class='s'>done properly</span>", "Patios, pool decks, driveways and walkways, laid over a compacted base by an installer with 20 years in the trade. The base is what keeps them flat.", ["Paver patios", "Pool decks", "Driveways", "Sealing"], href="contact.html?service=Pavers", alt="Paver patio with pergola and seating")
t += chap("02", "in-marble", "Decorative <span class='s'>stone</span>", "Bright marble chip for a modern front, river rock for something softer, black slate when you want contrast. Send a photo of the house and we'll suggest what suits it.", ["White marble chip", "River rock", "Black slate", "Salt and pepper granite"], rev=True, href="materials.html", cta="See materials", alt="White marble chip bed at a modern Florida home")
t += chap("03", "real-57", "#57 stone <span class='s'>delivered</span>", "Small orders count. We recently ran a couple of yards of #57 up to a Sarasota home. If you only need enough for one bed or one drain, ask.", ["#57 stone", "Road base", "Fill dirt", "Mulch"], href="contact.html?service=Material%20delivery", alt="Dump trailer unloading #57 stone")
town("Sarasota", "Pavers, Decorative Stone & #57 Delivery in Sarasota FL | Blue Turtle Landworks",
     "Paver patios and driveways, white marble chip, river rock and #57 stone in Sarasota, FL. Delivered or installed. Call or text 941-370-3998.",
     [("pv-drive", "Pavers", "Paver driveway at a gated Florida home"), ("marble-modern", "Decorative stone", "White stone beds at a modern home")],
     "Pavers &amp; decorative stone <span class='s'>in Sarasota, FL.</span>", "Patios, driveways and stone beds with a clean finish. Material delivery, too.", t,
     [("Do you install pavers in Sarasota?", "Yes. Patios, pool decks, driveways and walkways. Every paver job is quoted in person so the base, the edges and the layout are right."),
      ("Is there a minimum for delivery?", "There's a delivery minimum, and it changes with distance and material. Text what you need and we'll give you the delivered price."),
      ("Which stone looks best with a white or gray house?", "White marble chip keeps it bright. Black slate or salt and pepper granite gives you contrast."),
      ("Do paver jobs need a permit?", "Some do, depending on the city or county and the size of the job. HOAs often have rules too. We'll go over it with you before any work starts.")],
     "Got a project <span class='s'>in Sarasota?</span>", "Tell us what you're picturing and send a photo of the space.", "Pavers")

# ------------------------------------------------------------------ HARDSCAPES
hard = hero([("marble-modern", "Rock beds &amp; hardscapes", "White marble chip beds at a modern home"), ("crimson-stone", "Decorative stone", "Crimson and lava stone bed"), ("fire-pit", "Fire pits", "Stone fire pit at dusk")],
            "Rock beds &amp; hardscapes", "Rock beds, shed pads <span class='s'>&amp; fire pits.</span>", "Rock bed installs, shed pads and fire pits, built on fabric and base with borders that stay crisp.", full=False)
hard += fsv("v3d-rock", "How a rock bed is installed, shown in 3D")
hard += statement("Hardscapes", "Fabric down. Borders cut clean. Stone spread to an even depth [[marble-yard-sm]] so the bed reads _sharp_ from the street and _stays~that~way._")
hard += picker("Rock bed installs", "Choose <span class='s'>your stone.</span>", ("contact.html?service=Rock%20beds%20%26%20hardscapes", "Get an install estimate"))
hard += chap("01", "marble-modern", "Rock bed <span class='s'>installs</span>", "White marble, river rock, rainbow, lava and crimson stone installed over fabric with clean borders.", ["Fabric and edging", "White marble chips", "River and rainbow rock", "Lava and crimson stone"], href="contact.html?service=Rock%20beds%20%26%20hardscapes")
hard += chap("02", "shed-pad", "Shed <span class='s'>pads</span>", "Framed, compacted and level in gravel, crushed concrete, shell, dirt or pavers, sized to your shed. The shed permit is handled by you or your shed company.", ["Gravel and crushed concrete", "Shell and dirt", "Paver pads", "Timber framing"], rev=True, href="contact.html?service=Rock%20beds%20%26%20hardscapes")
hard += band("dusk-finish", "Hardscapes", "Finished <span class='s'>at every hour.</span>", "Stone, borders and lighting that make the property look its best at night too.", cta=False)
hard += chap("03", "fire-pit", "Fire <span class='s'>pits</span>", "Stone fire pits on a clean gravel base, built for evenings outside.", ["Stone fire pits", "Gravel surrounds", "Seating areas"], href="contact.html?service=Rock%20beds%20%26%20hardscapes")
hard += gallery("Stone work", "Material <span class='s'>&amp; finish.</span>", [g("crimson-stone", "Crimson &amp; lava", "v"), g("rainbow-rock", "Rainbow river rock", "v"), g("marble-yard", "White marble"), g("fabric", "Fabric first"), g("dusk-finish", "Finished bed"), g("shed-pad", "Gravel pad", "v")])
hard += form_section("Hardscape estimate", "Plan your <span class='s'>hardscape.</span>", "Send photos and rough measurements. We'll recommend stone, base and borders.", "Rock beds &amp; hardscapes")
page("hardscapes.html", "Rock Bed Installation, Shed Pads & Fire Pits | Southwest Florida | Blue Turtle Landworks",
     "Decorative rock bed installation, white marble and river rock, gravel and paver shed pads, and fire pits in North Port, Venice and across Southwest Florida.", hard, form=True)

# ------------------------------------------------------------------ DEBRIS HAULING
junk = hero([("cleanup", "Debris hauling", "Cleaned-up side yard"), ("debris-trailer", "Hauling", "Dump trailer loaded with debris")], "Property debris hauling",
            "Debris hauling <span class='s'>&amp; junk removal.</span>", "Yard debris, property cleanouts and construction waste, removed in one trip.", full=False)
junk += chap("01", "debris-trailer", "Yard <span class='s'>&amp; storm debris</span>", "Branches, fronds, brush and storm cleanup loaded and hauled off the property.", ["Branches and fronds", "Brush piles", "Storm cleanup"], href="contact.html?service=Debris%20hauling")
junk += chap("02", "cleanup", "Property <span class='s'>cleanouts</span>", "Old fencing, sheds, rentals and full properties cleared and swept.", ["Fence and shed removal", "Rental turnovers", "Estate cleanouts"], rev=True, href="contact.html?service=Debris%20hauling")
junk += chap("03", "cleared-lot", "Construction <span class='s'>waste</span>", "Renovation and job-site debris hauled so the next trade can get to work.", ["Job-site debris", "Renovation waste", "Concrete and block"], href="contact.html?service=Debris%20hauling")
junk += form_section("Hauling estimate", "Send a photo. <span class='s'>Get a price.</span>", "Tell us what needs to go and where it is.", "Debris hauling")
page("junk-removal.html", "Property Debris Hauling & Junk Removal | North Port & SWFL | Blue Turtle Landworks",
     "Yard and storm debris removal, property cleanouts and construction waste hauling in North Port, Port Charlotte, Venice and Southwest Florida.", junk, form=True)

# ------------------------------------------------------------------ LAWN CARE
lawn = hero([("real-lawn", "Lawn care", "Commercial zero-turn mower on a cut lawn"), ("real-fresh-cut", "Lawn care", "Freshly cut lawn with clean stripes")], "Lawn care",
            "Lawn care <span class='s'>&amp; mowing.</span>", "Mowing, edging, string trimming and blow-off on a set schedule, billed at one flat monthly rate.", full=False)
lawn += chap("01", "real-lawn", "Commercial <span class='s'>equipment</span>", "A commercial mower and a crew that shows up on the same day every cycle.", ["Mowing", "Edging", "String trimming", "Blow-off"], href="contact.html?service=Lawn%20care")
lawn += chap("02", "real-fresh-cut", "One flat <span class='s'>monthly rate</span>", "The same price whether the summer needs extra visits or not. No surprise invoices.", ["Set schedule", "Flat monthly billing", "Residential and commercial"], rev=True, href="contact.html?service=Lawn%20care")
lawn += form_section("Lawn care", "Get on <span class='s'>the route.</span>", "Address and lot size. We'll send your monthly rate and start date.", "Lawn care")
page("lawn-care.html", "Lawn Care & Mowing | North Port, FL | Blue Turtle Landworks",
     "Mowing, edging, trimming and blow-off on a set schedule at one flat monthly rate in North Port and nearby Southwest Florida.", lawn, form=True)

# ------------------------------------------------------------------ OUR WORK (actual jobs only)
work_items = [("vid", "v-slate", "real-slate", "Delivery · Black slate, tarp down", "16/10", "1/9"),
              ("vid", "dump-dark-rock-tarp", "real-dark-poster", "Delivery · Dark rock", "9/16", "9/13"),
              ("img", "real-night-wide", None, "Delivery · After hours", "21/9", "1/13"),
              ("img", "real-truck-drop", None, "Delivery · #57 stone", "4/3", "1/7"),
              ("img", "real-river-front", None, "Install · River rock", "4/3", "7/13"),
              ("img", "real-gravel-drive", None, "Install · Gravel driveway, timber edged", "3/4", "1/7"),
              ("img", "real-entry-stone", None, "Install · Stone along the entry walk", "3/4", "7/13"),
              ("vid", "dump-gravel-double-load", "real-double-poster", "Delivery · Double load", "9/16", "1/5"),
              ("vid", "drive", "real-drive-poster", "Delivery · Gravel driveway", "9/16", "5/9"),
              ("vid", "v-load", "real-load", "Loading at the yard", "9/16", "9/13"),
              ("vid", "v-pile", "real-pile", "Delivery · Gravel load", "16/9", "1/13"),
              ("img", "real-site", None, "On site · Truck and trailer", "16/10", "1/8"),
              ("img", "real-57", None, "Delivery · #57 stone", "3/4", "8/13"),
              ("img", "real-ba1", None, "Install · River rock, before and after", "3/4", "1/6"),
              ("img", "real-ba2", None, "Install · River rock, before and after", "4/3", "6/13"),
              ("img", "in-marble", None, "Install · White marble", "4/3", "1/9"),
              ("img", "real-marble", None, "Delivery · White marble", "3/4", "9/13"),
              ("img", "real-lawn", None, "Lawn care · Commercial mower", "4/3", "1/7"),
              ("img", "real-fresh-cut", None, "Lawn care · Fresh cut", "4/3", "7/13")]
def wi(kind, src, poster, cap, ratio, col):
    inner = f'<video src="media/{src}.mp4" poster="img/{poster}.webp" muted loop playsinline preload="metadata" data-auto aria-label="{cap}"></video>' if kind == "vid" else f'<img src="img/{src}.webp" alt="{cap}" loading="lazy">'
    return f'<figure class="fig" style="grid-column:{col};aspect-ratio:{ratio}">{inner}<figcaption>{cap}</figcaption></figure>'
work = hero([("real-night-wide", "Our work", "Blue Turtle truck and trailer at night")], "Our work", "Real jobs. <span class='s'>Real drops.</span>",
            "Every photograph and video on this page is an actual Blue Turtle Landworks job, shot on site.", full=False)
work += f"""<section><div class="w ed" style="align-items:start;row-gap:clamp(20px,3vw,48px)">{''.join(wi(*x) for x in work_items)}</div></section>"""
work += close("road-base-rural", "Your project <span class='s'>is next.</span>")
page("work.html", "Our Work | Real Deliveries & Installs | Blue Turtle Landworks",
     "Actual Blue Turtle Landworks jobs: material deliveries, driveway drops, stone installs and lawn care across Southwest Florida.", work)

# ------------------------------------------------------------------ COMPANY
about = hero([("real-site-hero", "Company", "Blue Turtle truck and trailer on a job site")], "The company", "A <span class='s'>site &amp; stone</span> company serving Southwest Florida.",
             "A material delivery, land clearing and hardscape company working from Fort Myers to Bradenton.", full=False)
about += statement("Who we are", "Blue Turtle Landworks handles _the~hauling,_ coordinates every phase of the job, and puts the owner on the phone from the first call to the final walkthrough. [[real-truck-drop]] _One~company,_ from the first ton to the final paver.")
about += band("real-night-wide", "Delivery", "Day or <span class='s'>after hours.</span>", "Deliveries scheduled around your project, not the other way around.", cta=False)
about += f"""<section class="bone"><div class="w"><div class="sp"><div data-r><span class="lab">Standards</span><h2>How we <span class="s">operate.</span></h2></div></div>
  <div class="pr" data-r>
    <div><h3>Number first</h3><p>You approve the estimate before material is loaded or work starts.</p></div>
    <div><h3>Property respected</h3><p>Tarps on driveways, careful placement, a clean site at the end of the day.</p></div>
    <div><h3>Honest scope</h3><p>We quote what the site needs and tell you when it doesn't need more.</p></div>
    <div><h3>On the clock</h3><p>We show up when we say, and call if anything moves.</p></div>
    <div><h3>Written scope</h3><p>Phases, materials, schedule and terms on paper before anything is scheduled.</p></div>
    <div><h3>Same standard</h3><p>One driveway or a builder's job site, the work is held to the same line.</p></div>
  </div></div></section>"""
about += cities() + close()
page("about.html", "The Company | Blue Turtle Landworks, North Port, Florida",
     "Blue Turtle Landworks is a material delivery, land clearing and hardscape company based in North Port, serving Southwest Florida from Fort Myers to Bradenton.", about)

# ------------------------------------------------------------------ CONTACT
contact = hero([("hero-aerial", "Request an estimate", "Aerial view of a gravel driveway and pad")], "Request an estimate", "Let's get <span class='s'>started.</span>",
               "Tell us about the project. Most delivery requests get a number the same day.", cta=f'<a class="btn f" href="#estimate">Start the form {ARROW}</a><a class="btn" href="{TELH}" data-track="contact_call">{TEL}</a>', full=False)
contact += form_section("Estimate request", "Tell us <span class='s'>about the job.</span>", "Text a photo to the number below if that's easier. Serving " + ", ".join(AREAS) + ".")
page("contact.html", "Request an Estimate | Blue Turtle Landworks, Southwest Florida",
     "Request an estimate for material delivery, land clearing, pavers, driveways, hardscapes, debris hauling or lawn care in Southwest Florida. Call or text 941-370-3998.", contact, form=True)
pages = ["", "services", "materials", "gravel-driveways", "driveway-repair", "driveways", "paver-gallery", "skid-steer", "boulders-riprap", "land-clearing", "pavers", "hardscapes", "junk-removal", "lawn-care", "work", "about", "contact", "venice-fl", "port-charlotte-fl", "punta-gorda-fl", "englewood-fl", "sarasota-fl"]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}/{p + '.html' if p else ''}</loc></url>\n" for p in pages) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nDisallow: /_source/\n\nSitemap: {SITE}/sitemap.xml\n")
print("built v2")
