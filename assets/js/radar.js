/* Service area radar: Twin Eagle Outdoors travels up to about 1 hour from DFW */
(function(){
  const mount = document.getElementById('radar');
  if (!mount) return;
  const C = {lat:32.80, lon:-97.05};               // center of the Metroplex
  const MAXMI = 72, R = 270, S = R / MAXMI, CX = 300, CY = 300;
  const cities = [
    ['Fort Worth',32.7555,-97.3308,1],['Dallas',32.7767,-96.7970,1],['Arlington',32.7357,-97.1081,0],
    ['Plano',33.0198,-96.6989,1],['Frisco',33.1507,-96.8236,0],['McKinney',33.1972,-96.6398,1],
    ['Denton',33.2148,-97.1331,1],['Southlake',32.9412,-97.1342,0],['Westlake',32.9918,-97.1953,0],
    ['Colleyville',32.8810,-97.1550,0],['Keller',32.9346,-97.2292,0],['Grapevine',32.9343,-97.0781,0],
    ['North Richland Hills',32.8343,-97.2289,0],['Flower Mound',33.0146,-97.0969,0],['Coppell',32.9546,-97.0150,0],
    ['Irving',32.8140,-96.9489,0],['Highland Park',32.8337,-96.7920,0],['University Park',32.8501,-96.8000,0],
    ['Richardson',32.9483,-96.7299,0],['Allen',33.1032,-96.6706,0],['Prosper',33.2362,-96.8011,0],
    ['Celina',33.3246,-96.7844,0],['Garland',32.9126,-96.6389,0],['Rockwall',32.9312,-96.4597,0],
    ['Mansfield',32.5632,-97.1417,0],['Burleson',32.5421,-97.3208,0],['Midlothian',32.4824,-96.9944,0],
    ['Waxahachie',32.3866,-96.8483,1],['Ennis',32.3293,-96.6253,0],['Cleburne',32.3476,-97.3867,1],
    ['Granbury',32.4421,-97.7942,1],['Weatherford',32.7593,-97.7973,1],['Aledo',32.6960,-97.6022,0],
    ['Decatur',33.2343,-97.5861,0],['Argyle',33.1218,-97.1834,0],['Little Elm',33.1626,-96.9375,0],
    ['Forney',32.7482,-96.4719,0],['Terrell',32.7360,-96.2753,0],['Greenville',33.1385,-96.1108,1],
    ['Sherman',33.6357,-96.6089,1],['Gainesville',33.6259,-97.1334,0],['Mineral Wells',32.8085,-98.1128,0],
    ['Corsicana',32.0954,-96.4689,0],['Hillsboro',32.0110,-97.1300,0],['Glen Rose',32.2346,-97.7553,0],
    ['Lake Worth',32.8049,-97.4445,0],['Benbrook',32.6732,-97.4606,0],['Haslet',32.9748,-97.3478,0],
    ['Trophy Club',33.0040,-97.1836,0],['Heath',32.8365,-96.4747,0],['Sunnyvale',32.7965,-96.5608,0],
    ['DeSoto',32.5899,-96.8570,0],['Cedar Hill',32.5885,-96.9561,0],['Lewisville',33.0462,-96.9942,0],
    ['Grand Prairie',32.7459,-96.9978,0],['Hurst',32.8235,-97.1706,0],['Bedford',32.8440,-97.1431,0],
    ['Euless',32.8371,-97.0820,0],['Rowlett',32.9029,-96.5639,0],['Wylie',33.0151,-96.5389,0],
    ['Crowley',32.5790,-97.3625,0],['Joshua',32.4612,-97.3880,0],['Azle',32.8957,-97.5459,0],
    ['Springtown',32.9657,-97.6834,0],['Roanoke',33.0040,-97.2259,0],['Anna',33.3490,-96.5486,0]
  ];
  const toXY = (lat,lon) => {
    const dx = (lon - C.lon) * Math.cos(C.lat * Math.PI/180) * 69.17;
    const dy = (C.lat - lat) * 69.0;
    return [CX + dx * S, CY + dy * S, Math.hypot(dx,dy)];
  };
  const NS = 'http://www.w3.org/2000/svg';
  const el = (n,a={},p) => { const e = document.createElementNS(NS,n); for (const k in a) e.setAttribute(k,a[k]); p && p.appendChild(e); return e; };
  const svg = el('svg',{viewBox:'0 0 600 600',role:'img','aria-label':'Map of the Twin Eagle Outdoors service area, about one hour around Dallas-Fort Worth'});
  const defs = el('defs',{},svg);
  const g1 = el('radialGradient',{id:'zoneGrad'},defs);
  el('stop',{offset:'0%','stop-color':'rgba(201,162,92,.22)'},g1);
  el('stop',{offset:'70%','stop-color':'rgba(201,162,92,.07)'},g1);
  el('stop',{offset:'100%','stop-color':'rgba(201,162,92,.02)'},g1);
  const EDGE = 62; // ~1 hour drive
  el('circle',{cx:CX,cy:CY,r:EDGE*S,class:'zone'},svg);
  [[15,'dash'],[30,'dash'],[45,'dash'],[EDGE,'edge'],[MAXMI,'dash']].forEach(([mi,c]) => el('circle',{cx:CX,cy:CY,r:mi*S,class:'ring '+c},svg));
  for (let a=0; a<360; a+=5) {
    const long = a % 45 === 0, r1 = MAXMI*S, r2 = r1 + (long ? 12 : 5), t = a*Math.PI/180;
    el('line',{x1:CX+r1*Math.sin(t),y1:CY-r1*Math.cos(t),x2:CX+r2*Math.sin(t),y2:CY-r2*Math.cos(t),class:'tick'},svg);
  }
  el('line',{x1:CX-MAXMI*S,y1:CY,x2:CX+MAXMI*S,y2:CY,class:'ring dash'},svg);
  el('line',{x1:CX,y1:CY-MAXMI*S,x2:CX,y2:CY+MAXMI*S,class:'ring dash'},svg);
  [['N',CX,CY-MAXMI*S-22],['S',CX,CY+MAXMI*S+32],['E',CX+MAXMI*S+28,CY+4],['W',CX-MAXMI*S-28,CY+4]].forEach(([t,x,y]) => { const tx = el('text',{x,y,'text-anchor':'middle',class:'compass'},svg); tx.textContent = t; });
  [[15,'15 MI'],[30,'30 MI'],[45,'45 MI'],[EDGE,'1 HR DRIVE']].forEach(([mi,t]) => { const tx = el('text',{x:CX+6,y:CY-mi*S-6,class:'ring-label'},svg); tx.textContent = t; });
  const layer = el('g',{},svg);
  const nodes = {};
  cities.forEach(([name,lat,lon,major]) => {
    const [x,y,d] = toXY(lat,lon);
    if (d > MAXMI) return;
    const g = el('g',{class:'city'+(major?' major':''),tabindex:0},layer);
    el('circle',{cx:x,cy:y,r:4,class:'pulse'},g);
    el('circle',{cx:x,cy:y,r:major?4.5:3,class:'dot'},g);
    const POS = {'fort worth':'b','greenville':'b','weatherford':'l','dallas':'r','plano':'r','mckinney':'r','sherman':'r'};
    const pos = POS[name.toLowerCase()] || ((x < CX - 30 && x > 60) ? 'l' : 'r');
    const t = el('text', pos==='b' ? {x, y:y+18, 'text-anchor':'middle'} : {x:pos==='l'?x-9:x+9, y:y+4, 'text-anchor':pos==='l'?'end':'start'}, g); t.textContent = name;
    const ttl = el('title',{},g); ttl.textContent = `${name}: about ${Math.round(d)} miles from central DFW`;
    nodes[name.toLowerCase()] = {g,d,name};
  });
  const hub = el('g',{class:'hub'},svg);
  el('circle',{cx:CX,cy:CY,r:16,class:'halo'},hub);
  el('circle',{cx:CX,cy:CY,r:5},hub);
  mount.appendChild(svg);
  const sweep = document.createElement('div'); sweep.className = 'radar-sweep';
  sweep.style.inset = ((300 - MAXMI*S)/600*100) + '%'; mount.appendChild(sweep);

  // City checker
  const form = document.getElementById('area-check'), input = document.getElementById('area-input'), out = document.getElementById('area-result');
  const highlight = key => {
    Object.values(nodes).forEach(n => n.g.classList.remove('hit'));
    document.querySelectorAll('.chips button').forEach(b => b.classList.toggle('on', b.dataset.city === key));
    const n = nodes[key];
    if (n) {
      n.g.classList.add('hit');
      out.innerHTML = n.d <= EDGE
        ? `<strong>Yes, we build in ${n.name}.</strong> It sits about ${Math.round(n.d)} miles from central DFW, well inside our service area.`
        : `<strong>${n.name} is on the edge of our range</strong> at roughly ${Math.round(n.d)} miles out. Give us a call and we will talk through your project.`;
    } else {
      out.innerHTML = `We don't have that city on the map yet. <strong>If you're within about an hour of Dallas-Fort Worth, we likely serve you.</strong> Call 214.584.4336 to confirm.`;
    }
  };
  form && form.addEventListener('submit', e => { e.preventDefault(); const v = input.value.trim().toLowerCase().replace(/,.*$/,'').replace(/\s+tx$/,''); if (v) highlight(v); });
  const chipWrap = document.querySelector('.chips');
  if (chipWrap) {
    ['Southlake','Westlake','Colleyville','Highland Park','Frisco','Prosper','Aledo','Granbury','McKinney','Weatherford','Rockwall','Denton'].forEach(c => {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = c; b.dataset.city = c.toLowerCase();
      b.addEventListener('click', () => { input.value = c; highlight(c.toLowerCase()); });
      chipWrap.appendChild(b);
    });
  }
})();
