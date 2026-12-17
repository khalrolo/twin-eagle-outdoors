from PIL import Image, ImageOps, ImageDraw, ImageFilter, ImageFont
import json, os
SRC='Twin Eagle Site Assets/_All Unique Photos'
OUT='Working/assets/img'
meta=json.load(open('Working/_tmp/meta.json'))
F={m['i']:m['f'] for m in meta}
def load(i): return ImageOps.exif_transpose(Image.open(os.path.join(SRC,F[i]))).convert('RGB')
def save(im,path,maxw,q=82):
    im=im.copy(); im.thumbnail((maxw,maxw), Image.LANCZOS); im.save(path,quality=q,optimize=False,progressive=True); return im.size
G=[ # idx, category, slug, alt
 (4,'pergolas','stained-cedar-pergola-brick-home','Stained cedar pergola attached to a brick home'),
 (16,'pergolas','cedar-pergola-poolside-patio','Cedar pergola shading a poolside patio'),
 (18,'pergolas','cedar-pergola-over-pool-deck','Stained cedar pergola over a curved pool deck'),
 (22,'pergolas','cedar-pergola-deck-entertaining','Cedar pergola over an entertaining deck'),
 (24,'pergolas','freestanding-cedar-pergola-patio','Large cedar pergola covering a backyard patio'),
 (25,'pergolas','cedar-pergola-pool-outdoor-kitchen','Cedar pergola with outdoor kitchen beside a pool and spa'),
 (30,'pergolas','pergola-and-covered-patio-combo','Cedar pergola paired with a covered outdoor kitchen'),
 (40,'pergolas','cedar-pergola-pool-deck-lounge','Cedar pergola lounge on a pool deck'),
 (45,'pergolas','wraparound-cedar-pergola','Wraparound cedar pergola across the back of a home'),
 (63,'pergolas','arched-cedar-pergola-concrete-patio','Curved cedar pergola over a new concrete patio'),
 (2,'pavilions','gabled-cedar-pavilion-driveway','Gabled cedar pavilion with exposed timber trusses'),
 (20,'pavilions','cedar-pavilion-truss-detail','Exposed cedar truss and steel bracket detail'),
 (28,'pavilions','cedar-pavilion-covered-patio','Gabled cedar pavilion over a covered patio'),
 (44,'pavilions','tongue-and-groove-cedar-ceiling','Tongue and groove cedar ceiling with fan'),
 (47,'pavilions','freestanding-cedar-pavilion-carport','Freestanding cedar pavilion and carport'),
 (65,'pavilions','cedar-pavilion-with-deck','Gabled cedar pavilion over a stained wood deck'),
 (27,'pavilions','commercial-cedar-entry-structure','Commercial cedar entry structure for a restaurant'),
 (12,'pavilions','cedar-deck-and-gazebo','Elevated cedar deck with roofed gazebo'),
 (10,'patios','flagstone-patio-stone-kitchen','Flagstone patio with stone outdoor kitchen under a cedar ceiling'),
 (71,'patios','outdoor-living-fireplace-kitchen-night','Covered outdoor living room with stone fireplace and kitchen at night'),
 (11,'patios','cedar-deck-built-in-benches','Cedar deck with built-in benches and planter'),
 (21,'patios','cedar-deck-privacy-lattice','Cedar deck with privacy lattice and bench'),
 (23,'patios','multi-level-cedar-deck-stairs','Multi-level cedar deck with stairs'),
 (31,'patios','backyard-cedar-deck-railing','Backyard cedar deck with custom railing'),
 (32,'patios','cedar-deck-bench-detail','Built-in cedar bench detail'),
 (33,'patios','wraparound-backyard-deck','Wraparound backyard deck'),
 (36,'patios','cedar-deck-steps-landscape','Cedar deck steps into the landscape'),
 (46,'patios','covered-patio-pool-deck','Covered patio opening onto a pool deck'),
 (57,'patios','backyard-oasis-pool-landscape','Backyard oasis with pool, waterfall and pergola'),
 (0,'aluminum','aluminum-patio-cover-sunset','Aluminum patio cover across a long back patio'),
 (3,'aluminum','aluminum-lattice-patio-cover','Aluminum lattice patio cover with ceiling fans'),
 (5,'aluminum','aluminum-patio-cover-concrete','Aluminum patio cover over a concrete slab'),
 (6,'aluminum','insulated-aluminum-patio-cover','Insulated aluminum patio cover with lighting'),
 (37,'aluminum','aluminum-cover-new-patio','Aluminum patio cover over a new patio'),
 (39,'aluminum','curved-aluminum-pergola-cover','Curved aluminum pergola cover'),
 (41,'aluminum','aluminum-pergola-poolside','Aluminum pergola beside a pool'),
 (42,'aluminum','aluminum-pergola-pool-view','Aluminum pergola framing a pool with a view'),
 (67,'aluminum','aluminum-pergola-column-detail','Aluminum pergola with round columns'),
 (68,'aluminum','aluminum-pergola-shade-screens','Aluminum pergola with roll-down shade screens'),
 (13,'screens','screened-patio-enclosure-entry','Screened patio enclosure with door'),
 (15,'screens','screened-in-patio-curved','Curved screened-in patio enclosure'),
 (17,'screens','screened-porch-pool','Screened porch beside a pool'),
 (19,'screens','screened-patio-interior','Inside a screened patio enclosure'),
 (26,'screens','cedar-framed-screen-room','Cedar framed screen room with French doors'),
 (50,'screens','cedar-screen-porch-panels','Cedar screen porch panels'),
 (59,'screens','gabled-screen-room','Gabled screen room with sunburst trim'),
 (14,'fences','custom-cedar-gate-iron','Custom cedar gate with iron hardware'),
 (29,'fences','board-on-board-cedar-fence','Board on board cedar privacy fence'),
 (48,'fences','steel-post-cedar-fence','Cedar fence on steel posts during construction'),
 (51,'fences','cedar-fence-iron-gate','Cedar fence with wrought iron gate'),
 (52,'fences','cedar-privacy-fence-cap','Capped cedar privacy fence'),
 (53,'fences','cedar-lattice-privacy-screen','Cedar lattice privacy screen'),
 (54,'fences','pool-fence-lattice-top','Pool fence with lattice topper'),
 (55,'fences','cedar-fence-garden','Cedar fence along a garden'),
 (56,'fences','new-cedar-fence-panel','New cedar fence with trim'),
 (60,'fences','stained-fence-pool-landscape','Stained cedar fence around a pool'),
 (61,'fences','corner-cedar-fence-gate','Corner cedar fence with gate'),
]
items=[]
for i,cat,slug,alt in G:
    im=load(i)
    w,h=save(im,f'{OUT}/gallery/{slug}.jpg',1800)
    save(im,f'{OUT}/gallery/{slug}-sm.jpg',760,78)
    items.append(dict(src=f'assets/img/gallery/{slug}.jpg',thumb=f'assets/img/gallery/{slug}-sm.jpg',cat=cat,alt=alt,w=w,h=h))
json.dump(items,open('Working/_tmp/gallery.json','w'))
# site images
hero=load(71); save(hero,f'{OUT}/site/hero-outdoor-living-night.jpg',2500,84)
save(load(71),f'{OUT}/site/hero-outdoor-living-night-mobile.jpg',1200,80)
for i,n in [(4,'cedar-pergola-wide'),(10,'flagstone-patio-wide'),(47,'cedar-pavilion-wide'),(28,'cedar-pavilion-patio'),(63,'pergola-concrete'),(26,'screen-room'),(29,'cedar-fence'),(16,'pergola-pool'),(20,'truss-detail'),(44,'cedar-ceiling'),(25,'pergola-pool-kitchen'),(0,'aluminum-cover'),(33,'deck-wide'),(65,'pavilion-deck')]:
    save(load(i),f'{OUT}/site/{n}.jpg',1800)
save(load(69),f'{OUT}/site/cedar-texture.jpg',960,78)
# logos
logo=Image.open('Twin Eagle Site Assets/Logos/Twin-Eagle-Logo.png').convert('RGBA')
logo.save(f'{OUT}/site/logo-white.png')
a=logo.split()[3]; gold=Image.new('RGBA',logo.size,(201,162,92,255)); gold.putalpha(a); gold.save(f'{OUT}/site/logo-gold.png')
# eagle mark: crop left square
bbox=a.getbbox(); print('logo bbox',bbox, logo.size)
