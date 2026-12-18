import json, sys
sys.path.insert(0,'_build-files')
from build_common import *
G=json.load(open('_build-files/gallery.json'))
LABEL={'pergolas':'Pergolas','pavilions':'Pavilions & Cedar Covers','patios':'Patios, Decks & Outdoor Living','aluminum':'Aluminum Covers','screens':'Screens & Enclosures','fences':'Fences & Gates'}
def gi(slug): return next(g for g in G if slug in g['src'])
A=I['arrow']

def area_block(heading_tag='h2'):
    return f'''<div class="area">
    <div class="radar-wrap reveal-img" id="radar"></div>
    <div class="reveal">
      <span class="eyebrow">Service Area</span>
      <{heading_tag}>All of DFW, plus up to an hour beyond.</{heading_tag}>
      <p class="lead">Based in the Dallas-Fort Worth Metroplex, we build across Tarrant, Dallas, Collin, Denton, Parker, Johnson, Hood, Ellis and Rockwall counties. For the right project, Benito and his crew will drive up to an hour from DFW.</p>
      <form class="checker" id="area-check" autocomplete="off">
        <label for="area-input">Do you serve my city?</label>
        <div class="checker-row"><input id="area-input" type="text" placeholder="Type your city, e.g. Southlake" aria-describedby="area-result"><button type="submit">Check</button></div>
      </form>
      <div class="checker-result" id="area-result" aria-live="polite">Popular areas we build in:</div>
      <div class="chips"></div>
      <div class="legend"><span><i style="background:var(--gold)"></i>Major hubs</span><span><i style="background:var(--cream)"></i>Communities we serve</span><span><i style="border:1px solid var(--gold)"></i>1-hour drive edge</span></div>
    </div>
  </div>'''

# ---------------- HOME ----------------
proj=[('outdoor-living-fireplace-kitchen-night','Outdoor Living','Fireplace & Kitchen Pavilion'),('stained-cedar-pergola-brick-home','Pergola','Stained Cedar Pergola'),('freestanding-cedar-pavilion-carport','Pavilion','Freestanding Cedar Pavilion'),('cedar-pergola-pool-outdoor-kitchen','Pergola','Poolside Kitchen Pergola'),('flagstone-patio-stone-kitchen','Patio & Masonry','Flagstone Patio & Stone Kitchen'),('gabled-cedar-pavilion-driveway','Cedar Construction','Gabled Timber Truss Pavilion'),('wraparound-cedar-pergola','Pergola','Wraparound Cedar Pergola')]
projhtml=''.join(f'<figure class="proj"><a href="gallery.html" aria-label="View {t} in the gallery"><img src="{gi(s)["thumb"]}" alt="{gi(s)["alt"]}" loading="lazy"></a><figcaption><small>{c}</small>{t}</figcaption></figure>' for s,c,t in proj)
marq=''.join(f'<span>{w}</span>' for w in ['Pergolas','Pavilions','Patios','Cedar','Masonry','Concrete','Metal','Roofing']*2)
home=head('Twin Eagle Outdoors | Custom Pergolas, Pavilions & Patios in Dallas-Fort Worth',
 'Custom pergolas, cedar pavilions, patios, patio roofing and outdoor living spaces built by Twin Eagle Outdoors. 20 years of craftsmanship serving Dallas-Fort Worth. Free estimates.',
 'index.html', ldjson(SCHEMA)+'\n<link rel="preload" as="image" href="assets/img/site/hero-outdoor-living-night.jpg" imagesrcset="assets/img/site/hero-outdoor-living-night-mobile.jpg 1200w, assets/img/site/hero-outdoor-living-night.jpg 2500w" imagesizes="100vw">')
home+=header('index.html')+f'''
<section class="hero grain">
  <div class="hero-media" data-parallax=".25">
    <img src="assets/img/site/hero-outdoor-living-night.jpg" srcset="assets/img/site/hero-outdoor-living-night-mobile.jpg 1200w, assets/img/site/hero-outdoor-living-night.jpg 2500w" sizes="100vw" alt="Covered outdoor living space with stone fireplace, cedar beams and outdoor kitchen lit up at night beside a pool" fetchpriority="high">
  </div>
  <div class="wrap hero-inner">
    <span class="eyebrow">Dallas-Fort Worth Outdoor Construction</span>
    <h1><span class="line"><span>Outdoor living,</span></span><span class="line"><span>crafted to</span></span><span class="line"><span class="gold">last.</span></span></h1>
    <p class="lead">Twin Eagle Outdoors designs and builds custom pergolas, cedar pavilions, patios and complete outdoor living spaces for Dallas-Fort Worth homeowners. Twenty years of craftsmanship, owner-led on every project.</p>
    <div class="hero-actions">
      <a class="btn btn-gold" href="contact.html">Get a Free Estimate {A}</a>
      <a class="btn btn-ghost" href="gallery.html">View Our Work</a>
    </div>
    <div class="hero-stats">
      <div><strong data-count="20">20</strong><span>Years in the Trade</span></div>
      <div><strong>1 HR</strong><span>Service Radius from DFW</span></div>
      <div><strong data-count="4">4</strong><span>Core Trades</span></div>
      <div><strong>Free</strong><span>On-Site Estimates</span></div>
    </div>
  </div>
  <div class="scroll-cue">Scroll</div>
</section>

<section class="section section-dark">
  <div class="wrap split">
    <div class="stack">
      <div class="a reveal-img"><img src="assets/img/site/benito-hernandez-owner.jpg" alt="Benito Hernandez, owner of Twin Eagle Outdoors, on a cedar pergola job site" loading="lazy" style="object-position:50% 20%"></div>
      <div class="b reveal-img reveal-d2"><img src="assets/img/site/truss-detail.jpg" alt="Exposed cedar truss with custom steel bracket" loading="lazy"></div>
      <div class="badge reveal reveal-d3"><strong>20</strong>Years of<br>Craftsmanship</div>
    </div>
    <div>
      <span class="eyebrow reveal">Who We Are</span>
      <h2 class="reveal">Craftsmanship you can feel in every beam.</h2>
      <p class="lead reveal reveal-d1">For two decades, owner Benito Hernandez has been building outdoor spaces that North Texas families actually live in: shaded pergolas for summer evenings, cedar pavilions for game day, and stone and concrete patios made for hosting.</p>
      <p class="reveal reveal-d2">Twin Eagle Outdoors works in wood, masonry, concrete and metal, which means one experienced crew can take your project from footings to the final coat of stain. No hand-offs, no finger pointing, just solid work with clean, intentional details.</p>
      <ul class="checks reveal reveal-d2">
        <li>Owner involved from start to finish</li><li>Premium cedar, stone and steel</li>
        <li>Engineered for North Texas weather</li><li>Clear, detailed written estimates</li>
        <li>Clean, respectful job sites</li><li>Designed around your home</li>
      </ul>
      <div class="signature reveal reveal-d3"><img class="avatar" src="assets/img/site/benito-hernandez-avatar.jpg" alt="Benito Hernandez" width="64" height="64" loading="lazy"><div><strong>Benito Hernandez</strong><span>Owner, Twin Eagle Outdoors</span></div></div>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marq}</div></div>

<section class="section">
  <div class="wrap">
    <div class="head">
      <div><span class="eyebrow reveal">What We Build</span><h2 class="reveal">Outdoor spaces worth coming home to.</h2></div>
      <p class="reveal reveal-d1">From a single cedar pergola to a full backyard transformation, every project is custom designed, built by our own crew and finished to a standard we're proud to put our name on.</p>
    </div>
    <div class="services">
      <article class="svc wide reveal"><img src="assets/img/site/pergola-pool.jpg" alt="Custom stained cedar pergola shading a poolside patio" loading="lazy"><div class="svc-body"><span class="svc-num">01</span><h3>Custom Pergolas</h3><div class="svc-line"></div><p>Freestanding and attached pergolas in cedar, steel and aluminum, sized and stained to complement your home. The ideal balance of shade, structure and open sky.</p></div></article>
      <article class="svc wide reveal reveal-d1"><img src="assets/img/site/cedar-pavilion-wide.jpg" alt="Freestanding cedar pavilion with exposed timber trusses" loading="lazy"><div class="svc-body"><span class="svc-num">02</span><h3>Cedar Pavilions</h3><div class="svc-line"></div><p>Gabled and hip-roof pavilions with exposed timber trusses, tongue and groove ceilings, lighting and fans. A true outdoor room built for year-round living.</p></div></article>
      <article class="svc reveal"><img src="assets/img/site/flagstone-patio-wide.jpg" alt="Flagstone patio with stone seat wall and outdoor kitchen" loading="lazy"><div class="svc-body"><span class="svc-num">03</span><h3>Patios &amp; Concrete</h3><div class="svc-line"></div><p>Concrete, flagstone and pavers, plus seat walls, steps and outdoor kitchens that pull your whole backyard together.</p></div></article>
      <article class="svc reveal reveal-d1"><img src="assets/img/site/deck-wide.jpg" alt="Custom cedar deck with railing wrapping a backyard" loading="lazy"><div class="svc-body"><span class="svc-num">04</span><h3>Cedar Construction</h3><div class="svc-line"></div><p>Decks, built-in benches, privacy walls and custom millwork in premium cedar, built tight and finished to age beautifully.</p></div></article>
      <article class="svc reveal reveal-d2"><img src="assets/img/site/cedar-ceiling.jpg" alt="Patio roof with tongue and groove cedar ceiling and fan" loading="lazy"><div class="svc-body"><span class="svc-num">05</span><h3>Patio Roofing</h3><div class="svc-line"></div><p>Shingle and metal roofed patio covers tied cleanly into your existing roofline, with cedar ceilings and proper drainage.</p></div></article>
    </div>
    <div class="mini-services reveal">
      <div class="mini">{I['sun']}<h4>Sunrooms &amp; Glass Rooms</h4><p>Enclosed glass patios and sunrooms you can enjoy in every season.</p></div>
      <div class="mini">{I['screen']}<h4>Aluminum Screens</h4><p>Screened patios and enclosures that keep the breeze and lose the bugs.</p></div>
      <div class="mini">{I['brick']}<h4>Masonry &amp; Kitchens</h4><p>Stone fireplaces, seat walls and outdoor kitchens built to anchor the space.</p></div>
      <div class="mini">{I['fence']}<h4>Fences &amp; Gates</h4><p>Board on board cedar, steel posts and custom gates with real presence.</p></div>
    </div>
  </div>
</section>

<section class="band">
  <div class="hero-media" data-parallax=".3"><img src="assets/img/site/cedar-pavilion-patio.jpg" alt="" loading="lazy"></div>
  <div class="wrap reveal">
    <img class="mark" src="assets/img/site/eagle-mark-gold.png" alt="" width="64" height="72">
    <blockquote>Built with <em>Texas pride.</em> Engineered for Texas weather.</blockquote>
  </div>
</section>

<section class="section section-mid">
  <div class="wrap">
    <div class="head">
      <div><span class="eyebrow reveal">How We Work</span><h2 class="reveal">A straightforward process, start to finish.</h2></div>
      <p class="reveal reveal-d1">Building something this personal should feel easy. Here's what working with Twin Eagle Outdoors looks like.</p>
    </div>
    <div class="process">
      <div class="step reveal"><div class="step-dot">01</div><h3>Consultation</h3><p>We meet at your home, learn how you want to use the space and take precise measurements.</p></div>
      <div class="step reveal reveal-d1"><div class="step-dot">02</div><h3>Design &amp; Estimate</h3><p>You get a clear scope, material options and a detailed written estimate. No vague numbers.</p></div>
      <div class="step reveal reveal-d2"><div class="step-dot">03</div><h3>Build</h3><p>Our crew builds with care, keeps the site clean and keeps you updated along the way.</p></div>
      <div class="step reveal reveal-d3"><div class="step-dot">04</div><h3>Walkthrough</h3><p>We walk the finished project together and we're not done until you love it.</p></div>
    </div>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap">
    <div class="head">
      <div><span class="eyebrow reveal">Featured Projects</span><h2 class="reveal">Recent work around the Metroplex.</h2></div>
      <div class="scroller-nav reveal" data-scroller="proj-track"><button data-dir="prev" aria-label="Previous projects">{I['left']}</button><button data-dir="next" aria-label="Next projects">{A}</button></div>
    </div>
    <div class="projects reveal" id="proj-track">{projhtml}</div>
    <p style="margin-top:34px"><a class="link-arrow" href="gallery.html">See the full gallery {A}</a></p>
  </div>
</section>

<section class="section" id="service-area">
  <div class="wrap">{area_block()}</div>
</section>
'''+cta()+footer('<script src="assets/js/radar.js" defer></script>')
open('index.html','w').write(home)

# ---------------- ABOUT ----------------
about=head('About Twin Eagle Outdoors | Benito Hernandez, 20 Years Building in DFW',
 'Meet Benito Hernandez and Twin Eagle Outdoors: 20 years building custom pergolas, cedar pavilions, patios and outdoor living spaces across Dallas-Fort Worth in wood, masonry, concrete and metal.',
 'about.html', ldjson({"@context":"https://schema.org","@type":"AboutPage","name":"About Twin Eagle Outdoors","url":SITE+"/about.html","mainEntity":{"@id":SITE+"/#business"}}))
about+=header('about.html')+f'''
<section class="page-hero grain">
  <div class="hero-media" data-parallax=".25"><img src="assets/img/site/cedar-pavilion-patio.jpg" alt="Gabled cedar pavilion over a covered patio" fetchpriority="high"></div>
  <div class="wrap hero-inner">
    <div class="crumbs"><a href="index.html">Home</a> / About</div>
    <span class="eyebrow">About Twin Eagle Outdoors</span>
    <h1>Twenty years of building it right.</h1>
    <p class="lead">An owner-led outdoor construction company serving Dallas-Fort Worth homeowners who care about how things are made.</p>
  </div>
</section>

<section class="section section-dark">
  <div class="wrap split">
    <div>
      <span class="eyebrow reveal">Our Story</span>
      <h2 class="reveal">Built on hard work, honest pricing and real craftsmanship.</h2>
      <p class="lead reveal reveal-d1">Benito Hernandez has spent the last 20 years building outdoor spaces across North Texas. Along the way he's framed hundreds of beams, poured countless yards of concrete and learned exactly what it takes for a structure to stand up to Texas sun, wind and storms.</p>
      <p class="reveal reveal-d2">Twin Eagle Outdoors is the result: a company built around doing the work the right way, even when no one is looking. Benito stays personally involved in every project, from the first walk around your backyard to the final walkthrough, so the person who quotes your job is the same person who makes sure it's built to spec.</p>
      <p class="reveal reveal-d2">Our clients are homeowners who see their backyard as an extension of their home. They want premium materials, thoughtful design and a contractor who shows up, communicates and finishes strong. That's exactly who we build for.</p>
      <div class="counter-row reveal reveal-d3">
        <div class="counter"><strong data-count="20">20</strong><span>Years Experience</span></div>
        <div class="counter"><strong data-count="60" data-suffix="+">60+</strong><span>Mile Service Radius</span></div>
        <div class="counter"><strong data-count="9">9</strong><span>Specialties</span></div>
      </div>
    </div>
    <div class="stack">
      <div class="a reveal-img"><img src="assets/img/site/pavilion-deck.jpg" alt="Gabled cedar pavilion over a stained wood deck" loading="lazy"></div>
      <div class="b reveal-img reveal-d2"><img src="assets/img/site/cedar-ceiling.jpg" alt="Tongue and groove cedar patio ceiling" loading="lazy"></div>
      <div class="badge reveal reveal-d3"><strong>DFW</strong>Owner-Led<br>Since Day One</div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head center"><span class="eyebrow reveal">What We Stand For</span><h2 class="reveal">The Twin Eagle standard.</h2></div>
    <div class="values">
      <div class="value reveal"><div class="n">01</div><h3>Craft First</h3><p>Square cuts, tight joints, hidden fasteners where it counts. The details are the difference between built and well built.</p></div>
      <div class="value reveal reveal-d1"><div class="n">02</div><h3>Premium Materials</h3><p>Select cedar, quality stone, properly reinforced concrete and powder coated metal, chosen to look great for decades.</p></div>
      <div class="value reveal reveal-d2"><div class="n">03</div><h3>Straight Talk</h3><p>Clear scopes, written estimates and honest timelines. You always know what you're getting and when.</p></div>
      <div class="value reveal reveal-d3"><div class="n">04</div><h3>Respect Your Home</h3><p>Protected landscaping, tidy work areas and a crew that treats your property like their own.</p></div>
    </div>
  </div>
</section>

<section class="band">
  <div class="hero-media" data-parallax=".3"><img src="assets/img/site/pergola-pool-kitchen.jpg" alt="" loading="lazy"></div>
  <div class="wrap reveal"><img class="mark" src="assets/img/site/eagle-mark-gold.png" alt="" width="64" height="72"><blockquote>If it lives outdoors, <em>we can build it.</em></blockquote></div>
</section>

<section class="section section-dark">
  <div class="wrap">
    <div class="head">
      <div><span class="eyebrow reveal">Four Trades, One Crew</span><h2 class="reveal">Wood. Masonry. Concrete. Metal.</h2></div>
      <p class="reveal reveal-d1">Because we work across all four, your pergola, patio, fireplace and roof tie-in are planned together and built by the same team, so everything fits and finishes as one.</p>
    </div>
    <div class="materials">
      <div class="material reveal"><h3>Wood</h3><p>Cedar pergolas, pavilions, decks, ceilings, benches and fences, stained and sealed for lasting color.</p></div>
      <div class="material reveal reveal-d1"><h3>Masonry</h3><p>Stone fireplaces, columns, seat walls and outdoor kitchens that give your space a solid, permanent feel.</p></div>
      <div class="material reveal reveal-d2"><h3>Concrete</h3><p>New patios, extensions, footings and walkways, formed and finished for strength and a clean look.</p></div>
      <div class="material reveal reveal-d3"><h3>Metal</h3><p>Aluminum covers and screens, steel brackets, posts and accents for strength with a modern edge.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="owner-card reveal">
      <img class="ghost" src="assets/img/site/eagle-mark-gold.png" alt="">
      <div class="owner-split">
      <figure class="owner-photo reveal-img"><div class="frame"><img src="assets/img/site/benito-hernandez-owner.jpg" alt="Benito Hernandez, owner of Twin Eagle Outdoors, standing in front of a cedar pergola build with his crew" loading="lazy"></div><figcaption><strong>Benito Hernandez</strong>Owner &amp; Builder</figcaption></figure>
      <div>
      <span class="eyebrow">Owner-Led</span>
      <h2 style="max-width:18ch">When you hire Twin Eagle, you get Benito.</h2>
      <p class="lead">There's no sales team and no revolving door of subcontractors. Benito Hernandez walks your property, designs the plan with you, prices it honestly and stays on top of the build until the last board is stained. It's the way he has worked for 20 years, and it's why so much of our business comes from referrals.</p>
      <a class="btn btn-gold" href="contact.html">Schedule Your Consultation {A}</a>
      </div>
      </div>
    </div>
  </div>
</section>
'''+cta('assets/img/site/flagstone-patio-wide.jpg')+footer()
open('about.html','w').write(about)

# ---------------- GALLERY ----------------
order=[]; buckets={k:[g for g in G if g['cat']==k] for k in LABEL}
while any(buckets.values()):
    for k in ['pergolas','pavilions','patios','aluminum','screens','fences']:
        if buckets[k]: order.append(buckets[k].pop(0))
tiles=''.join(f'<figure class="tile" data-cat="{g["cat"]}" data-label="{LABEL[g["cat"]]}" data-full="{g["src"]}" tabindex="0" role="button" aria-label="Open larger image: {g["alt"]}"><img src="{g["thumb"]}" alt="{g["alt"]}" width="{min(760,g["w"])}" height="{round(min(760,g["w"])*g["h"]/g["w"])}" loading="lazy"><span class="zoom">{I["zoom"]}</span><figcaption class="cap"><small>{LABEL[g["cat"]]}</small><span>{g["alt"]}</span></figcaption></figure>' for g in order)
counts={k:sum(1 for g in G if g['cat']==k) for k in LABEL}
filters=f'<button class="active" data-filter="all">All<sup>{len(G)}</sup></button>'+''.join(f'<button data-filter="{k}">{v}<sup>{counts[k]}</sup></button>' for k,v in LABEL.items())
gallery=head('Project Gallery | Pergolas, Pavilions & Patios in DFW | Twin Eagle Outdoors',
 'Browse custom pergolas, cedar pavilions, patios, decks, aluminum patio covers, screened rooms and fences built by Twin Eagle Outdoors across Dallas-Fort Worth.',
 'gallery.html', ldjson({"@context":"https://schema.org","@type":"ImageGallery","name":"Twin Eagle Outdoors Project Gallery","url":SITE+"/gallery.html","image":[SITE+'/'+g['src'] for g in order[:20]]}))
gallery+=header('gallery.html')+f'''
<section class="page-hero grain">
  <div class="hero-media" data-parallax=".25"><img src="assets/img/site/cedar-pavilion-wide.jpg" alt="Freestanding cedar pavilion with exposed timber trusses" fetchpriority="high"></div>
  <div class="wrap hero-inner">
    <div class="crumbs"><a href="index.html">Home</a> / Gallery</div>
    <span class="eyebrow">Our Work</span>
    <h1>Built across the Metroplex.</h1>
    <p class="lead">A look at pergolas, pavilions, patios, screens and cedar work we've built for homeowners throughout Dallas-Fort Worth. Filter by project type and tap any photo to view it larger.</p>
  </div>
</section>
<section class="section section-dark" style="padding-top:70px">
  <div class="wrap">
    <div class="filters" role="toolbar" aria-label="Filter projects by type">{filters}</div>
    <div class="masonry">{tiles}</div>
  </div>
</section>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Project image viewer">
  <span class="lb-count"></span>
  <button class="lb-btn lb-close" aria-label="Close">{I['close']}</button>
  <button class="lb-btn lb-prev" aria-label="Previous image">{I['left']}</button>
  <div class="lb-stage"><img src="" alt=""><div class="lb-cap"></div></div>
  <button class="lb-btn lb-next" aria-label="Next image">{A}</button>
</div>
'''+cta('assets/img/site/pergola-pool-kitchen.jpg')+footer('<script src="assets/js/gallery.js" defer></script>')
open('gallery.html','w').write(gallery)

# ---------------- CONTACT ----------------
faqs=[
 ('What areas do you serve?','We build throughout the Dallas-Fort Worth Metroplex, including Fort Worth, Dallas, Southlake, Colleyville, Keller, Frisco, Plano, McKinney, Aledo and Weatherford. For the right project we travel up to about an hour from DFW, reaching places like Granbury, Denton, Waxahachie, Rockwall and Cleburne.'),
 ('How much does a custom pergola or pavilion cost?','Every project is custom, so pricing depends on size, materials, roof type, electrical, and site conditions. We provide a free on-site consultation and a detailed written estimate so you know exactly what is included before any work begins.'),
 ('What materials do you work with?','We build in cedar and other premium woods, natural and cultured stone, concrete, aluminum and steel. Because we work across wood, masonry, concrete and metal, one crew can handle your entire project.'),
 ('Can you match my existing roof and brick?','Yes. Our patio roofs and pavilions are designed to tie into your home\'s roofline and we select shingles, metal, stone and stain colors to complement your existing exterior.'),
 ('How long does a project take?','Many pergolas are completed in a matter of days, while larger pavilions, patio roofs and full outdoor living builds typically take a few weeks depending on scope and weather. We will give you a timeline with your estimate.'),
 ('Do you build sunrooms and screened patios?','Yes. We build enclosed glass patios, sunrooms and aluminum screened enclosures so you can enjoy your outdoor space in every season.'),
]
faqhtml=''.join(f'<details class="reveal"><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)
faqld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
types=['Pergola','Pavilion','Patio or Concrete','Cedar Construction','Patio Roofing','Sunroom or Glass Room','Aluminum Screens','Masonry or Outdoor Kitchen','Fence or Gate','Something Else']
pills=''.join(f'<label><input type="checkbox" name="project_type" value="{t}"><span>{t}</span></label>' for t in types)
contact=head('Contact Twin Eagle Outdoors | Free Estimates in Dallas-Fort Worth',
 'Request a free estimate for a custom pergola, cedar pavilion, patio, patio roof, sunroom or outdoor living space. Twin Eagle Outdoors serves DFW and up to one hour beyond. Call 214.584.4336.',
 'contact.html', ldjson(faqld)+ldjson({"@context":"https://schema.org","@type":"ContactPage","name":"Contact Twin Eagle Outdoors","url":SITE+"/contact.html","mainEntity":{"@id":SITE+"/#business"}}))
contact+=header('contact.html')+f'''
<section class="page-hero grain">
  <div class="hero-media" data-parallax=".25"><img src="assets/img/site/flagstone-patio-wide.jpg" alt="Flagstone patio with stone outdoor kitchen and cedar ceiling" fetchpriority="high"></div>
  <div class="wrap hero-inner">
    <div class="crumbs"><a href="index.html">Home</a> / Contact</div>
    <span class="eyebrow">Free Estimates</span>
    <h1>Let's talk about your project.</h1>
    <p class="lead">Share a few details and we'll reach out to schedule a free on-site consultation. Prefer to talk now? Call <a class="gold" href="tel:{TEL}">{PHONE}</a>.</p>
  </div>
</section>
<section class="section section-dark" style="padding-top:80px">
  <div class="wrap contact-grid">
    <form class="form reveal" name="estimate" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="company">
      <input type="hidden" name="form-name" value="estimate">
      <p class="hp"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
      <h2 style="font-size:clamp(1.8rem,3vw,2.4rem)">Request a free estimate</h2>
      <p style="color:var(--muted);margin-bottom:30px">The more you tell us, the better we can prepare for our first visit.</p>
      <div class="form-grid">
        <div class="field"><label for="f-name">Full Name *</label><input id="f-name" name="name" required autocomplete="name"></div>
        <div class="field"><label for="f-phone">Phone *</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel"></div>
        <div class="field"><label for="f-email">Email *</label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
        <div class="field"><label for="f-city">City *</label><input id="f-city" name="city" required autocomplete="address-level2" placeholder="e.g. Southlake"></div>
        <div class="field full"><label>What are you interested in?</label><div class="pills">{pills}</div></div>
        <div class="field"><label for="f-budget">Estimated Budget</label><select id="f-budget" name="budget"><option value="">Select a range</option><option>Under $15,000</option><option>$15,000 to $30,000</option><option>$30,000 to $60,000</option><option>$60,000 to $100,000</option><option>$100,000+</option><option>Not sure yet</option></select></div>
        <div class="field"><label for="f-time">Ideal Timeline</label><select id="f-time" name="timeline"><option value="">Select a timeline</option><option>As soon as possible</option><option>1 to 3 months</option><option>3 to 6 months</option><option>Just planning ahead</option></select></div>
        <div class="field full"><label for="f-msg">Tell us about your project</label><textarea id="f-msg" name="message" placeholder="Size, style, materials you love, how you want to use the space..."></textarea></div>
      </div>
      <button class="btn btn-gold" type="submit">Send My Request {A}</button>
      <p class="form-note">We respect your privacy. Your information is only used to respond to your request.</p>
    </form>
    <aside class="info-card reveal reveal-d1">
      <span class="eyebrow">Get In Touch</span>
      <div class="info-owner"><img src="assets/img/site/benito-hernandez-avatar.jpg" alt="Benito Hernandez" width="72" height="72" loading="lazy"><div><strong>Benito Hernandez</strong><span>Owner. You'll work with him directly, from estimate to walkthrough.</span></div></div>
      <div class="info-item">{I['phone']}<div><small>Call or Text</small><a href="tel:{TEL}">{PHONE}</a></div></div>
      <div class="info-item">{I['mail']}<div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
      <div class="info-item">{I['pin']}<div><small>Service Area</small><span>Dallas-Fort Worth and up to 1 hour beyond</span></div></div>
      <div class="info-item">{I['clock']}<div><small>Response Time</small><span>We aim to reply within one business day</span></div></div>
      <div class="social">  <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{I['fb']}</a></div>
    </aside>
  </div>
</section>
<section class="section" id="service-area">
  <div class="wrap">{area_block()}</div>
</section>
<section class="section section-mid">
  <div class="wrap">
    <div class="head center"><span class="eyebrow reveal">FAQ</span><h2 class="reveal one-line">Common Questions</h2></div>
    <div class="faq">{faqhtml}</div>
  </div>
</section>
'''+footer('<script src="assets/js/radar.js" defer></script>')
open('contact.html','w').write(contact)

# ---------------- THANKS ----------------
thanks=head('Thank You | Twin Eagle Outdoors','Thanks for reaching out to Twin Eagle Outdoors. We will be in touch soon.','thanks.html').replace('index, follow, max-image-preview:large','noindex')
thanks+=header('')+f'''
<section class="page-hero grain" style="min-height:100vh;align-items:center">
  <div class="hero-media"><img src="assets/img/site/hero-outdoor-living-night.jpg" alt=""></div>
  <div class="wrap hero-inner">
    <span class="eyebrow">Request Received</span>
    <h1>Thank you. We'll be in touch soon.</h1>
    <p class="lead">Benito will reach out shortly to schedule your free consultation. Need us sooner? Call <a class="gold" href="tel:{TEL}">{PHONE}</a>.</p>
    <div class="hero-actions" style="opacity:1;animation:none"><a class="btn btn-gold" href="gallery.html">Explore Our Work {A}</a><a class="btn btn-ghost" href="index.html">Back to Home</a></div>
  </div>
</section>
'''+footer()
open('thanks.html','w').write(thanks)

# ---------------- SEO files ----------------
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}/{p}</loc><changefreq>monthly</changefreq><priority>{pr}</priority></url>\n' for p,pr in [('','1.0'),('about.html','0.8'),('gallery.html','0.9'),('contact.html','0.9')])+'</urlset>\n')
open('robots.txt','w').write(f'User-agent: *\nAllow: /\nDisallow: /thanks.html\n\nSitemap: {SITE}/sitemap.xml\n')
open('site.webmanifest','w').write(json.dumps({"name":"Twin Eagle Outdoors","short_name":"Twin Eagle","icons":[{"src":"android-chrome-192x192.png","sizes":"192x192","type":"image/png"},{"src":"android-chrome-512x512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#121214","background_color":"#121214","display":"standalone"},indent=2))
print('built', len(G),'gallery images')
