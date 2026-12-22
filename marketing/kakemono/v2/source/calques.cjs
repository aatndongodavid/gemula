// Rend chaque calque du kakémono (repère en mm, 850 x 2000) en PNG transparent à 100 dpi.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),QR=require('qrcode');
const R=path.resolve(__dirname,'../..'),out=process.argv[2];fs.mkdirSync(out,{recursive:true});
const b64=f=>fs.readFileSync(f).toString('base64');
const font=(n,w,f)=>`@font-face{font-family:${n};font-weight:${w};src:url(data:font/woff2;base64,${b64(R+'/assets/'+f)})}`;
const css=font('P',700,'Poppins-700.woff2')+font('P',600,'Poppins-600.woff2')+font('I',400,'Inter-Regular.woff2')+font('I',600,'Inter-SemiBold.woff2');
const O='#ff5200',O2='#ff8a1f',J='#ffc928',N='#15131c',W='#ffffff';
const t=(x,y,s,txt,{f='P',w=700,c=N,a='middle',ls=0}={})=>`<text x="${x}" y="${y}" font-family="${f}" font-weight="${w}" font-size="${s}" fill="${c}" text-anchor="${a}" letter-spacing="${ls}">${txt}</text>`;
const centre='M52 250 H798 Q822 250 822 274 V752 Q822 770 804 773 L443 826 Q425 829 407 826 L46 773 Q28 770 28 752 V274 Q28 250 52 250 Z';
const gauche='M-20 798 L40 800 L396 853 Q412 857 412 873 V932 H-20 Z';
const droite='M870 798 L810 800 L454 853 Q438 857 438 873 V932 H870 Z';
const flag=(x,y,s,rot,c)=>`<g transform="translate(${x} ${y}) rotate(${rot}) skewX(-12)" fill="${c}">${[[0,0],[2,0],[1,1],[3,1],[0,2],[2,2]].map(([i,j])=>`<rect x="${i*s}" y="${j*s}" width="${s}" height="${s}"/>`).join('')}</g>`;
const card=(x,y)=>`<rect x="${x}" y="${y}" width="236" height="340" rx="24" fill="${W}"/>`;
const icons={
 A:'<path d="M-30-8 0-22 30-8 0 6Z M-18 2v14q18 12 36 0V2 M30-8v24"/>',
 C:'<path d="M-14-18-32 0-14 18 M14-18 32 0 14 18 M6-24-6 24"/>',
 T:'<circle cx="-18" cy="-6" r="9"/><circle cx="18" cy="-6" r="9"/><circle cx="0" cy="-16" r="10"/><path d="M-32 22q2-18 18-18 M32 22q-2-18-18-18 M-16 22q0-22 16-22t16 22"/>'};
const carte=(x,y,ic,titre,l,pill,c)=>{const m=x+118;return `<circle cx="${m}" cy="${y+68}" r="44" fill="${c}"/><g transform="translate(${m} ${y+68})" fill="none" stroke="${W}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">${icons[ic]}</g>`
 +t(m,y+160,30,titre)+l.map((s,i)=>t(m,y+198+i*28,20,s,{f:'I',w:400,c:'#3d3a45'})).join('')
 +`<rect x="${x+34}" y="${y+282}" width="168" height="36" rx="10" fill="${c}"/>`+t(m,y+307,17,pill,{c:W,ls:1})};
(async()=>{
const qr=(await QR.toString('https://gemula.org',{type:'svg',errorCorrectionLevel:'Q',margin:1,color:{dark:N,light:W}})).replace('<svg','<svg x="646" y="1618" width="140" height="140"');
const logo=`<image href="data:image/png;base64,${b64(R+'/assets/gemula-logo.png')}" x="286" y="36" width="278" height="180"/>`;
const L={
 fond:`<rect width="850" height="2000" fill="#fbf7f2"/>`,
 haut:`<path d="M0 0H850V830L610 884Q425 800 240 884L0 830Z" fill="${N}"/>`,
 coin_gauche:`<path d="M0 0H150L292 262H150L0 610Z" fill="${O}"/>`,
 coin_droit:`<path d="M850 0H700L558 262H700L850 610Z" fill="${O}"/>`,
 trainees:[[20,120,230,7,J],[0,190,150,4,W],[60,60,120,5,O2],[640,150,200,7,J],[720,235,130,4,W],[600,70,110,5,O2],[10,640,110,5,O],[760,660,90,5,J]].map(([x,y,w,h,c])=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" transform="rotate(-28 ${x} ${y})"/>`).join(''),
 damiers:flag(62,70,15,-18,J)+flag(724,90,17,16,J)+flag(70,190,8,10,W)+flag(760,200,8,-14,W),
 damiers_bas:flag(6,980,12,-14,O)+flag(800,1150,11,18,O2),
 cadre_centre:`<path d="${centre}" fill="${W}" stroke="${W}" stroke-width="18"/>`,
 cadres_cotes:[gauche,droite].map(d=>`<path d="${d}" fill="${W}" stroke="${O}" stroke-width="14"/>`).join(''),
 masque_centre:`<path d="${centre}" fill="#fff"/>`, masque_gauche:`<path d="${gauche}" fill="#fff"/>`, masque_droit:`<path d="${droite}" fill="#fff"/>`,
 logo,
 accroche:t(425,978,23,'COLLECTIF ÉTUDIANT D’INNOVATION · DOUALA',{w:600,c:O,ls:2}),
 titre1:t(425,1062,79,'LÀ OÙ LE TALENT'),
 titre2:t(425,1139,68,'DEVIENT UN IMPACT',{c:'#e04a00'}),
 sous_titre:t(425,1190,27,'Data · IA · Logiciel · Design',{f:'I',w:600,c:'#3d3a45',ls:1}),
 cartes_fonds:card(40,1240)+card(574,1240)+card(307,1220),
 carte_apprendre:carte(40,1240,'A','Apprendre',['Excel, Power BI, IA','et machine learning,','par la pratique.'],'FORMATIONS',O),
 carte_construire:carte(307,1220,'C','Construire',['Applications, données','et design pour des','besoins réels.'],'PROJETS',N),
 carte_transmettre:carte(574,1240,'T','Transmettre',['Une communauté','ouverte pour','grandir ensemble.'],'COMMUNAUTÉ',O),
 appel:t(48,1650,30,'Une idée ? Un besoin ?',{a:'start'})+t(48,1700,39,'Construisons-le',{a:'start',c:'#e04a00'})+t(48,1746,39,'ensemble.',{a:'start',c:'#e04a00'})
   +`<rect x="425" y="1628" width="6" height="122" rx="3" fill="${O}"/>`+t(624,1682,30,'Scannez',{a:'end'})+t(624,1718,19,'pour nous découvrir',{a:'end',f:'I',w:400}),
 qr,
 pied:`<path d="M0 1800Q425 1762 850 1800V2000H0Z" fill="${N}"/><path d="M0 1800Q425 1762 850 1800" fill="none" stroke="${O}" stroke-width="10"/>`,
 contacts:t(48,1840,27,'gemula.org',{a:'start',c:W})+t(425,1840,24,'contact@gemula.org',{f:'I',w:600,c:W})+t(802,1840,24,'LinkedIn : Gemula',{f:'I',w:600,c:W,a:'end'}),
};
const L2={};
const br=await chromium.launch(),p=await br.newPage({viewport:{width:3346,height:7874}});
const textes={};
for(const [n,c] of Object.entries(L)){
 (c.match(/<text [^>]*>[^<]*<\/text>/g)||[]).forEach((el,i)=>{
  const a=k=>el.match(new RegExp(' '+k+'="([^"]*)"'))[1],id=`txt_${n}_${i}`;
  (textes[n]=textes[n]||[]).push({id,texte:el.match(/>([^<]*)</)[1],x:+a('x'),y:+a('y'),taille:+a('font-size'),
   police:(a('font-family')==='P'?'Poppins':'Inter')+'-'+{400:'Regular',600:'SemiBold',700:'Bold'}[a('font-weight')],
   couleur:a('fill'),alignement:{start:'left',middle:'center',end:'right'}[a('text-anchor')],espacement:+a('letter-spacing')});
  L2[id]=el;});
 L2[n]=c.replace(/<text [^>]*>[^<]*<\/text>/g,'');}
fs.writeFileSync(out+'/textes.json',JSON.stringify(textes));
for(const [n,c] of Object.entries(L2)){
 const svg=c.startsWith('<svg')?c:c;
 await p.setContent(`<style>${css}html,body{margin:0;background:transparent}svg.r{display:block;width:3346px;height:7874px}</style><svg class="r" viewBox="0 0 850 2000" preserveAspectRatio="none">${svg}</svg>`);
 await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${n}.png`,omitBackground:true});}
await br.close();})();
