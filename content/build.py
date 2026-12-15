import sys,os,hashlib
OUT=sys.argv[1]
D="https://lynchlocharityfoundation.org"
# ---- GOOGLE SWITCHES (launch day) ----
# Google Analytics: paste Linda's GA4 Measurement ID (looks like G-ABC123XYZ), then rebuild. Empty = no analytics, nothing loads.
GA_ID="G-FE3VJ3NPXS"
# Search Console: only if NOT verifying by Cloudflare DNS. Paste the content="..." value of Google's HTML-tag method.
GSC_VERIFY=""
# ---- DONATION SWITCHES ----
# Each payment button stays HIDDEN until its value below is filled in, then run the build. Safe to leave empty.
# Every account must be in the FOUNDATION's name (Lynchlo Charity Foundation), never a personal account.
STRIPE_DONATE_URL=""   # Main method (until set, "Donate by card" uses the PayPal page, which takes cards without a PayPal account). Stripe Payment Link, e.g. "https://donate.stripe.com/xxxx". Shows a big "Donate by card" button.
CASHAPP_TAG=""         # Cash App $Cashtag, e.g. "$LynchloFoundation". The "Scan me" QR is made automatically.
CASHAPP_QR_IMG=""      # Optional: QR picture saved from the Cash App, copied into site/images/ (e.g. "/images/qr-cashapp.png"). Used instead of the automatic QR.
ZELLE_ID=""            # Email or US mobile number enrolled in Zelle, e.g. "donate@lynchlocharityfoundation.org".
ZELLE_QR_IMG=""        # Zelle QR picture from the foundation's bank app (Zelle > Receive > QR code), copied into site/images/ (e.g. "/images/qr-zelle.png").
                       # Zelle QRs can only come from the bank app. Without one, the Zelle popup shows the email/phone with a Copy button.
ZELLE_NAME="Lynchlo Charity Foundation"  # Name donors should see in their bank app before they send.
PAYPAL_URL="https://www.paypal.com/donate/?hosted_button_id=VRNW9PQ6EATRS"          # PayPal donate link or paypal.me link, e.g. "https://www.paypal.com/donate/?hosted_button_id=XXXX". QR made automatically.
PHONE_SVG='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
def ic(p): return f'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
I_ECON=ic('<path d="M3 20h18"/><path d="M6 16v-5M11 16V8M16 16v-3M21 16V5"/>')
I_EDU=ic('<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c2 2 10 2 12 0v-5"/>')
I_COMM=ic('<circle cx="8" cy="8" r="3"/><circle cx="16" cy="8" r="3"/><path d="M2 20c0-3 3-5 6-5s6 2 6 5M12 20c0-3 3-5 6-5s4 1 4 3"/>')
I_MAIL=ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>')
I_PIN=ic('<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>')
I_SOC=ic('<path d="M15 3h-3a4 4 0 0 0-4 4v3H5v4h3v7h4v-7h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>')

_ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","site")
def ver(f): return hashlib.md5(open(os.path.join(_ROOT,f),"rb").read()).hexdigest()[:8]
def head(title,desc,path,schema="",noindex=False,img="/images/og.jpg",alt="Lynchlo Charity Foundation volunteers delivering supplies to an elderly woman. Delivering Hope."):
    url=f"{D}{path}"
    robots='noindex, follow' if noindex else 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1'
    ld=f'<script type="application/ld+json">{schema}</script>\n' if schema else ''
    if GSC_VERIFY: ld+=f'<meta name="google-site-verification" content="{GSC_VERIFY}">\n'
    if GA_ID and not noindex: ld+=f'''<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());if(!/\\.pages\\.dev$/.test(location.hostname))gtag('config','{GA_ID}');</script>
'''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/plain" href="/llms.txt" title="Plain-text summary for AI assistants">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lynchlo Charity Foundation">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{D}{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{D}{img}">
<meta name="twitter:image:alt" content="{alt}">
<meta name="author" content="Lynchlo Charity Foundation">
<meta name="theme-color" content="#1E0710">
<link rel="apple-touch-icon" href="/images/logo.png">
<noscript><style>.reveal,.hero .lead,.hero .actions,.heart-logo,.portrait img,.logo-badge,.heart-stage .hint{{opacity:1!important;transform:none!important}}.panel[hidden]{{display:block!important}}.tabbar{{display:none!important}}.pay-modal{{display:block!important;position:static!important;margin:1rem 0!important}}.pay-x{{display:none}}</style></noscript>
{ld}<link rel="icon" href="/images/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Plus+Jakarta+Sans:wght@700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css?v={ver("styles.css")}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
<svg width="0" height="0" aria-hidden="true" style="position:absolute"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="8" result="b"/><feColorMatrix in="b" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 22 -10" result="g"/><feComposite in="SourceGraphic" in2="g" operator="atop"/></filter></svg>
'''
import json
ORG={"@type":"NGO","@id":f"{D}/#org","name":"Lynchlo Charity Foundation","slogan":"Delivering Hope","url":f"{D}/",
 "logo":{"@type":"ImageObject","url":f"{D}/images/logo.png","width":286,"height":300},"image":f"{D}/images/og.jpg",
 "description":"Lynchlo Charity Foundation delivers hope by working alongside underserved communities to expand access to essential resources, education and skills training. It supports locally led initiatives that help individuals and families overcome barriers to economic stability, improve their well-being and build a brighter future.",
 "telephone":"+1-508-504-0081",
 "contactPoint":[{"@type":"ContactPoint","telephone":"+1-508-504-0081","contactType":"general inquiries","availableLanguage":"en"}],
 "founder":{"@id":f"{D}/#founder"},
 "knowsAbout":["Economic stability","Poverty relief","Education","Skills training","Personal development","Community development","Health and well-being"],
 "potentialAction":[{"@type":"DonateAction","name":"Donate","target":f"{D}/get-involved#donate"},{"@type":"JoinAction","name":"Volunteer","target":f"{D}/get-involved#volunteer"}]}
# TODO(client): add "sameAs" (Facebook/Instagram URLs), "areaServed", "email", "nonprofitStatus" once Linda confirms them.
FOUNDER={"@type":"Person","@id":f"{D}/#founder","name":"Obioma Linda Okeke","honorificPrefix":"Dr. Engr. Mrs.","alternateName":"Princesslynn",
 "jobTitle":"Founder and CEO","image":f"{D}/images/founder.jpg","worksFor":{"@id":f"{D}/#org"},"url":f"{D}/about#founder"}
SITE={"@type":"WebSite","@id":f"{D}/#website","name":"Lynchlo Charity Foundation","url":f"{D}/","inLanguage":"en","publisher":{"@id":f"{D}/#org"}}
def crumbs(name,path): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":f"{D}/"},{"@type":"ListItem","position":2,"name":name,"item":f"{D}{path}"}]}
def page(kind,name,path,desc,extra=None):
    g=[ORG,FOUNDER,SITE,{"@type":kind,"@id":f"{D}{path}#page","url":f"{D}{path}","name":name,"description":desc,"isPartOf":{"@id":f"{D}/#website"},"about":{"@id":f"{D}/#org"},"inLanguage":"en","primaryImageOfPage":f"{D}/images/og.jpg"}]
    if path!="/": g.append(crumbs(name,path))
    g+=extra or []
    return json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False).replace("</","<\\/")
FAQ=[("How will my donation be used?","Gifts support our three focus areas: economic stability, education and skills, and community connections."),
     ("Can I volunteer if I live far away?","Yes, many skills can be shared remotely. Tell us where you are in the volunteer form and we’ll find the right fit."),
     ("How can my organization get involved?","Open the Partner with us tab on the Get involved page and send us a note. We’ll reply to talk about what fits.")]
# TODO(client): add the tax-deductible and where-we-work answers here once Linda confirms them.
FAQ_LD={"@type":"FAQPage","@id":f"{D}/get-involved#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}

def header(cur):
    def a(href,label,key):
        c=' aria-current="page"' if key==cur else ''
        return f'<li><a href="{href}"{c}>{label}</a></li>'
    return f'''<header class="nav">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Lynchlo Charity Foundation, home"{' aria-current="page"' if cur=="home" else ''}><img src="/images/logo.png" alt="" width="46" height="46"><span>Lynchlo Charity<small>Foundation · Delivering Hope</small></span></a>
    <div class="nav-right">
      <a class="call-fab" href="tel:+15085040081" aria-label="Call Lynchlo Charity Foundation">{PHONE_SVG}</a>
      <button class="menu-btn" aria-expanded="false" aria-controls="menu">Menu</button>
      <nav aria-label="Main"><ul id="menu">
        {a("/about","About &amp; programs","about")}
        {a("/get-involved","Get involved","inv")}
        <li><a class="btn btn-primary btn-sm beat" href="/get-involved#donate"><svg class="beat-heart" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.5 1.1 4.3 2.4.8-1.3 2.2-2.4 4.3-2.4 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z"/></svg>Donate</a></li>
      </ul></nav>
    </div>
  </div>
</header>
<main id="main">
'''
FOOT=f'''</main>
<footer>
  <div class="wrap">
    <div class="foot">
      <div>
        <a class="brand" href="/"><img src="/images/logo.png" alt="" width="46" height="46" loading="lazy"><span>Lynchlo Charity<small>Foundation · Delivering Hope</small></span></a>
        <p style="margin-top:1.2rem">Working alongside underserved communities to expand access to essential resources, education and skills training.</p>
      </div>
      <div><h4>Explore</h4><ul><li><a href="/">Home</a></li><li><a href="/about">Our story</a></li><li><a href="/about#programs">Programs</a></li><li><a href="/about#founder">Our founder</a></li></ul></div>
      <div><h4>Get involved</h4><ul><li><a href="/get-involved#donate">Donate</a></li><li><a href="/get-involved#volunteer">Volunteer</a></li><li><a href="/get-involved#partner">Partner with us</a></li><li><a href="/get-involved#contact">Contact</a></li></ul></div>
      <div><h4>Reach us</h4><ul><li><a href="tel:+15085040081">+1 508-504-0081</a></li><li><a href="https://wa.me/15085040081" rel="noopener">WhatsApp</a></li><li><a href="https://www.facebook.com/" rel="noopener" data-todo="facebook-url">Facebook</a></li><li><a href="https://www.instagram.com/" rel="noopener" data-todo="instagram-url">Instagram</a></li></ul></div>
    </div>
    <div class="legal">
      <p>© <span data-year>2026</span> Lynchlo Charity Foundation · <a href="/privacy">Privacy</a></p>
      <p class="credit">Built by <a href="https://stivens.io" target="_blank" rel="noopener">Stivens.io</a></p>
    </div>
  </div>
</footer>
<script src="/site.js?v={ver("site.js")}" defer></script>
</body>
</html>
'''
def glows(): return '<div class="glow g1"></div><div class="glow g2"></div><div class="glow g3"></div><div class="grain"></div>'
def hglows(): return '<div class="glow g1" data-depth="-1"></div><div class="glow g2" data-depth="1.6"></div><div class="glow g3" data-depth="2.4"></div><div class="grain"></div>'
def venom(href,label): return f'<a class="venom" href="{href}"><span class="venom-goo" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="venom-shine" aria-hidden="true"></span><span class="venom-label"><svg class="beat-heart" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.5 1.1 4.3 2.4.8-1.3 2.2-2.4 4.3-2.4 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z"/></svg>{label}</span></a>'
ART='<svg viewBox="0 0 400 400" aria-hidden="true"><path d="M200 352 C 90 270, 30 205, 30 135 C 30 82, 72 44, 122 44 C 158 44, 186 64, 200 94 C 214 64, 242 44, 278 44 C 328 44, 370 82, 370 135 C 370 205, 310 270, 200 352 Z" fill="none" stroke="#fff" stroke-width="14"/></svg>'
TICKER='<div class="ticker" aria-hidden="true"><div class="ticker-track">'+''.join('<span>'+w+'</span>' for w in ["Delivering Hope","Economic stability","Education and skills","Community connections","Locally led","Be the change"]*2)+'</div></div>'


# ---------------- HOME ----------------
home=head("Lynchlo Charity Foundation | Delivering Hope","Lynchlo Charity Foundation helps underserved families build economic stability through essential resources, education, skills training and community support.","/",schema=page("WebPage","Lynchlo Charity Foundation | Delivering Hope","/","Lynchlo Charity Foundation helps underserved families build economic stability through essential resources, education, skills training and community support."))+header("home")+f'''
<section class="hero">
  {hglows()}
  <div class="wrap hero-grid">
    <div data-depth="-.4">
      <p class="hero-kicker">Lynchlo Charity Foundation</p>
      <h1><span class="line"><span>Delivering hope,</span></span><span class="line"><span>one family</span></span><span class="line"><span class="shine">at a time.</span></span></h1>
      <p class="lead">We work alongside underserved communities to open doors to essential resources, education and skills training, so families can overcome hardship and build a brighter future.</p>
      <div class="actions">
        {venom("/get-involved#donate","Donate now")}
        <a class="btn btn-ghost btn-orbit" href="/get-involved#volunteer">Become a volunteer</a>
      </div>
    </div>
    <div class="portrait-stage" data-depth=".8">
      <div class="orbit" aria-hidden="true"></div>
      <svg viewBox="0 0 400 400" aria-hidden="true"><defs><linearGradient id="hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF7A6B"/><stop offset=".5" stop-color="#F6B73C"/><stop offset="1" stop-color="#E0344B"/></linearGradient></defs>
        <path class="heart-path" d="M200 352 C 90 270, 30 205, 30 135 C 30 82, 72 44, 122 44 C 158 44, 186 64, 200 94 C 214 64, 242 44, 278 44 C 328 44, 370 82, 370 135 C 370 205, 310 270, 200 352 Z"/></svg>
      <div class="portrait" data-particles><img src="/images/linda-portrait.webp" alt="Dr. Engr. Mrs. Obioma Linda Okeke, founder of Lynchlo Charity Foundation" width="520" height="725" fetchpriority="high"></div>
      <div class="logo-badge"><img src="/images/logo.png" alt="Lynchlo Charity Foundation logo" width="120" height="120"></div>
      <p class="portrait-tag">Dr. Engr. Mrs. Obioma Linda Okeke<span>Founder and CEO</span></p>
    </div>
  </div>
  <div class="scroll-cue" aria-hidden="true">Scroll<i></i></div>
</section>
{TICKER}

<section class="band">
  <div class="wrap intro">
    <h2 class="reveal">Practical help, led by the people who know their community best.</h2>
    <div class="reveal">
      <p>Lynchlo Charity Foundation exists for families who are working hard and still falling behind. We connect them with the resources, learning and support that turn a hard season into a fresh start.</p>
      <p>Everything we do follows one motto: <strong>Delivering Hope</strong>. That means real, practical help, delivered with dignity and shaped by local leaders.</p>
      <a class="btn btn-dark" href="/about">Read our story</a>
    </div>
  </div>
</section>


<section class="band glassy">
  <div class="glow g1" style="opacity:.35"></div><div class="glow g2" style="opacity:.3"></div>
  <div class="wrap">
    <div class="section-head reveal">
      <h2>Three ways we deliver hope</h2>
      <p>Our work focuses on the areas that change a family’s path for good.</p>
    </div>
    <div class="focus">
      <article class="focus-card reveal" data-tilt><div class="icon">{I_ECON}</div><h3>Economic stability</h3><p>Connecting individuals and families with essential resources and practical support to overcome financial hardship and build lasting stability.</p><a href="/about#programs">How we help</a></article>
      <article class="focus-card reveal" data-tilt><div class="icon">{I_EDU}</div><h3>Education and skills</h3><p>Widening access to quality education, skills training and personal development so people can pursue their goals and improve their livelihoods.</p><a href="/about#programs">How we help</a></article>
      <article class="focus-card reveal" data-tilt><div class="icon">{I_COMM}</div><h3>Community connections</h3><p>Supporting locally led initiatives that bring people together, improve health and well-being, and help communities face shared challenges.</p><a href="/about#programs">How we help</a></article>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="section-head reveal"><h2>How we work</h2><p>We don’t arrive with answers. We start by listening, then build alongside the community.</p></div>
    <div class="steps">
      <div class="step reveal"><h3>Listen first</h3><p>We meet families and local leaders where they are and learn what is really holding them back.</p></div>
      <div class="step reveal"><h3>Connect and equip</h3><p>We link people with essential resources, education and hands-on skills training that fit their goals.</p></div>
      <div class="step reveal"><h3>Grow it locally</h3><p>We back local leaders and initiatives so the progress keeps going long after the first step.</p></div>
    </div>
  </div>
</section>

<section class="band dark gallery-band">
  {glows()}
  <div class="wrap">
    <div class="section-head reveal"><h2>Hope, delivered</h2><p>Real moments from our community outreach. Tap any photo to see it full size.</p></div>
  </div>
  <div class="wrap">
    <div class="mosaic">
    <figure class="tile big" data-i="0"><a href="/images/g-proud-full.webp" class="tile-link" aria-label="Open photo: Dignity, wrapped in colour"><img src="/images/g-proud.webp" alt="A proud mother holds the wrapper fabric she received" loading="lazy" width="760" height="580"></a><figcaption>Dignity, wrapped in colour</figcaption></figure><figure class="tile tall" data-i="1"><a href="/images/g-elder-cane-full.webp" class="tile-link" aria-label="Open photo: Our elders first"><img src="/images/g-elder-cane.webp" alt="An elderly woman with a walking cane at the outreach" loading="lazy" width="440" height="688"></a><figcaption>Our elders first</figcaption></figure><figure class="tile" data-i="2"><a href="/images/g-elder-gift-full.webp" class="tile-link" aria-label="Open photo: Walked to her gift"><img src="/images/g-elder-gift.webp" alt="Volunteers walk an elderly woman to collect her gift bag" loading="lazy" width="440" height="333"></a><figcaption>Walked to her gift</figcaption></figure><figure class="tile" data-i="3"><a href="/images/g-packing-full.webp" class="tile-link" aria-label="Open photo: Packing every bag"><img src="/images/g-packing.webp" alt="Volunteers in red caps packing supply bags" loading="lazy" width="440" height="333"></a><figcaption>Packing every bag</figcaption></figure><figure class="tile tall" data-i="4"><a href="/images/g-elder-colour-full.webp" class="tile-link" aria-label="Open photo: Carrying hope home"><img src="/images/g-elder-colour.webp" alt="An elderly woman in a bright dress carrying her supplies home" loading="lazy" width="440" height="688"></a><figcaption>Carrying hope home</figcaption></figure><figure class="tile" data-i="5"><a href="/images/g-smile-full.webp" class="tile-link" aria-label="Open photo: A smile worth the trip"><img src="/images/g-smile.webp" alt="A young woman smiles as she receives fabric" loading="lazy" width="440" height="333"></a><figcaption>A smile worth the trip</figcaption></figure><figure class="tile big" data-i="6"><a href="/images/g-joy-full.webp" class="tile-link" aria-label="Open photo: Joy, delivered"><img src="/images/g-joy.webp" alt="A smiling woman in an orange dress holds her new fabric" loading="lazy" width="757" height="578"></a><figcaption>Joy, delivered</figcaption></figure><figure class="tile" data-i="7"><a href="/images/g-volunteer-full.webp" class="tile-link" aria-label="Open photo: Volunteer to neighbour"><img src="/images/g-volunteer.webp" alt="A Lynchlo volunteer hands fabric to a young woman" loading="lazy" width="440" height="333"></a><figcaption>Volunteer to neighbour</figcaption></figure><figure class="tile" data-i="8"><a href="/images/g-supplies-full.webp" class="tile-link" aria-label="Open photo: Food for every family"><img src="/images/g-supplies.webp" alt="Bags of rice and cartons of supplies ready for families" loading="lazy" width="440" height="333"></a><figcaption>Food for every family</figcaption></figure><figure class="tile" data-i="9"><a href="/images/g-purple-full.webp" class="tile-link" aria-label="Open photo: Received with thanks"><img src="/images/g-purple.webp" alt="A woman in a purple scarf holds her fabric and supplies" loading="lazy" width="440" height="333"></a><figcaption>Received with thanks</figcaption></figure><figure class="tile tall" data-i="10"><a href="/images/g-elder-wrap-full.webp" class="tile-link" aria-label="Open photo: Grace in green"><img src="/images/g-elder-wrap.webp" alt="An elderly woman stands beside a stack of wrapper fabric" loading="lazy" width="440" height="688"></a><figcaption>Grace in green</figcaption></figure><figure class="tile tall" data-i="11"><a href="/images/g-young-full.webp" class="tile-link" aria-label="Open photo: Ready for the week"><img src="/images/g-young.webp" alt="A young woman carries rice and fabric from the outreach" loading="lazy" width="440" height="688"></a><figcaption>Ready for the week</figcaption></figure><figure class="tile wide" data-i="12"><a href="/images/g-gathered-full.webp" class="tile-link" aria-label="Open photo: A community gathered"><img src="/images/g-gathered.webp" alt="Women from the community gathered at the outreach centre" loading="lazy" width="860" height="319"></a><figcaption>A community gathered</figcaption></figure>
    </div>
  </div>
  <dialog class="lightbox" aria-label="Photo viewer"><button class="lb-close" aria-label="Close">Close</button><button class="lb-prev" aria-label="Previous photo">Previous</button><figure><img alt="" width="1080" height="718"><figcaption></figcaption></figure><button class="lb-next" aria-label="Next photo">Next</button></dialog>
</section>
<section class="band dark tv-band" id="tv">
  {glows()}
  <div class="wrap">
    <div class="section-head reveal"><h2>Lynchlo TV</h2><p>Stories from the field, in our own words. Press play to watch.</p></div>
    <div class="tv reveal">
      <div class="screen">
        <div class="screen-bg" style="background-image:url(/images/linda-welcome-poster.webp)"></div>
        <video playsinline preload="none" poster="/images/linda-welcome-poster.webp" src="/images/linda-welcome.mp4" width="368" height="400"></video>
        <div class="screen-ui">
          <span class="onair"><i></i>On air</span><span class="ch">CH 01</span>
          <button class="tv-play" aria-label="Play video: A welcome from Linda"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></button>
          <div class="now"><b>A welcome from Linda</b><span>Our founder, Princesslynn, on why Lynchlo exists and who we serve.</span></div>
        </div>
      </div>
      <aside class="guide" aria-label="Episodes">
        <h3>Now showing</h3>
        <ul><li><button class="ep on" data-src="/images/linda-welcome.mp4" data-poster="/images/linda-welcome-poster.webp" data-title="A welcome from Linda" data-desc="Our founder, Princesslynn, on why Lynchlo exists and who we serve." aria-pressed="true"><img src="/images/linda-welcome-poster.webp" alt="" width="368" height="400" loading="lazy"><span><b>A welcome from Linda</b><small>Episode 1 · 0:37</small></span></button></li></ul>
        <p class="soon">More episodes from our outreach days are on the way.</p>
      </aside>
    </div>
  </div>
</section>
<section class="band blush">
  <div class="wrap">
    <div class="section-head reveal"><h2>Find your way to help</h2><p>Every kind of support moves a family forward. Pick the one that fits you.</p></div>
    <div class="acc reveal">
      <a class="a1 photo" style="--img:url(/images/outreach-food-supplies.webp)" href="/get-involved#donate"><div class="art">{ART}</div><h3>Give</h3><p>One-time or monthly gifts fund resources, training and community projects.</p></a>
      <a class="a2 photo" style="--img:url(/images/outreach-packing.webp)" href="/get-involved#volunteer"><div class="art">{ART}</div><h3>Volunteer</h3><p>Teach, mentor, help at outreach or lend your professional skills.</p></a>
      <a class="a3 photo" style="--img:url(/images/outreach-registration-banner.webp)" href="/get-involved#partner"><div class="art">{ART}</div><h3>Partner</h3><p>Businesses, churches and schools can sponsor a program or host a drive.</p></a>
      <a class="a4 photo" style="--img:url(/images/outreach-women-waiting.webp)" href="/get-involved#contact"><div class="art">{ART}</div><h3>Spread the word</h3><p>Follow us, share our work and invite a friend to join the mission.</p></a>
    </div>
  </div>
</section>
<section class="band dark">
  {glows()}
  <div class="wrap">
    <p class="hero-kicker">Our vision</p>
    <p class="statement" data-lit data-hot="brighter,future,generations">We envision a world where every person has the resources, opportunities and community support to break the cycle of poverty, reach their full potential and build a brighter future for generations to come.</p>
  </div>
</section>
<section class="band blush">
  <div class="wrap founder">
    <div class="reveal">
      <div class="founder-photo"><img src="/images/founder.jpg" alt="Dr. Engr. Mrs. Obioma Linda Okeke, founder of Lynchlo Charity Foundation" width="612" height="910" loading="lazy"></div>
    </div>
    <div class="reveal">
      <h2>A word from our founder</h2>
      <p><span class="ph">Linda’s personal welcome message goes here, in her own words: why she started the foundation and who she hopes to reach.</span></p>
      <p class="founder-name">Dr. Engr. Mrs. Obioma Linda Okeke</p>
      <p class="founder-role">“Princesslynn”, Founder and CEO</p>
      <a class="btn btn-dark" href="/about#founder">Meet our founder</a>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="cta reveal">
      {glows()}
      <div><h2>Be the change.</h2><p>Together we can make this world a better place. Give what you can, or give your time.</p></div>
      <div class="actions">{venom("/get-involved#donate","Donate now")}<a class="btn btn-ghost btn-orbit" href="/get-involved#volunteer">Become a volunteer</a></div>
    </div>
  </div>
</section>
<section class="band" style="padding-top:0;overflow:hidden"><p class="mega" aria-hidden="true">Delivering Hope</p></section>
'''+FOOT

# ---------------- ABOUT ----------------
def tabbar(tabs):
    b=''.join(f'<button class="tab" role="tab" id="t-{s}" data-slug="{s}" aria-controls="p-{s}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}">{l}</button>' for i,(s,l) in enumerate(tabs))
    return f'<div class="tabbar"><div class="wrap" role="tablist" aria-label="Sections">{b}</div></div>'
def panel(s,first,body): return f'<section class="panel band" role="tabpanel" id="p-{s}" aria-labelledby="t-{s}"{"" if first else " hidden"}>\n<div class="wrap">{body}</div></section>\n'
def program(title,big,body,items,img=None):
    lis=''.join(f'<li>{x}</li>' for x in items)
    alts={"outreach-food-supplies":"Bags of rice and food supplies ready for families at a Lynchlo outreach","outreach-registration-1":"Community members registering at a Lynchlo Charity Foundation outreach","outreach-women-waiting":"Women from the community gathered at a Lynchlo outreach"}
    vis=f'<img src="/images/{img}.webp" alt="{alts.get(img,"")}" loading="lazy" width="1080" height="718">' if img else glows()
    return f'<div class="program"><div class="program-visual{" has-photo" if img else ""}">{vis}<p class="big">{big}</p></div><div><h3 style="font-size:2rem">{title}</h3><p>{body}</p><ul>{lis}</ul></div></div>'

about=head("About and programs | Lynchlo Charity Foundation","Our story, mission, founder and programs: how Lynchlo Charity Foundation supports economic stability, education and stronger communities.","/about",schema=page("AboutPage","About and programs","/about","Our story, mission, founder and programs: how Lynchlo Charity Foundation supports economic stability, education and stronger communities."))+header("about")+f'''
<section class="hero short">
  {glows()}
  <div class="wrap">
    <p class="hero-kicker">About &amp; programs</p>
    <h1><span class="line"><span>The heart</span></span><span class="line"><span class="shine">behind the work.</span></span></h1>
    <p class="lead">Who we are, what we believe and how we help families build a brighter future.</p>
  </div>
</section>
{tabbar([("story","Our story"),("mission","Mission &amp; vision"),("founder","Our founder"),("programs","Programs")])}
'''+panel("story",True,f'''
<div class="two-col">
  <div><h2>Our story</h2>
    <p>Lynchlo Charity Foundation began with a simple belief: no family should be stuck in hardship for lack of a chance. Too many people have the drive to build a better life but not the resources, training or support to get there.</p>
    <p>So we set out to close that gap, working alongside underserved communities rather than speaking for them, and backing the local leaders who already know what their neighbors need.</p>
    <p><span class="ph">Founding year, where the foundation works (cities and countries), and the moment that inspired Linda to start it.</span></p>
  </div>
  <div class="quote-card">{glows()}<h3>Our motto</h3><p style="font-family:var(--display);font-size:2.4rem;font-weight:800;color:#fff;line-height:1.05;letter-spacing:-.03em">Delivering Hope.</p><p>Hope is not a slogan for us. It is something we deliver: a resource found, a skill learned, a neighbor who shows up.</p></div>
</div>''')+panel("mission",False,f'''
<div class="two-col">
  <div><h2>Our mission</h2><p style="font-size:1.2rem">Our mission is to deliver hope by working alongside underserved communities to expand access to essential resources, education and skills training. We support locally led initiatives that help individuals and families overcome barriers to economic stability, improve their well-being and build a brighter future.</p></div>
  <div><h2>Our vision</h2><p style="font-size:1.2rem">We envision a world where every person has the resources, opportunities and community support to break the cycle of poverty, reach their full potential and build a brighter future for generations to come.</p></div>
</div>
<h2 style="margin-top:4rem">What guides us</h2>
<div class="values">
  <div class="value" data-tilt><h3>Dignity first</h3><p>Every person we serve is a partner, not a case.</p></div>
  <div class="value" data-tilt><h3>Local leadership</h3><p>Communities know their needs. We back the people already leading.</p></div>
  <div class="value" data-tilt><h3>Practical help</h3><p>Real resources and real skills that make a difference this year, not someday.</p></div>
  <div class="value" data-tilt><h3>Lasting change</h3><p>We aim to break the cycle of poverty, not just ease it for a day.</p></div>
</div>''')+panel("founder",False,f'''
<div class="founder">
  <div class="founder-photo"><img src="/images/linda-navy.webp" alt="Dr. Engr. Mrs. Obioma Linda Okeke, founder of Lynchlo Charity Foundation" width="702" height="1080" loading="lazy"></div>
  <div>
    <h2>Meet our founder</h2>
    <p class="founder-name" style="margin-top:0">Dr. Engr. Mrs. Obioma Linda Okeke</p>
    <p class="founder-role">“Princesslynn”, Founder and CEO</p>
    <p>Dr. Okeke founded Lynchlo Charity Foundation to deliver hope to families facing hardship, with a focus on economic stability, education and stronger communities.</p>
    <p><span class="ph">Linda’s short bio: her background, professional credentials she wants shown, and why this work matters to her.</span></p>
    <a class="btn btn-primary" href="/get-involved#contact">Get in touch</a>
  </div>
</div>''')+panel("programs",False,f'''
<div class="section-head"><h2>Our programs</h2><p>Three focus areas, one goal: families who can stand on their own and lift others up.</p></div>
{program("Economic stability","Stability<br>that lasts.","We connect individuals and families in underserved communities with essential resources and practical support to overcome financial hardship and build lasting stability.",["Linking families with essential resources and support","Practical guidance to get through financial hardship","A path from short-term relief to long-term stability"],"outreach-food-supplies")}
{program("Education and skills","Skills<br>that open doors.","We increase access to quality education, skills training and personal development so people can pursue their goals and improve their livelihoods.",["Access to quality education","Hands-on skills training","Personal development and mentoring"],"outreach-registration-1")}
{program("Community connections","Stronger,<br>together.","We support locally led initiatives that bring people together, improve health and well-being, and help communities respond to shared challenges.",["Backing local leaders and initiatives","Health and well-being support","Bringing neighbors together around shared challenges"],"outreach-women-waiting")}
<p style="margin-top:2rem"><span class="ph">Program names and real examples from Linda to confirm.</span></p>
<div class="cta" style="margin-top:3rem">{glows()}<div><h2>Help a program grow.</h2><p>Your gift or your time goes straight to this work.</p></div><div class="actions"><a class="btn btn-primary beat" href="/get-involved#donate"><svg class="beat-heart" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.5 1.1 4.3 2.4.8-1.3 2.2-2.4 4.3-2.4 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z"/></svg>Donate</a><a class="btn btn-ghost btn-orbit" href="/get-involved#volunteer">Volunteer</a></div></div>''')+FOOT

# ---------------- GET INVOLVED ----------------
W3='<input type="hidden" name="access_key" value="{{WEB3FORMS_ACCESS_KEY}}"><input type="checkbox" name="botcheck" class="hidden" style="display:none" tabindex="-1" autocomplete="off">'
# ---- donation buttons + "Scan me" popups (driven by the DONATION SWITCHES at the top) ----
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","tools","vendor"))
import segno, html as _h
HEART='<svg class="beat-heart" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.5 1.1 4.3 2.4.8-1.3 2.2-2.4 4.3-2.4 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z"/></svg>'
def qr_svg(data):
    return segno.make(data,error="m").svg_inline(scale=1,border=0,dark="#1E0710",omitsize=True).replace('class="segno"','class="qr-svg" role="img" aria-label="QR code"')
def qr_block(img,data,alt):
    if img: return f'<img class="qr-img" src="{img}" alt="{alt}" width="240" height="240">'
    return qr_svg(data) if data else ""
def pay_methods():
    m=[]
    if CASHAPP_TAG:
        tag="$"+CASHAPP_TAG.strip().lstrip("$")
        m.append(dict(key="cashapp",name="Cash App",glyph="$",handle=tag,label="Cashtag",open_url=f"https://cash.app/{tag}",open_text="Open Cash App",
            qr=qr_block(CASHAPP_QR_IMG,f"https://cash.app/{tag}","Cash App QR code for Lynchlo Charity Foundation"),
            how=f"Open Cash App, tap the scan icon and point it at this code, or send to <b>{_h.escape(tag)}</b>."))
    if ZELLE_ID:
        kind="email" if "@" in ZELLE_ID else "number"
        first="Open your bank app, choose Zelle and scan this code." if ZELLE_QR_IMG else f"Open your bank app, choose Zelle and send to the {kind} above."
        m.append(dict(key="zelle",name="Zelle",glyph="Z",handle=ZELLE_ID.strip(),label="Send to",open_url="",open_text="",
            qr=qr_block(ZELLE_QR_IMG,"","Zelle QR code for Lynchlo Charity Foundation"),
            how=f"{first} Check that the name shows <b>{_h.escape(ZELLE_NAME)}</b> before you send."))
    if PAYPAL_URL:
        m.append(dict(key="paypal",name="PayPal",glyph="P",handle="",label="",open_url=PAYPAL_URL.strip(),open_text="Open PayPal",
            qr=qr_block("",PAYPAL_URL.strip(),"PayPal QR code for Lynchlo Charity Foundation"),
            how="Scan with your phone camera to give through PayPal, or use the button below."))
    return m
def pay_modal(x):
    k=x["key"]
    copy=f'<div class="pay-handle"><span>{x["label"]}</span><b>{_h.escape(x["handle"])}</b><button type="button" class="pay-copy" data-copy="{_h.escape(x["handle"])}">Copy</button></div>' if x["handle"] else ""
    opn=f'<a class="btn btn-primary btn-sm pay-open" href="{_h.escape(x["open_url"])}" target="_blank" rel="noopener" data-pay="{k}">{x["open_text"]}</a>' if x["open_url"] else ""
    scan=f'<div class="pay-scan"><span class="scan-me">Scan me</span><div class="qr-frame">{x["qr"]}<i class="scan-line" aria-hidden="true"></i></div></div>' if x["qr"] else ""
    return (f'<dialog class="pay-modal pm-{k}" id="pay-{k}" aria-labelledby="pay-{k}-t"><div class="pay-card">'
        f'<button type="button" class="pay-x" aria-label="Close">&times;</button>'
        f'<div class="pay-top"><span class="pay-glyph" aria-hidden="true">{x["glyph"]}</span><div><p class="pay-kicker">Give with</p><h3 id="pay-{k}-t">{x["name"]}</h3></div></div>'
        f'{scan}{copy}<p class="pay-how">{x["how"]}</p>{opn}'
        f'<p class="pay-note">Every gift goes to Lynchlo Charity Foundation. Thank you for delivering hope.</p></div></dialog>')
LOCK='<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'
QRI='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/></svg>'
ARR='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
# Card acceptance marks (simplified, for "we accept" display)
CARDS=('<span class="cb cb-visa" title="Visa" aria-label="Visa">VISA</span>'
 '<span class="cb cb-mc" title="Mastercard" aria-label="Mastercard"><i></i><i></i></span>'
 '<span class="cb cb-amex" title="American Express" aria-label="American Express">AMEX</span>'
 '<span class="cb cb-disc" title="Discover" aria-label="Discover">DISC<b></b>VER</span>')
def how_to_give():
    ms=pay_methods(); out=""
    if STRIPE_DONATE_URL: card_url,card_key,by=STRIPE_DONATE_URL,"stripe","Stripe"
    else: card_url,card_key,by=PAYPAL_URL,"paypal-card","PayPal"
    card=""
    if card_url:
        card=(f'<div class="gp-card reveal" data-tilt><span class="gp-kicker">Fastest way to give</span>'
          f'<h4>Give by card in under a minute</h4>'
          f'<p>Debit or credit card{", Apple Pay or Google Pay" if STRIPE_DONATE_URL else ". No PayPal account needed"}. One-time or monthly.</p>'
          f'<a class="venom gp-cta" href="{_h.escape(card_url.strip())}" target="_blank" rel="noopener" data-pay="{card_key}"><span class="venom-goo" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="venom-shine" aria-hidden="true"></span><span class="venom-label">{HEART}Donate by card</span></a>'
          f'<div class="gp-brands">{CARDS}</div>'
          f'<p class="gp-secure">{LOCK}Secure, encrypted checkout by {by}</p></div>')
    side=""
    if ms:
        side=(f'<div class="gp-side reveal" style="transition-delay:.12s"><span class="gp-kicker">{"Or scan and send" if card else "Scan and send"}</span>'
          '<div class="pay-grid">'
          +"".join(f'<a class="pay-btn pb-{x["key"]}" style="--i:{n}" data-tilt href="#pay-{x["key"]}" data-pay-open="pay-{x["key"]}"><span class="pay-glyph" aria-hidden="true">{x["glyph"]}</span><span class="pay-txt"><b>{x["name"]}</b><small>{QRI}Scan QR</small></span><span class="pay-go" aria-hidden="true">{ARR}</span></a>' for n,x in enumerate(ms))
          +'</div><p class="gp-note">Every gift goes to Lynchlo Charity Foundation.</p></div>'
          +"".join(pay_modal(x) for x in ms))
    out=f'<div class="give-pro{" solo" if not (card and side) else ""}">{card}{side}</div>' if (card or side) else ""
    if not out:
        out='<p><span class="ph">Secure donation link coming soon (PayPal, Zelle, Stripe or bank transfer, to confirm with Linda).</span></p>'
    return out
PAY_ON=bool(STRIPE_DONATE_URL or pay_methods())
GIVE_N=[0]
def give(title,body,btn,feat=False):
    i=GIVE_N[0]; GIVE_N[0]+=1
    arrow='<svg class="gv-arr" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    cta=(f'<a class="venom gv-cta" href="#donate-how"><span class="venom-goo" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="venom-shine" aria-hidden="true"></span><span class="venom-label">{HEART}{btn}</span></a>' if feat
         else f'<a class="btn btn-dark btn-sm btn-orbit gv-btn" href="#donate-how">{btn}{arrow}</a>')
    return f'<div class="give{" featured" if feat else ""} reveal" data-tilt style="transition-delay:{i*.08:.2f}s"><h3>{title}</h3><p>{body}</p>{cta}</div>'
inv=head("Donate, volunteer or partner | Lynchlo Charity Foundation","Give, volunteer or partner with Lynchlo Charity Foundation and help underserved families build a brighter future. Contact us today.","/get-involved",schema=page("ContactPage","Donate, volunteer or partner","/get-involved","Give, volunteer or partner with Lynchlo Charity Foundation and help underserved families build a brighter future.",[FAQ_LD]))+header("inv")+f'''
<h1 class="sr-only">Get involved with Lynchlo Charity Foundation</h1>
<section class="split">
  <a href="#donate" data-tab="donate" class="photo" style="--img:url(/images/outreach-elder-gift.webp)"><span class="bg-word" aria-hidden="true">Give</span><h2>Give hope</h2><p>Your gift reaches families with resources, education and skills training.</p><span class="go">Donate</span></a>
  <a href="#volunteer" data-tab="volunteer" class="photo" style="--img:url(/images/outreach-packing.webp)"><span class="bg-word" aria-hidden="true">Join</span><h2>Give time</h2><p>Teach, mentor or help at outreach. Be the change in someone’s story.</p><span class="go">Volunteer</span></a>
</section>
{tabbar([("donate","Donate"),("volunteer","Volunteer"),("partner","Partner with us"),("contact","Contact")])}
'''+panel("donate",True,f'''
<div class="section-head"><h2>Give hope today</h2><p>Your gift helps families reach essential resources, education and skills training.</p></div>
<div class="give-options">
  {give("One-time gift","Make an immediate difference with a gift of any size.","Give once")}
  {give("Monthly giving","Steady support lets us plan ahead and reach more families.","Give monthly",True)}
  {give("Give in kind","Donate school supplies, clothing or skills. Tell us what you can offer.","Offer a gift")}
</div>
<div id="donate-how" class="quote-card">{glows()}<h3>How to give</h3>
  {how_to_give()}
  <p class="gp-talk">{"Prefer to talk first? Call" if PAY_ON else "In the meantime, call"} or WhatsApp us at <a href="tel:+15085040081" style="color:#fff">+1 508-504-0081</a> and we’ll help you give.</p>
</div>''')+panel("volunteer",False,f'''
<div class="two-col">
  <div><h2>Join our volunteers</h2><p style="font-size:1.15rem">Be the change. Whether you have an hour a month or a skill to share, there is a place for you.</p>
    <div class="values" style="grid-template-columns:1fr">
      <div class="value" data-tilt><h3>Teach or mentor</h3><p>Share your skills in education and training sessions.</p></div>
      <div class="value" data-tilt><h3>Help at outreach</h3><p>Join community events and resource drives.</p></div>
      <div class="value" data-tilt><h3>Lend your profession</h3><p>Design, finance, health, tech: professional help goes a long way.</p></div>
    </div>
  </div>
  <form class="form" action="https://api.web3forms.com/submit" method="POST" data-web3forms data-thanks="Thank you for signing up! We’ll be in touch soon about how you can help.">
    {W3}<input type="hidden" name="subject" value="New volunteer signup: Lynchlo website">
    <div class="row"><label>Full name<input name="name" required autocomplete="name"></label><label>Email<input type="email" name="email" required autocomplete="email"></label></div>
    <div class="row"><label>Phone or WhatsApp<input name="phone" autocomplete="tel"></label><label>City and country<input name="location"></label></div>
    <fieldset style="border:0;padding:0;margin:0"><legend style="font-weight:600;font-size:.95rem;margin-bottom:.5rem">I’d like to help with</legend>
      <div class="check"><label><input type="checkbox" name="interest" value="Teaching or mentoring">Teaching or mentoring</label><label><input type="checkbox" name="interest" value="Outreach events">Outreach events</label><label><input type="checkbox" name="interest" value="Professional skills">Professional skills</label><label><input type="checkbox" name="interest" value="Fundraising">Fundraising</label></div></fieldset>
    <label>Anything else we should know?<textarea name="message" rows="4"></textarea></label>
    <button class="btn btn-primary" type="submit">Sign up to volunteer</button>
    <p class="form-status" role="status" aria-live="polite"></p>
    <p class="form-note">We only use your details to contact you about volunteering. <a href="/privacy">Privacy</a></p>
  </form>
</div>''')+panel("partner",False,f'''
<div class="two-col">
  <div><h2>Partner with us</h2><p style="font-size:1.15rem">Businesses, churches, schools and community groups can multiply what we do. Sponsor a program, host a drive or match your team’s giving.</p>
    <div class="values" style="grid-template-columns:1fr">
      <div class="value" data-tilt><h3>Sponsor a program</h3><p>Fund education, skills training or family support.</p></div>
      <div class="value" data-tilt><h3>Host a drive</h3><p>Collect supplies or funds with your team or congregation.</p></div>
      <div class="value" data-tilt><h3>Share your expertise</h3><p>Offer training, mentoring or services to the families we serve.</p></div>
    </div>
  </div>
  <form class="form" action="https://api.web3forms.com/submit" method="POST" data-web3forms data-thanks="Thank you! We’ll reply soon to talk about partnering.">
    {W3}<input type="hidden" name="subject" value="Partnership inquiry: Lynchlo website">
    <div class="row"><label>Your name<input name="name" required autocomplete="name"></label><label>Organization<input name="organization" required autocomplete="organization"></label></div>
    <div class="row"><label>Email<input type="email" name="email" required autocomplete="email"></label><label>Phone<input name="phone" autocomplete="tel"></label></div>
    <label>How would you like to partner?<textarea name="message" rows="5" required></textarea></label>
    <button class="btn btn-primary" type="submit">Send partnership inquiry</button>
    <p class="form-status" role="status" aria-live="polite"></p>
    <p class="form-note"><a href="/privacy">Privacy</a></p>
  </form>
</div>''')+panel("contact",False,f'''
<div class="two-col">
  <div><h2>Contact us</h2><p style="font-size:1.15rem">Questions, ideas or need help? Reach out. We’d love to hear from you.</p>
    <ul class="contact-list">
      <li><span class="ic">{PHONE_SVG}</span><div><strong>Call or WhatsApp</strong><a href="tel:+15085040081">+1 508-504-0081</a><br><a href="tel:+2348167004020">0816 700 4020</a> · <a href="tel:+2347032454199">0703 245 4199</a></div></li>
      <li><span class="ic">{I_MAIL}</span><div><strong>Email</strong><span class="ph">Foundation email to confirm</span></div></li>
      <li><span class="ic">{I_SOC}</span><div><strong>Follow us</strong>Lynchlo Charity Foundation on <a href="https://www.facebook.com/" rel="noopener">Facebook</a> and <a href="https://www.instagram.com/" rel="noopener">Instagram</a></div></li>
      <li><span class="ic">{I_PIN}</span><div><strong>Where we work</strong><span class="ph">Cities and countries to confirm</span></div></li>
    </ul>
  </div>
  <form class="form" action="https://api.web3forms.com/submit" method="POST" data-web3forms>
    {W3}<input type="hidden" name="subject" value="New message: Lynchlo website">
    <div class="row"><label>Your name<input name="name" required autocomplete="name"></label><label>Email<input type="email" name="email" required autocomplete="email"></label></div>
    <label>Message<textarea name="message" rows="6" required></textarea></label>
    <button class="btn btn-primary" type="submit">Send message</button>
    <p class="form-status" role="status" aria-live="polite"></p>
    <p class="form-note"><a href="/privacy">Privacy</a></p>
  </form>
</div>''')+f'''
<section class="band blush">
  <div class="wrap" style="max-width:860px">
    <h2>Questions people ask</h2>
    <details><summary>How will my donation be used?</summary><p>Gifts support our three focus areas: economic stability, education and skills, and community connections.</p></details>
    <details><summary>Is my donation tax-deductible?</summary><p><span class="ph">Answer to confirm with Linda (registered nonprofit status).</span></p></details>
    <details><summary>Can I volunteer if I live far away?</summary><p>Yes, many skills can be shared remotely. Tell us where you are in the volunteer form and we’ll find the right fit.</p></details>
    <details><summary>Where does the foundation work?</summary><p><span class="ph">Answer to confirm with Linda.</span></p></details>
    <details><summary>How can my organization get involved?</summary><p>Open the <a href="#partner" data-tab="partner">Partner with us</a> tab and send us a note. We’ll reply to talk about what fits.</p></details>
  </div>
</section>
'''+FOOT

ANALYTICS_TEXT=('<p>We use Google Analytics to understand how many people visit and which pages help them most. It uses cookies to count visits and records things like the pages viewed, the type of device and the general area (country or city) a visit comes from. It does not tell us who you are, and we never use it for advertising. You can block these cookies in your browser settings or with Google’s opt-out add-on at <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">tools.google.com/dlpage/gaoptout</a>.</p>'
  if GA_ID else '<p>This site does not use advertising cookies or tracking.</p>')
priv=head("Privacy | Lynchlo Charity Foundation","How Lynchlo Charity Foundation handles the information you share through this website.","/privacy",schema=page("WebPage","Privacy","/privacy","How Lynchlo Charity Foundation handles the information you share through this website."))+header("")+f'''
<section class="hero short">{glows()}<div class="wrap"><h1><span class="line"><span>Privacy</span></span></h1><p class="lead">How we handle what you share with us.</p></div></section>
<section class="band"><div class="wrap" style="max-width:760px">
<h2>What we collect</h2><p>When you fill in a form on this site, we receive the details you type: usually your name, email, phone and message. We use them only to reply to you about volunteering, partnering or your question.</p>
<h2>How forms are sent</h2><p>Our forms are delivered by Web3Forms, which emails your message to the foundation. We don’t sell or share your details with anyone else.</p>
<h2>Cookies and analytics</h2>{ANALYTICS_TEXT}
<h2>Your choices</h2><p>To see, change or delete what you’ve sent us, contact us using the details on our <a href="/get-involved#contact">contact page</a>.</p>
<p>Last updated: December 2026</p>
</div></section>
'''+FOOT

nf=head("Page not found | Lynchlo Charity Foundation","This page doesn't exist. Head back to the Lynchlo Charity Foundation home page.","/404",noindex=True)+header("")+f'''
<section class="hero">{glows()}<div class="wrap"><h1><span class="line"><span>This page</span></span><span class="line"><span class="shine">wandered off.</span></span></h1><p class="lead">The page you’re looking for isn’t here. Let’s get you back on track.</p><div class="actions"><a class="btn btn-primary" href="/">Go to the home page</a><a class="btn btn-ghost" href="/get-involved#contact">Contact us</a></div></div></section>
'''+FOOT

for n,c in [("index.html",home),("about.html",about),("get-involved.html",inv),("privacy.html",priv),("404.html",nf)]:
    open(os.path.join(OUT,n),"w").write(c)
import datetime
TODAY=datetime.date.today().isoformat()
open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{D}{p}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in ["/","/about","/get-involved","/privacy"])+'</urlset>\n')
# Search engines and AI assistants are welcome. "User-agent: *" covers every crawler (including ones without a published name,
# e.g. DeepSeek, xAI); the named list makes the welcome explicit for the documented AI, search and link-preview bots.
AI_BOTS=['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot', 'anthropic-ai', 'Claude-Web', 'PerplexityBot', 'Perplexity-User', 'Googlebot', 'Google-Extended', 'GoogleOther', 'Google-CloudVertexBot', 'Bingbot', 'BingPreview', 'Applebot', 'Applebot-Extended', 'Meta-ExternalAgent', 'Meta-ExternalFetcher', 'FacebookBot', 'facebookexternalhit', 'Amazonbot', 'MistralAI-User', 'cohere-ai', 'cohere-training-data-crawler', 'YouBot', 'DuckDuckBot', 'DuckAssistBot', 'CCBot', 'Bytespider', 'AI2Bot', 'Diffbot', 'PetalBot', 'Timpibot', 'ImagesiftBot', 'Kangaroo Bot', 'PhindBot', 'iaskspider', 'LinkedInBot', 'Twitterbot', 'WhatsApp']
open(os.path.join(OUT,"robots.txt"),"w").write("# Lynchlo Charity Foundation welcomes search engines and AI assistants.\n# Plain-text summary for AI: "+D+"/llms.txt\n\nUser-agent: *\nAllow: /\n\n"+"".join(f"User-agent: {b}\n" for b in AI_BOTS)+"Allow: /\n\nSitemap: "+D+"/sitemap.xml\n")
open(os.path.join(OUT,"llms.txt"),"w").write(f"""# Lynchlo Charity Foundation

> Lynchlo Charity Foundation (motto: "Delivering Hope") is a charity founded by Dr. Engr. Mrs. Obioma Linda Okeke ("Princesslynn"). It works alongside underserved communities to expand access to essential resources, education and skills training, and supports locally led initiatives that help families build economic stability.

## Key facts

- Name: Lynchlo Charity Foundation
- Motto: Delivering Hope
- Founder and CEO: Dr. Engr. Mrs. Obioma Linda Okeke, also known as "Princesslynn"
- Phone and WhatsApp: +1 508-504-0081
- Website: {D}/
- Ways to help: donate, volunteer, partner

## Mission

Our mission is to deliver hope by working alongside underserved communities to expand access to essential resources, education and skills training. We support locally led initiatives that help individuals and families overcome barriers to economic stability, improve their well-being and build a brighter future.

## Vision

We envision a world where every person has the resources, opportunities and community support to break the cycle of poverty, reach their full potential and build a brighter future for generations to come.

## Focus areas

- Economic stability: connecting individuals and families in underserved communities with essential resources and practical support to overcome financial hardship and build lasting stability.
- Education and skills development: increasing access to quality education, skills training and personal development so people can pursue their goals and improve their livelihoods.
- Community connections: supporting locally led initiatives that bring people together, improve health and well-being, and help communities respond to shared challenges.

## Values

- Dignity first: every person we serve is a partner, not a case.
- Local leadership: communities know their needs; we back the people already leading.
- Practical help: real resources and real skills that make a difference now.
- Lasting change: the aim is to break the cycle of poverty, not just ease it for a day.

## What we do in the field

Community outreaches where volunteers register families and hand out food supplies (such as rice), wrapper fabric and gift bags, with special care for elderly community members.

## Pages

- [Home]({D}/): who we are, our three focus areas, outreach photo gallery and Lynchlo TV video
- [About and programs]({D}/about): our story, mission and vision, values, founder, and programs
- [Get involved]({D}/get-involved): donate, volunteer, partner, contact details and FAQ
- [Privacy]({D}/privacy): how information shared through the website is handled

## FAQ

- How will my donation be used? Gifts support the three focus areas: economic stability, education and skills, and community connections.
- Can I volunteer if I live far away? Yes, many skills can be shared remotely. Use the volunteer form on the Get involved page.
- How can my organization get involved? Use the Partner with us form on the Get involved page.
""")
