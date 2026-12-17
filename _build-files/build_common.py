import json
SITE='https://www.twineagleoftexasoutdoors.com'
PHONE='214.584.4336'; TEL='+12145844336'; EMAIL='twineaglesales@hotmail.com'
FB='https://www.facebook.com/Twin-Eagle-Outdoors-212675142079996/'
I={
'arrow':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 12h16M14 6l6 6-6 6"/></svg>',
'left':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M20 12H4M10 6l-6 6 6 6"/></svg>',
'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>',
'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3 6 9 7 9-7"/></svg>',
'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
'clock':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
'fb':'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8z"/></svg>',
'zoom':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5M11 8v6M8 11h6"/></svg>',
'close':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 5l14 14M19 5 5 19"/></svg>',
'sun':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 40h36M10 40V18l14-10 14 10v22M10 24h28M17 24v16M24 24v16M31 24v16"/></svg>',
'screen':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="8" width="34" height="32"/><path d="M7 16h34M15 16v24M23 16v24M31 16v24M7 24h34M7 32h34" opacity=".55"/></svg>',
'brick':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 10h36v28H6zM6 19h36M6 28h36M18 10v9M30 10v9M12 19v9M24 19v9M36 19v9M18 28v10M30 28v10"/></svg>',
'fence':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M8 42V12l3-4 3 4v30M20 42V12l3-4 3 4v30M32 42V12l3-4 3 4v30M4 20h40M4 34h40"/></svg>',
}
NAV=[('index.html','Home'),('about.html','About'),('gallery.html','Gallery'),('contact.html','Contact')]
def head(title,desc,path,extra='',og_img='assets/img/og-image.jpg'):
    url=SITE+'/'+('' if path=='index.html' else path)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="Twin Eagle Outdoors">
<meta name="geo.region" content="US-TX">
<meta name="geo.placename" content="Dallas-Fort Worth">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#121214">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Twin Eagle Outdoors">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Covered outdoor living space with stone fireplace and outdoor kitchen built by Twin Eagle Outdoors">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/{og_img}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600&family=Oswald:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css">
{extra}
</head>
'''
def header(cur):
    AC=' aria-current="page"'
    links=''.join(f'<li><a href="{h}"{AC if h==cur else ""}>{t}</a></li>' for h,t in NAV)
    mlinks=''.join(f'<a class="m-link" href="{h}"{AC if h==cur else ""}>{t}</a>' for h,t in NAV)
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="index.html" aria-label="Twin Eagle Outdoors home"><img src="assets/img/site/logo-white.png" alt="Twin Eagle Outdoors" width="280" height="94"></a>
    <nav aria-label="Main"><ul class="nav-links">{links}</ul></nav>
    <div class="nav-cta">
      <a class="nav-phone" href="tel:{TEL}">{I['phone']}{PHONE}</a>
      <a class="btn btn-gold" href="contact.html">Free Estimate</a>
      <button class="menu-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu">
  {mlinks}
  <div class="m-foot"><span>Call for a free estimate</span><a href="tel:{TEL}">{PHONE}</a><span>{EMAIL}</span></div>
</div>
<main id="main">
'''
def cta(img='assets/img/site/cedar-pavilion-wide.jpg'):
    return f'''<section class="cta grain">
  <div class="hero-media" data-parallax=".18"><img src="{img}" alt="" loading="lazy"></div>
  <div class="wrap reveal">
    <span class="eyebrow">Free On-Site Estimates</span>
    <h2>Let's build the backyard you've been picturing.</h2>
    <p>Tell us what you have in mind and we'll come out, measure, talk through materials and give you a clear, detailed estimate. No pressure, no guesswork.</p>
    <a class="big-phone" href="tel:{TEL}">{PHONE}</a>
    <div class="actions">
      <a class="btn btn-gold" href="contact.html">Request Your Estimate {I['arrow']}</a>
      <a class="btn btn-ghost" href="gallery.html">Browse Our Work</a>
    </div>
  </div>
</section>
'''
def footer(scripts=''):
    return f'''</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <img src="assets/img/site/logo-white.png" alt="Twin Eagle Outdoors" width="280" height="94" loading="lazy">
        <p>Custom pergolas, pavilions, patios and cedar construction for Dallas-Fort Worth homeowners who want it built right. Owner-led by Benito Hernandez with 20 years in the trade.</p>
        <div class="social"><a href="{FB}" target="_blank" rel="noopener" aria-label="Twin Eagle Outdoors on Facebook">{I['fb']}</a><a href="tel:{TEL}" aria-label="Call Twin Eagle Outdoors">{I['phone']}</a><a href="mailto:{EMAIL}" aria-label="Email Twin Eagle Outdoors">{I['mail']}</a></div>
      </div>
      <div>
        <h4>Services</h4>
        <ul><li><a href="gallery.html#pergolas">Custom Pergolas</a></li><li><a href="gallery.html#pavilions">Cedar Pavilions</a></li><li><a href="gallery.html#patios">Patios &amp; Outdoor Living</a></li><li><a href="gallery.html#pavilions">Patio Roofing &amp; Covers</a></li><li><a href="gallery.html#screens">Screens &amp; Sunrooms</a></li><li><a href="gallery.html#fences">Fences &amp; Gates</a></li></ul>
      </div>
      <div>
        <h4>Service Area</h4>
        <ul><li>Dallas &amp; Fort Worth</li><li>Southlake &amp; Colleyville</li><li>Frisco, Plano &amp; McKinney</li><li>Aledo &amp; Weatherford</li><li>Granbury &amp; Cleburne</li><li><a href="contact.html#service-area">Up to 1 hour from DFW</a></li></ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="contact.html">Request a Free Estimate</a></li></ul>
      </div>
    </div>
    <div class="foot-bottom"><span>&copy; <span data-year>2026</span> Twin Eagle Outdoors. All rights reserved.</span><span>Pergola &amp; Outdoor Living Contractor | Dallas-Fort Worth, Texas</span></div>
  </div>
</footer>
<a class="mobile-call" href="tel:{TEL}">{I['phone']} Call {PHONE}</a>
<script src="assets/js/main.js" defer></script>
{scripts}
</body>
</html>
'''
SCHEMA={
 "@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":SITE+"/#business",
 "name":"Twin Eagle Outdoors","url":SITE+"/","logo":SITE+"/assets/img/site/logo-gold.png","image":SITE+"/assets/img/og-image.jpg",
 "telephone":"+1-214-584-4336","email":EMAIL,"priceRange":"$$$",
 "description":"Custom pergolas, cedar pavilions, patios, patio roofing, outdoor living spaces, screens and sunrooms across Dallas-Fort Worth.",
 "founder":{"@type":"Person","name":"Benito Hernandez","jobTitle":"Owner"},
 "address":{"@type":"PostalAddress","addressRegion":"TX","addressCountry":"US","addressLocality":"Dallas-Fort Worth"},
 "areaServed":{"@type":"GeoCircle","geoMidpoint":{"@type":"GeoCoordinates","latitude":32.80,"longitude":-97.05},"geoRadius":"100000"},
 "sameAs":[FB],
 "hasOfferCatalog":{"@type":"OfferCatalog","name":"Outdoor Construction Services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n}} for n in ["Custom Pergolas","Cedar Pavilions","Patios and Concrete","Cedar Construction","Patio Roofing","Sunrooms and Glass Enclosures","Aluminum Screens","Masonry and Outdoor Kitchens","Fences and Gates"]]}
}
def ldjson(o): return '<script type="application/ld+json">'+json.dumps(o,separators=(',',':'))+'</script>'
