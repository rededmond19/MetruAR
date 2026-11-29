# --- apa doar pe suprafața hărții (nu în jurul ei) ---
rep("const wg=new THREE.PlaneGeometry(N*T3*3,N*T3*3);","const wg=new THREE.PlaneGeometry(N*T3,N*T3);")
rep("t.repeat.set(96,96);M3.water.normalMap=t;","t.repeat.set(32,32);M3.water.normalMap=t;")
rep("t.needsUpdate=true;t.repeat.set(60,60);M3.water.normalMap=t;","t.needsUpdate=true;t.repeat.set(20,20);M3.water.normalMap=t;")
rep("texture2D(normalMap,vUv*.9).r*.6+texture2D(normalMap,vUv*.23).g*.6","texture2D(normalMap,vUv*2.7).r*.6+texture2D(normalMap,vUv*.69).g*.6")
# --- misiuni noi: Micia, Tibiscum, Romula, Dierna ---
NEWM=r''',
  {id:'micia',open:1,ly:-6,n:'Micia',sub:'Castru și pagus pe Marisus',prov:'Dacia Apulensis',lat:45.90,lon:22.78,map:'vale',riv:'Râul Marisus',money:3200,raid:1.2,start:'Vicus',rank:'Pagus Miciensis',
   goalTxt:'dezvoltă așezarea de lângă castrul care păzește intrarea în provincie pe valea Marisus-ului.',
   txt:'La Micia (Vețel, jud. Hunedoara), un castru mare de trupe auxiliare, între care ala I Hispanorum Campagonum, cohors II Flavia Commagenorum și numerus Maurorum Miciensium, păzește drumul care intră în provincie dinspre vest, pe valea Marisus-ului. Așezarea civilă, pagus Miciensis, ține de teritoriul coloniei Sarmizegetusa și nu a primit rang de oraș; are însă terme, amfiteatru, port fluvial și cariere de andezit în apropiere.',
   goals:(c,st)=>[G_('Populație ≥ 600',fmt(c.pop)+' / 600',c.pop>=600),G_('Castellum auxiliar funcțional',c.ok.castra?'da':'nu',!!c.ok.castra),G_('Două cariere de piatră',(c.ok.lapicidina||0)+' / 2',(c.ok.lapicidina||0)>=2),G_('Terme funcționale',c.ok.thermae?'da':'nu',!!c.ok.thermae),G_('Emporium funcțional (portul)',c.ok.emporium?'da':'nu',!!c.ok.emporium),G_('Favoarea guvernatorului ≥ 55',Math.round(st.fav)+' / 55',st.fav>=55)]},
  {id:'tibiscum',open:1,ly:2,n:'Tibiscum',sub:'Castru și vicus la răscrucea drumurilor din Banat',prov:'Dacia Apulensis',lat:45.45,lon:22.19,map:'vale',riv:'Râul Tibiscus',money:3300,raid:1,start:'Vicus',rank:'Municipium',
   goalTxt:'ridică vicus-ul militar de pe Tibiscus la rang de municipium.',
   txt:'La Tibiscum (Jupa, jud. Caraș-Severin), pe Tibiscus, se întâlnesc drumul care urcă de la Dierna și cel care vine de la Lederata, înainte de a porni spre Sarmizegetusa. În castru stau cohors I Sagittariorum, cohors I Vindelicorum și numerus Palmyrenorum Tibiscensium. Vicus-ul de lângă castru, cunoscut pentru atelierele de mărgele de sticlă, apare ca municipium în secolul al III-lea; momentul ridicării în rang (sub Septimius Severus sau mai târziu) este discutat.',
   goals:(c,st)=>[G_('Populație ≥ 700',fmt(c.pop)+' / 700',c.pop>=700),G_('Castellum auxiliar funcțional',c.ok.castra?'da':'nu',!!c.ok.castra),G_('Două sticlării funcționale',(c.ok.vitraria||0)+' / 2',(c.ok.vitraria||0)>=2),G_('Forum funcțional',c.ok.forum?'da':'nu',!!c.ok.forum),G_('8 case de nivel 3 sau peste',hlAtLeast(c,2)+' / 8',hlAtLeast(c,2)>=8),G_('Favoarea guvernatorului ≥ 55',Math.round(st.fav)+' / 55',st.fav>=55)]},
  {id:'romula',open:1,ls:'r',ly:4,n:'Romula',sub:'Reședința Daciei Malvensis',prov:'Dacia Malvensis',lat:44.17,lon:24.40,map:'vale',riv:'Râul Teslui (afluent al Alutus-ului)',money:3800,raid:.8,start:'Municipium',rank:'Colonia',
   goalTxt:'fă din orașul olarilor și al coroplaștilor o colonia.',
   txt:'Romula (Reșca, jud. Olt), pe Teslui, aproape de Alutus, este cel mai mare oraș al Daciei de la sud de Carpați și reședința procuratorului Daciei Malvensis. Municipium probabil din vremea lui Hadrian, apare drept colonia în inscripția din 248, de sub Filip Arabul; ridicarea în rang este pusă adesea pe seama lui Septimius Severus. Orașul este cunoscut pentru atelierele de ceramică, de teracote și de geme gravate.',
   goals:(c,st)=>[G_('Populație ≥ 1 000',fmt(c.pop)+' / 1 000',c.pop>=1000),G_('Forum funcțional',c.ok.forum?'da':'nu',!!c.ok.forum),G_('Două olării funcționale',(c.ok.figlina||0)+' / 2',(c.ok.figlina||0)>=2),G_('Atelier coroplastic funcțional',c.ok.coroplast?'da':'nu',!!c.ok.coroplast),G_('Cuptor de țigle funcțional',c.ok.tegularia?'da':'nu',!!c.ok.tegularia),G_('8 case Domus sau peste',hlAtLeast(c,4)+' / 8',hlAtLeast(c,4)>=8),G_('Favoarea guvernatorului ≥ 60',Math.round(st.fav)+' / 60',st.fav>=60)]},
  {id:'dierna',open:1,ly:-8,n:'Dierna',sub:'Port și vamă la Danubius',prov:'Dacia Apulensis',lat:44.72,lon:22.40,map:'dunare',riv:'Danubius',money:3400,raid:.6,start:'Vicus',rank:'Municipium Septimium',
   goalTxt:'fă din portul de la gura Cernei un municipium.',
   txt:'Dierna (Orșova, jud. Mehedinți), la vărsarea Cernei în Danubius, este port și stație a vămii (publicum portorii Illyrici), la capătul drumului care urcă spre Tibiscum. Sub Septimius Severus devine municipium. Juristul Ulpian (Digesta 50, 15, 1) o pomenește, sub numele Zerna, între comunitățile din Dacia cu ius Italicum.',
   goals:(c,st)=>[G_('Populație ≥ 600',fmt(c.pop)+' / 600',c.pop>=600),G_('Vamă funcțională (statio portorii)',c.ok.portorium?'da':'nu',!!c.ok.portorium),G_('Emporium funcțional',c.ok.emporium?'da':'nu',!!c.ok.emporium),G_('Două pescării funcționale',(c.ok.piscatoria||0)+' / 2',(c.ok.piscatoria||0)>=2),G_('Câștig din comerț ≥ 150 den/lună',Math.round(st.trd)+' / 150',st.trd>=150),G_('Favoarea guvernatorului ≥ 55',Math.round(st.fav)+' / 55',st.fav>=55)]}
];
const MISSION_BY={};'''
rep("st.fav>=65)]}\n];\nconst MISSION_BY={};","st.fav>=65)]}"+NEWM)
rep("function unlocked(i){if(i===0)return true;","function unlocked(i){if(i===0||MISSIONS[i].open)return true;")
# numele râului după loc
rep("function setupDerived(){terrVer++;","function rivName(){const ms=S&&S.mode==='campaign'?MISSION_BY[S.mission]:null;if(ms)return ms.riv||({apulum:'Râul Marisus',potaissa:'Râul Arieș',ampelum:'Râul Ampoi',drobeta:'Danubius'})[ms.id]||'Râu';return S&&S.opts&&S.opts.map==='dunare'?'Danubius':'Râu'}\nfunction setupDerived(){terrVer++;try{TERR_N[WA]=rivName()}catch(e){}")
rep("['Tibiscum',45.45,22.19,0,'l'],['Dierna',44.72,22.4,0,'lu'],['Romula',44.11,24.37,0,'r'],","")
rep(",['Micia',45.9,22.78,0,'ld']]","]")
s=s.replace("lat:44.17,lon:24.40,map:'vale',riv:'Râul Teslui","lat:44.11,lon:24.37,map:'vale',riv:'Râul Teslui")
# --- Ulpia Traiana Sarmizegetusa jucabilă ---
ULP=r''',
  {id:'sarmizegetusa',open:1,ls:'r',ly:6,n:'Ulpia Traiana Sarmizegetusa',sub:'Colonia lui Traian, sediul adunării provinciale',prov:'Dacia Apulensis',lat:45.51,lon:22.79,map:'munte',riv:'Pârâu de munte',money:4500,raid:.4,start:'Colonia',rank:'Metropolis',
   goalTxt:'fă din colonia lui Traian metropola celor trei Dacii.',
   txt:'Colonia Ulpia Traiana Augusta Dacica Sarmizegetusa (Sarmizegetusa, jud. Hunedoara) a fost întemeiată de Traian în Țara Hațegului, prin colonizare de veterani. Aici își are sediul procuratorul financiar al Daciei Apulensis și se întrunește concilium trium Daciarum, adunarea provincială legată de cultul imperial. Orașul are for, amfiteatru și o zonă sacră cu numeroase temple, iar marmura vine din carierele de la Bucova. Sub Severus Alexander primește titlul de metropolis.',
   goals:(c,st)=>[G_('Populație ≥ 1 200',fmt(c.pop)+' / 1 200',c.pop>=1200),G_('Forum funcțional',c.ok.forum?'da':'nu',!!c.ok.forum),G_('Amfiteatru funcțional',c.ok.amph?'da':'nu',!!c.ok.amph),G_('Două temple',tcount(c)+' / 2',tcount(c)>=2),G_('Atelier de pietrar funcțional',c.ok.lapidaria?'da':'nu',!!c.ok.lapidaria),G_('10 case Domus sau peste',hlAtLeast(c,4)+' / 10',hlAtLeast(c,4)>=10),G_('Favoarea guvernatorului ≥ 65',Math.round(st.fav)+' / 65',st.fav>=65)]}
];
const MISSION_BY={};'''
rep("st.fav>=55)]}\n];\nconst MISSION_BY={};","st.fav>=55)]}"+ULP)
rep("towns:[['Ulpia Traiana Sarmizegetusa',45.51,22.79,1],","towns:[")
# ================= hărți unice pe sit (relief schematic după topografia reală) =================
rep("function genMap(seed,type){\n  const pr=MAPT[type]||MAPT.vale;","""/* profilul fiecărui sit: nordul e sus (x spre est, y spre sud); rel = înălțimi: ['N'|'S'|'E'|'W', adâncime, înălțime] sau [cx,cy,rază,înălțime] */
const SITEMAP={
  apulum:{dir:'v',band:[.6,.74],riv:2,cw:1,rel:[['W',.34,.62],[.14,.18,.2,.5]],fo:.6},
  potaissa:{dir:'h',band:[.68,.8],riv:2,keepS:1,cw:1,rel:[['N',.3,.58],['W',.22,.5],[.76,.3,.14,.5]],fo:.6},
  ampelum:{dir:'h',band:[.6,.7],riv:1,keepS:1,cw:1,rel:[['N',.45,.95],['S',.24,.85]],fo:.52},
  porolissum:{dir:'v',band:[.62,.72],riv:1,cw:1,rel:[['W',.3,.7],['S',.25,.55],[.3,.28,.16,.6],[.72,.2,.12,.45]],fo:.46},
  micia:{dir:'h',band:[.2,.3],riv:2,keepS:1,cw:1,rel:[['S',.34,.7],[.72,.07,.13,.8]],fo:.58},
  tibiscum:{dir:'v',band:[.5,.62],riv:2,cw:1,rel:[['E',.3,.64],[.1,.86,.2,.5]],fo:.58},
  romula:{dir:'v',band:[.62,.7],riv:1,wig:1.7,cw:1,rel:[[.14,.14,.1,.32]],fo:.74},
  dierna:{dir:'h',band:[.7,.8],riv:4,cw:1,mt:.84,rk:.74,rel:[['N',.5,.95],['W',.2,.5]],fo:.5,trib:[.62,1]},
  sarmizegetusa:{dir:'v',band:[.6,.7],riv:1,cw:1,rel:[['S',.4,.92],['N',.26,.62]],fo:.5}
};
function relAt(rel,x,y,seed){let v=0;const fx=x/(N-1),fy=y/(N-1);for(const r of rel){if(typeof r[0]==='string'){const d=r[0]==='N'?fy:r[0]==='S'?1-fy:r[0]==='W'?fx:1-fx;const al=(r[0]==='N'||r[0]==='S')?x:y;const dep=r[1]*(.75+.5*vnoise(al/9,r[1]*37,seed+41));v=Math.max(v,r[2]*Math.max(0,1-d/dep))}else{const d=Math.hypot(fx-r[0],fy-r[1]);v=Math.max(v,r[3]*Math.max(0,1-d/r[2]))}}return v}
function genMap(seed,type,sid){
  const pr=Object.assign({},MAPT[type]||MAPT.vale,(sid&&SITEMAP[sid])||{});""")
rep("const corner=1-Math.hypot(x,y)/(N*.78);","const corner=pr.rel?relAt(pr.rel,x,y,seed):1-Math.hypot(x,y)/(N*.78);")
rep("if(pr.dir==='v'){\n    let cx=N*.56+","const RB=pr.band||(pr.dir==='v'?[.4,.75]:[.64,.74]);\n  if(pr.dir==='v'){\n    let cx=N*(pr.band?(RB[0]+RB[1])/2:.56)+")
rep("cx+=(vnoise(y/6,3.3,seed+7)-.5)*1.6;cx=clamp(cx,N*.4,N*.75);","cx+=(vnoise(y/6,3.3,seed+7)-.5)*1.6*(pr.wig||1);cx=clamp(cx,N*RB[0],N*RB[1]);")
rep("let cy=N*.7;","let cy=N*(pr.band?(RB[0]+RB[1])/2:.7);")
rep("cy=clamp(cy,N*.64,N*.74);","cy=clamp(cy,N*RB[0],N*RB[1]);")
rep("for(let k=a+pr.riv;k<N;k++)if(ter[idx(x,k)]===MT","if(!pr.keepS)for(let k=a+pr.riv;k<N;k++)if(ter[idx(x,k)]===MT")
rep("  for(let y=0;y<N;y++)for(let x=0;x<N;x++){\n    const i=idx(x,y); if(ter[i]===WA)continue;\n    let near=false;","  if(pr.trib){let tx=N*pr.trib[0];for(let y=0;y<N;y++){tx+=(vnoise(y/5,9.1,seed+13)-.5)*1.4;const a=Math.round(tx);if(ter[idx(a,y)]===WA)break;for(let k=0;k<pr.trib[1];k++)if(inb(a+k,y))ter[idx(a+k,y)]=WA}}\n  for(let y=0;y<N;y++)for(let x=0;x<N;x++){\n    const i=idx(x,y); if(ter[i]===WA)continue;\n    let near=false;")
rep("const m=genMap(seed,mtype);","const m=genMap(seed,mtype,ms?ms.id:null);")
# ================= ghidul de început, diferit la fiecare misiune =================
rep("function guideUpdate(){","""const GSTEP={
  castra:{t:'Ridică un castellum auxiliar',why:'Garnizoana apără așezarea și consumă piele și arme.',ok:c=>!!c.cnt.castra,tool:'castra'},
  burgus:{t:'Ridică un turn de veghe spre hotar',why:'Incursiunile vin des aici; fiecare burgus adaugă apărare.',ok:c=>!!c.cnt.burgus,tool:'burgus'},
  cariera:{t:'Deschide o carieră de piatră',why:'Se alipește de stâncărie. Piatra merge la clădirile publice și la export.',ok:c=>!!c.cnt.lapicidina,tool:'lapicidina'},
  cariera2:{t:'Deschide a doua carieră',why:'Două cariere acoperă și construcțiile, și comerțul pe râu.',ok:c=>(c.cnt.lapicidina||0)>=2,tool:'lapicidina'},
  lemn:{t:'Pune tăietori de lemne',why:'Minele și depozitele cer lemn. Pădure la cel mult 2 celule.',ok:c=>!!c.cnt.lignarius,tool:'lignarius'},
  aur:{t:'Deschide o mină de aur',why:'Se construiește lângă muntele cu filon; cere 30 lemn.',ok:c=>!!c.cnt.aurifodina,tool:'aurifodina'},
  salina:{t:'Deschide o salină',why:'Sarea se exploatează lângă stâncărie și se vinde bine în toată provincia.',ok:c=>!!c.cnt.salina,tool:'salina'},
  pescarie:{t:'Construiește o pescărie pe mal',why:'Fluviul hrănește orașul: peștele ține loc de carne.',ok:c=>!!c.cnt.piscatoria,tool:'piscatoria'},
  emporium:{t:'Construiește un emporium',why:'Depozitul deschide comerțul; cere 20 lemn.',ok:c=>!!c.cnt.emporium,tool:'emporium'},
  vama:{t:'Deschide vama (statio portorii)',why:'Încasează quadragesima și permite comerțul cu neamurile din afara Imperiului.',ok:c=>!!c.cnt.portorium,tool:'portorium'},
  lut:{t:'Deschide o lutărie pe malul râului',why:'Lutul hrănește olăriile, atelierul coroplastic și cuptorul de țigle.',ok:c=>!!c.cnt.lutaria,tool:'lutaria'},
  olarie:{t:'Construiește o olărie',why:'16 lut → 16 vase pe lună.',ok:c=>!!c.cnt.figlina,tool:'figlina'},
  coroplast:{t:'Construiește un atelier coroplastic',why:'Figurine și opaițe turnate în tipare.',ok:c=>!!c.cnt.coroplast,tool:'coroplast'},
  tigle:{t:'Construiește un cuptor de țigle',why:'Țiglele și cărămizile sunt cerute de for, temple și terme.',ok:c=>!!c.cnt.tegularia,tool:'tegularia'},
  sticla:{t:'Construiește o sticlărie la apă',why:'Nisip de râu și lemn → mărgele, pahare, flacoane.',ok:c=>!!c.cnt.vitraria,tool:'vitraria'},
  pietrar:{t:'Construiește un atelier de pietrar',why:'Piatră → statui, altare și stele funerare.',ok:c=>!!c.cnt.lapidaria,tool:'lapidaria'},
  templu:{t:'Ridică un templu',why:'Alege zeul potrivit orașului; templele cer piatră și țigle.',ok:c=>tcount(c)>=1||!!(c.cnt.t_iov||c.cnt.t_lib||c.cnt.t_sil||c.cnt.t_mit),tool:'t_iov'},
  terme:{t:'Construiește termele',why:'Cer apă (fântână sau apeduct), piatră, lemn și țigle.',ok:c=>!!c.cnt.thermae,tool:'thermae'},
  amph:{t:'Ridică amfiteatrul',why:'Cea mai mare construcție a orașului: 300 piatră, 100 lemn, 40 țigle.',ok:c=>!!c.cnt.amph,tool:'amph'}
};
const GI={case:0,apa:1,grau:2,moara:3,paine:4,piata:5,altar:6,ceramica:7,sare:8,forum:9,drum:10,hotar:11};
const GUIDE_M={
  apulum:['case','apa','grau','moara','paine','piata','altar','ceramica','sare','forum','drum','hotar'],
  potaissa:['salina','case','apa','grau','moara','paine','piata','altar','ceramica','terme','forum','drum'],
  ampelum:['lemn','aur','case','apa','grau','moara','paine','piata','templu','emporium','drum'],
  porolissum:['burgus','case','apa','grau','moara','paine','piata','castra','altar','vama','forum'],
  drobeta:['pescarie','case','apa','piata','emporium','drum','grau','moara','paine','altar','terme','forum'],
  micia:['cariera','case','apa','grau','moara','paine','piata','castra','cariera2','emporium','terme'],
  tibiscum:['case','apa','lemn','sticla','grau','moara','paine','piata','castra','altar','forum'],
  romula:['lut','olarie','case','apa','grau','moara','paine','piata','coroplast','tigle','altar','forum'],
  dierna:['pescarie','case','apa','piata','emporium','vama','drum','grau','moara','paine','altar'],
  sarmizegetusa:['cariera','case','apa','grau','moara','paine','piata','pietrar','templu','tigle','forum','amph']
};
const GUIDE_1={apulum:'Canabae lângă castru: 6 locuințe pe drumul care iese pe poarta castrului',potaissa:'',ampelum:'',porolissum:'',drobeta:'',micia:'',tibiscum:'Vicus-ul militar: 6 locuințe pe drumul dinspre castru',romula:'',dierna:'',sarmizegetusa:''};
let GLC=null,GLK='';
function guideList(){const id=S&&S.mode==='campaign'?S.mission:'';if(GLK===id&&GLC)return GLC;GLK=id;const L=GUIDE_M[id];if(!L){GLC=GUIDE;return GLC}GLC=L.map(k=>{let g=GSTEP[k]||GUIDE[GI[k]];if(k==='case'&&GUIDE_1[id])g=Object.assign({},g,{t:GUIDE_1[id]});return g}).filter(Boolean);return GLC}
function guideUpdate(){""")
rep("const i=GUIDE.findIndex(g=>!g.ok(S.c));if(i<0){el.hidden=true;return}\n  const g=GUIDE[i];el.hidden=false;","const GL=guideList();const i=GL.findIndex(g=>!g.ok(S.c));if(i<0){el.hidden=true;return}\n  const g=GL[i];el.hidden=false;")
rep("<span class=\"gd-n\">${i+1}/${GUIDE.length}</span>","<span class=\"gd-n\">${i+1}/${GL.length}</span>")
# ================= castre la toate siturile cu garnizoană atestată =================
rep(" drobeta:{n:'Castrul de la Drobeta',"," micia:{n:'Castrul de la Micia',u:'ala I Hispanorum Campagonum',leg:0,tag:'ALA I',off:-5,hist:'Castrul de la Micia (Vețel), pe malul stâng al Mureșului, este unul dintre cele mai mari castre auxiliare ale Daciei. Aici au staționat în același timp mai multe trupe: ala I Hispanorum Campagonum, cohors II Flavia Commagenorum și numerus Maurorum Miciensium.'},\n tibiscum:{n:'Castrul de la Tibiscum',u:'cohors I Vindelicorum',leg:0,tag:'COH I',hist:'Castrul de la Tibiscum (Jupa) a trecut prin mai multe faze, de la castrul mic de pământ la castrul mare de piatră. Aici au staționat cohors I Sagittariorum, cohors I Vindelicorum și numerus Palmyrenorum Tibiscensium; orașul civil s-a dezvoltat pe celălalt mal al Timișului.'},\n romula:{n:'Fortificația de la Romula',u:'numerus Surorum sagittariorum',leg:0,tag:'N SVR',hist:'La Romula sunt cunoscute fortificații în interiorul orașului și o trupă de arcași sirieni, numerus Surorum sagittariorum, atestată prin ștampile pe cărămizi.'},\n drobeta:{n:'Castrul de la Drobeta',")
rep("const half=D.leg?15:9,depth=D.leg?7:5;let y0=Math.max(2,yr-half),y1=Math.min(N-3,yr+half);","const half=D.leg?15:9,depth=D.leg?7:5;let y0=Math.max(2,yr-half+(D.off||0)),y1=Math.min(N-3,yr+half+(D.off||0));")
rep("G_('Castellum auxiliar funcțional',c.ok.castra?'da':'nu',!!c.ok.castra),G_('Două cariere de piatră'","G_('Relația cu garnizoana ≥ 60',Math.round(st.fortRel==null?30:st.fortRel)+' / 60',(st.fortRel==null?30:st.fortRel)>=60),G_('Două cariere de piatră'")
rep("G_('Castellum auxiliar funcțional',c.ok.castra?'da':'nu',!!c.ok.castra),G_('Două sticlării funcționale'","G_('Relația cu garnizoana ≥ 60',Math.round(st.fortRel==null?30:st.fortRel)+' / 60',(st.fortRel==null?30:st.fortRel)>=60),G_('Două sticlării funcționale'")
rep("micia:['cariera','case','apa','grau','moara','paine','piata','castra','cariera2','emporium','terme'],","micia:['cariera','case','apa','grau','moara','paine','piata','cariera2','emporium','terme'],")
rep("tibiscum:['case','apa','lemn','sticla','grau','moara','paine','piata','castra','altar','forum'],","tibiscum:['case','apa','lemn','sticla','grau','moara','paine','piata','altar','forum'],")
# toate misiunile deblocate
rep("function unlocked(i){if(i===0||MISSIONS[i].open)return true;","function unlocked(i){return true;")
# ================= meniuri reorganizate: bară de file jos, coloane laterale, ecran-lobby =================
CSS3=r'''
/* ---------- aranjament „lobby”: file jos, scurtături pe laterale, misiunea la mijloc ---------- */
:root{--tabh:calc(56px + env(safe-area-inset-bottom,0px))}
#tabs{position:fixed;left:0;right:0;bottom:0;z-index:6;height:var(--tabh);padding-bottom:env(safe-area-inset-bottom,0px);display:grid;grid-template-columns:1fr 1fr 1.25fr 1fr 1fr;background:linear-gradient(#1c2e26,#0f1a16);border-top:1px solid var(--accent);box-shadow:0 -6px 18px rgba(0,0,0,.45)}
#tabs button{position:relative;background:none;border:0;border-right:1px solid rgba(48,71,60,.8);color:var(--muted);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:11.5px;letter-spacing:.04em;cursor:pointer;min-width:0;padding:0 2px}
#tabs button:last-child{border-right:0}
#tabs button .ui{width:23px;height:23px;color:var(--accent);vertical-align:0}
#tabs button:active{transform:scale(.95)}
#tabs button.mid{margin-top:-10px;border:1px solid var(--accent);border-bottom:0;border-radius:12px 12px 0 0;background:linear-gradient(#2f4f40,#1b2c25);color:var(--fg);font-weight:700;font-size:12.5px}
#tabs button.mid .ui{width:27px;height:27px}
body:not(.dockmin) #tabs [data-tb="build"]{background:linear-gradient(rgba(212,162,76,.22),rgba(212,162,76,.05));color:var(--fg)}
.bdg{position:absolute;top:5px;left:calc(50% + 8px);min-width:15px;height:15px;padding:0 3px;border-radius:8px;background:#d9432f;color:#fff;font:700 10px/15px var(--body);text-align:center;box-shadow:0 0 0 1.5px #0f1a16}
.bdg[hidden]{display:none}
#dock{bottom:var(--tabh)!important;padding-bottom:6px!important}
body.dockmin #dock{transform:translateY(calc(100% + var(--tabh) + 12px))!important}
#dockTog{display:none!important}
#rail #btnOverlay,#rail #btnReports,#rail #btnMenu{display:none}
#lrail{position:fixed;z-index:5;left:max(10px, env(safe-area-inset-left, 0px));top:120px;display:flex;flex-direction:column;gap:8px}
#lrail button{position:relative;width:46px;min-height:46px;padding:4px 0 3px;border-radius:12px;background:rgba(21,34,29,.92);border:1px solid var(--line);box-shadow:0 3px 10px rgba(0,0,0,.45);color:var(--fg);display:flex;flex-direction:column;align-items:center;gap:1px;font-size:9.5px;line-height:1.05;cursor:pointer}
#lrail button .ui{width:21px;height:21px;color:var(--accent);vertical-align:0}
#lrail button:active{transform:scale(.92)}
#lrail .bdg{top:-4px;left:auto;right:-4px}
body.railmin #lrail{display:none}
body:not(.railmin) #guide{left:calc(max(10px, env(safe-area-inset-left, 0px)) + 56px)!important;margin:0!important}
#mstrip{justify-content:center}
#msBtn{display:flex;align-items:center;gap:8px;max-width:100%;background:rgba(0,0,0,.22);border:1px solid var(--line);border-radius:999px;padding:3px 12px;cursor:pointer;min-width:0}
#msBtn b{font-family:var(--display);font-size:13px;letter-spacing:.05em;color:var(--fg);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#msBtn small{color:var(--muted);font-size:11.5px;white-space:nowrap}
.pips{display:inline-flex;gap:4px;align-items:center}
.pips i{width:9px;height:9px;transform:rotate(45deg);border:1px solid var(--accent);background:transparent}
.pips i.ok{background:var(--accent)}
/* lobby (ecranul de titlu) */
#title.lobby{display:block;padding:0}
#title.lobby .tt-top,#title.lobby .tt-foot{display:none}
#title.lobby #ttMenu{position:absolute;inset:0;width:auto;display:block}
.lb-bar{position:absolute;left:0;right:0;top:0;display:flex;align-items:center;gap:8px;padding:calc(env(safe-area-inset-top,0px) + 8px) 12px 8px;background:linear-gradient(rgba(12,20,17,.95),rgba(12,20,17,.7));border-bottom:1px solid rgba(212,162,76,.5)}
.lb-pl{display:flex;align-items:center;gap:8px;flex:1;min-width:0}
.lb-pl .ros{width:34px;height:34px;flex:0 0 34px}
.lb-pl b{display:block;font-family:Cinzel,serif;font-size:15px;letter-spacing:.08em;color:#e6b85a;white-space:nowrap}
.lb-pl small{color:#d9cfb6;font-size:11.5px}
.lb-chip{display:inline-flex;align-items:center;gap:5px;background:rgba(0,0,0,.4);border:1px solid var(--line);border-radius:999px;padding:5px 10px;color:var(--fg);font-size:12.5px;cursor:pointer}
.lb-chip .ui{width:15px;height:15px;color:var(--accent);vertical-align:0}
.lb-stage{position:absolute;left:0;right:0;top:calc(env(safe-area-inset-top,0px) + 66px);display:flex;align-items:center;justify-content:center;gap:6px;padding:0 10px}
.lb-st{flex:0 1 260px;min-width:0;text-align:center;background:rgba(12,20,17,.72);border:1px solid rgba(212,162,76,.45);border-radius:12px;padding:6px 10px}
.lb-st b{display:block;font-family:Cinzel,serif;font-size:18px;letter-spacing:.05em;color:#f3ead4;text-shadow:0 2px 8px #000;text-wrap:balance}
.lb-st small{display:block;color:#d9cfb6;font-size:12px;line-height:1.25}
.lb-ar{width:42px;height:42px;flex:0 0 42px;border:0;background:none;color:#f0c35a;font-size:30px;line-height:1;cursor:pointer;text-shadow:0 2px 6px #000}
.lb-ar:active{transform:scale(.88)}
.lb-ms{position:absolute;left:0;right:0;top:calc(env(safe-area-inset-top,0px) + 142px);display:flex;justify-content:center;align-items:flex-start;gap:4px;padding:0 12px}
.lb-m{flex:0 1 84px;min-width:0;display:flex;flex-direction:column;align-items:center;gap:3px;text-align:center;font-size:10.5px;line-height:1.15;color:#efe7d4;text-shadow:0 1px 4px #000}
.lb-m span.ic{width:38px;height:38px;border-radius:9px;border:1px solid rgba(212,162,76,.7);background:rgba(20,32,27,.85);display:flex;align-items:center;justify-content:center}
.lb-m.ok span.ic{background:rgba(147,199,124,.3);border-color:var(--good)}
.lb-m .ui{width:20px;height:20px;color:var(--accent);vertical-align:0}
.lb-dots{color:#d9cfb6;align-self:flex-start;margin-top:12px;letter-spacing:2px}
.lb-col{position:absolute;top:calc(env(safe-area-inset-top,0px) + 236px);display:flex;flex-direction:column;gap:10px}
.lb-col.l{left:max(8px, env(safe-area-inset-left,0px))}.lb-col.r{right:max(8px, env(safe-area-inset-right,0px))}
.lb-col button{position:relative;width:54px;padding:6px 0 4px;border-radius:12px;background:rgba(15,24,20,.82);border:1px solid rgba(212,162,76,.45);color:#efe7d4;font-size:10.5px;line-height:1.1;display:flex;flex-direction:column;align-items:center;gap:2px;cursor:pointer;box-shadow:0 3px 10px rgba(0,0,0,.45)}
.lb-col button .ui{width:24px;height:24px;color:var(--accent);vertical-align:0}
.lb-col button:active{transform:scale(.92)}
.lb-col .bdg{top:-4px;left:auto;right:-4px}
.lb-info{position:absolute;left:50%;transform:translateX(-50%);bottom:calc(var(--tabh) + 106px);width:min(330px,calc(100% - 140px));background:rgba(12,20,17,.78);border:1px solid var(--line);border-radius:10px;padding:8px 10px;font-size:12.5px;line-height:1.35;color:#efe7d4;text-align:center}
.lb-info em{font-style:normal;color:var(--accent)}
.lb-go{position:absolute;left:50%;transform:translateX(-50%);bottom:calc(var(--tabh) + 22px);width:min(300px,62vw);padding:10px 12px 9px;border-radius:14px;border:2px solid #f0c35a;background:linear-gradient(#c8452f,#8f2a1c);color:#fff;font:700 24px Cinzel,serif;letter-spacing:.1em;cursor:pointer;box-shadow:0 6px 0 #5c170e,0 10px 22px rgba(0,0,0,.55);text-shadow:0 2px 0 rgba(0,0,0,.35)}
.lb-go small{display:block;font:500 12px "Alegreya Sans",sans-serif;letter-spacing:.03em;color:#ffe2c9;text-shadow:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lb-go:active{transform:translateX(-50%) translateY(4px);box-shadow:0 2px 0 #5c170e,0 6px 14px rgba(0,0,0,.5)}
.lb-tabs{position:absolute;left:0;right:0;bottom:0;height:var(--tabh);padding-bottom:env(safe-area-inset-bottom,0px);display:grid;grid-template-columns:1fr 1fr 1.25fr 1fr 1fr;background:linear-gradient(#1c2e26,#0f1a16);border-top:1px solid var(--accent)}
.lb-tabs button{position:relative;background:none;border:0;border-right:1px solid rgba(48,71,60,.8);color:var(--muted);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:11.5px;cursor:pointer}
.lb-tabs button .ui{width:23px;height:23px;color:var(--accent);vertical-align:0}
.lb-tabs button.mid{margin-top:-10px;border:1px solid var(--accent);border-bottom:0;border-radius:12px 12px 0 0;background:linear-gradient(#2f4f40,#1b2c25);color:var(--fg);font-weight:700}
.lb-tabs button[disabled]{opacity:.4}
@media (orientation:landscape) and (max-height:560px){.lb-ms,.lb-info{display:none}.lb-col{top:calc(env(safe-area-inset-top,0px) + 60px)}.lb-stage{top:calc(env(safe-area-inset-top,0px) + 56px)}#lrail{flex-direction:row;flex-wrap:wrap;max-width:110px}#mstrip{display:none}}
</style>

<canvas id="map" aria-label="Harta coloniei"></canvas>'''
rep('</style>\n\n<canvas id="map" aria-label="Harta coloniei"></canvas>',CSS3)
rep('<div class="row">\n    <div id="stats"></div>\n  </div>','<div class="row">\n    <div id="stats"></div>\n  </div>\n  <div class="row" id="mstrip"></div>')
MENU_SVG='<svg class="ui" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
rep('<footer id="dock" class="bar">','''<nav id="lrail" aria-label="Scurtături">
  <button data-lr="obj" aria-label="Obiective"><span class="bdg" id="bdObj" hidden></span><span data-ic="flag"></span>Obiective</button>
  <button data-lr="req" aria-label="Cereri oficiale"><span class="bdg" id="bdReq" hidden>!</span><span data-ic="seal"></span>Cereri</button>
  <button data-lr="gods" aria-label="Zei"><span data-ic="laurel"></span>Zei</button>
  <button data-lr="log" aria-label="Jurnal"><span data-ic="log"></span>Jurnal</button>
</nav>
<nav id="tabs" aria-label="Meniu principal">
  <button data-tb="build"><span data-ic="hammer"></span>Construiește</button>
  <button data-tb="trade"><span class="bdg" id="bdTr" hidden>!</span><span data-ic="ship"></span>Comerț</button>
  <button data-tb="city" class="mid"><span data-ic="people"></span>Orașul</button>
  <button data-tb="maps"><span data-ic="map"></span>Hărți</button>
  <button data-tb="menu">'''+MENU_SVG+'''Meniu</button>
</nav>
<footer id="dock" class="bar">''')
rep("function dockH(){const d=$('#dock');return document.body.classList.contains('dockmin')?34:d.offsetHeight}","function dockH(){const d=$('#dock'),t=$('#tabs');return (document.body.classList.contains('dockmin')?0:d.offsetHeight)+(t?t.offsetHeight:0)}")
rep("if(rl)rl.style.top=(HH+14)+'px';","if(rl)rl.style.top=(HH+14)+'px';const lr=$('#lrail');if(lr)lr.style.top=(HH+24)+'px';")
rep("st.rankName||RANKS[st.rank]||'';try{guideUpdate()}catch(e){}","st.rankName||RANKS[st.rank]||'';try{guideUpdate()}catch(e){}try{mstripUpd()}catch(e){}")
JS3=r'''
/* ---------- file jos, coloană de scurtături, banda misiunii ---------- */
function openRep(tab){$('#btnReports').click();setTimeout(()=>{const t=document.querySelector('#sheetTabs [data-tab="'+tab+'"]');if(t)t.click()},0)}
function mstripUpd(){const el=$('#mstrip');if(!el||!S)return;const ms=S.mode==='campaign'?MISSION_BY[S.mission]:null;const g=goals();const dn=g.filter(x=>x.ok).length;
  const nm=ms?(MISSIONS.indexOf(ms)+1)+'. '+ms.n:'Sandbox · '+((MAPT[S.opts&&S.opts.map]||MAPT.vale).n);
  const sig=nm+'|'+g.map(x=>x.ok?1:0).join('');if(el.dataset.sig!==sig){el.dataset.sig=sig;el.innerHTML=`<button id="msBtn" aria-label="Obiectivele misiunii"><b>${nm}</b>${g.length?`<span class="pips">${g.map(x=>`<i class="${x.ok?'ok':''}"></i>`).join('')}</span><small>${dn}/${g.length}</small>`:''}</button>`}
  const bo=$('#bdObj');if(bo){bo.hidden=!g.length||dn===0;bo.textContent=dn}
  const br=$('#bdReq');if(br)br.hidden=!S.st.req;
  const bt=$('#bdTr');if(bt)bt.hidden=!(S.st.boom&&S.st.m<S.st.boom.until)}
(function(){document.querySelectorAll('#tabs [data-ic],#lrail [data-ic]').forEach(e=>{e.outerHTML=ui(e.dataset.ic)});
  $('#mstrip').addEventListener('click',e=>{if(e.target.closest('#msBtn'))openRep('obj')});
  $('#lrail').addEventListener('click',e=>{const b=e.target.closest('[data-lr]');if(b)openRep(b.dataset.lr)});
  $('#tabs').addEventListener('click',e=>{const b=e.target.closest('[data-tb]');if(!b)return;const a=b.dataset.tb;
    if(a==='build'){closeSheet();setDrawer('dock',!document.body.classList.contains('dockmin'))}
    if(a==='trade')openRep('trade');if(a==='city')openRep('eco');if(a==='maps')$('#btnOverlay').click();if(a==='menu')$('#btnMenu').click()})})();
/* ---------- lobby: misiunea la mijloc, cu săgeți; START jos; file ---------- */
let lobSel=-1;
const LB_IC={'Populație':'people','Forum':'forum','Favoarea':'laurel','Terme':'baths','Amfiteatru':'ent','Emporium':'crate','Câștig':'coin','Relația':'shield','Castellum':'shield','Vamă':'seal'};
function lbIcon(l){for(const k in LB_IC)if(l.indexOf(k)===0&&UIC[LB_IC[k]])return ui(LB_IC[k]);return ui('flag')}
function showTitle(){closeModal();try{hideCamp()}catch(e){}const has=hasSave();const tt=$('#title');tt.classList.add('lobby');const cl=campLoad();
  if(lobSel<0){lobSel=MISSIONS.findIndex(m=>!cl.done[m.id]);if(lobSel<0)lobSel=0}
  const m=MISSIONS[lobSel],dn=!!cl.done[m.id],nd=MISSIONS.filter(x=>cl.done[x.id]).length;
  const dc={pop:0,ok:{},cnt:{},hl:[0,0,0,0,0,0],def:0},ds={fav:0,goldOut:0,repelled:0,trd:0,fortRel:0};let gl=[];try{gl=m.goals(dc,ds)}catch(e){}
  const short=l=>l.replace(/ funcțional[ăe]?/,'').replace(/ \(.*\)/,'');
  try{tt.querySelector('.tt-bg').style.backgroundImage=`url(${ART[MART[m.id]||['city','forum','river','winter'][lobSel%4]]})`}catch(e){}
  $('#ttMenu').innerHTML=`
   <div class="lb-bar"><div class="lb-pl"><span class="ros"></span><div><b>Colonia Dacica</b><small>Tres Daciae · anul 200</small></div></div><span class="lb-chip">${ui('laurel')}${nd}/${MISSIONS.length}</span><button class="lb-chip" data-t="snd" aria-label="Sunet">${ui('bell')}${SNDON?'pornit':'oprit'}</button></div>
   <div class="lb-stage"><button class="lb-ar" data-t="prev" aria-label="Misiunea anterioară">◀</button><div class="lb-st"><b>${lobSel+1}. ${m.n}</b><small>${m.sub}</small></div><button class="lb-ar" data-t="next" aria-label="Misiunea următoare">▶</button></div>
   <div class="lb-ms">${gl.slice(0,3).map((x,i)=>`${i?'<span class="lb-dots">···</span>':''}<div class="lb-m ${dn?'ok':''}"><span class="ic">${dn?ui('check'):lbIcon(x.l)}</span>${short(x.l)}</div>`).join('')}</div>
   <div class="lb-col l">${has?`<button data-t="load"><span class="bdg">!</span>${ui('load')}Continuă</button>`:''}<button data-t="sand">${ui('hammer')}Sandbox</button></div>
   <div class="lb-col r"><button data-t="camp">${ui('map')}Harta</button><button data-t="help">${ui('help')}Ghid</button></div>
   <div class="lb-info">${m.prov} · ${MAPT[m.map].n}<br><em>${m.start} → ${m.rank}</em> · ${gl.length} obiective${dn?' · <span class="pos">îndeplinită</span>':''}</div>
   <button class="lb-go" data-t="go">${dn?'DIN NOU':'ÎNCEPE'}<small>${m.n}: ${m.goalTxt}</small></button>
   <div class="lb-tabs"><button data-t="load" ${has?'':'disabled'}>${ui('load')}Continuă</button><button data-t="camp">${ui('map')}Harta</button><button class="mid" data-t="go">${ui('flag')}Campanie</button><button data-t="sand">${ui('hammer')}Sandbox</button><button data-t="help">${ui('help')}Ghid</button></div>`;
  tt.hidden=false;modalOpen=true}
$('#title').addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(!b)return;const a=b.dataset.t;
  if(a==='prev'||a==='next'){lobSel=(lobSel+(a==='next'?1:MISSIONS.length-1))%MISSIONS.length;showTitle()}
  if(a==='go'){campSel=lobSel;campPanel();const g=$('#campGo');if(g)g.click()}});
function showTitleOld(){'''
rep("function showTitle(){",JS3.strip('\n'))
# castre: barăci mai late, turnuri doar la colțuri și la poartă
rep("for(let z=Z0+6;z<GZ-8;z+=13)tower(X1-1.2,z,2);for(let z=GZ+8;z<Z1-5;z+=13)tower(X1-1.2,z,2);","")
rep("for(const s2 of [-1,1])for(let k=0;k<20;k++){const z=GZ+s2*(14+k*9);if(z<Z0+5||z>Z1-5)break;","for(const s2 of [-1,1])for(let k=0;k<20;k++){const z=GZ+s2*(17+k*14);if(z<Z0+8||z>Z1-8)break;")
import re
a=s.index("for(const s2 of [-1,1])for(let k=0;k<20;k++){const z=GZ+s2*(17+k*14)");b=s.index("/* via sagularis",a)
seg=s[a:b];n=seg.count("z-3,")+seg.count("z+3,")
seg=seg.replace("z-3,","z-5,").replace("z+3,","z+5,").replace(",0,3,M3.plaster)",",0,3.4,M3.plaster)").replace(",3,1.6,{axis:'x'",",3.4,2.2,{axis:'x'")
s=s[:a]+seg+s[b:];print('barracks edits',n)
# eroare veche: anunțul incursiunii folosea variabile din afara blocului -> luna se oprea și bucla jocului murea
rep("    st.raid={due:m+3,str,dir};}\n    log('Iscoadele semnalează o ceată de daci liberi dinspre '+dir+' (circa '+str+' luptători). Atac așteptat în '+dateStr(m+3)+'.','bad');","    st.raid={due:m+3,str,dir};\n    log('Iscoadele semnalează o ceată de daci liberi dinspre '+dir+' (circa '+str+' luptători). Atac așteptat în '+dateStr(m+3)+'.','bad');}")
rep("if(acc>=MONTH_MS){acc=0;monthFX();hud();refreshSheet()}","if(acc>=MONTH_MS){acc=0;try{monthFX()}catch(e){console.error(e)}try{hud();refreshSheet()}catch(e){console.error(e)}}")
# mai multă stâncărie accesibilă pe hărțile muntoase
s=s.replace("dierna:{dir:'h',band:[.7,.8],riv:4,cw:1,mt:.84,rk:.74,rel:[['N',.5,.95],['W',.2,.5]]","dierna:{dir:'h',band:[.7,.8],riv:4,cw:1,mt:.84,rk:.74,rel:[['N',.5,.95],['W',.2,.5],[.36,.47,.07,.5]]")
s=s.replace("sarmizegetusa:{dir:'v',band:[.6,.7],riv:1,cw:1,rel:[['S',.4,.92],['N',.26,.62]]","sarmizegetusa:{dir:'v',band:[.6,.7],riv:1,cw:1,rel:[['S',.4,.92],['N',.26,.62],[.32,.42,.07,.5]]")
s=s.replace("[.3,.28,.16,.6],[.72,.2,.12,.45]],fo:.46}","[.3,.28,.16,.6],[.72,.2,.12,.45],[.4,.62,.06,.5]],fo:.46}")
rep("  const yr=pr.dir==='h'?Math.floor(N*.5):Math.floor(N/2)+2;\n  for(let x=0;x<N;x++){const i=idx(x,yr); if(ter[i]!==WA)ter[i]=G; road[i]=1}","  if(pr.out)for(const o of pr.out)stamp(o[0]*N,o[1]*N,o[2]+2.6,(x,y,d)=>{ter[idx(x,y)]=d<o[2]?RK:G});\n  const yr=pr.dir==='h'?Math.floor(N*.5):Math.floor(N/2)+2;\n  for(let x=0;x<N;x++){const i=idx(x,yr); if(ter[i]!==WA)ter[i]=G; road[i]=1}")
s=s.replace("rel:[['N',.5,.95],['W',.2,.5],[.36,.47,.07,.5]]","out:[[.36,.4,2.2]],rel:[['N',.5,.95],['W',.2,.5]]")
s=s.replace("rel:[['S',.4,.92],['N',.26,.62],[.32,.42,.07,.5]]","out:[[.32,.4,2.2]],rel:[['S',.4,.92],['N',.26,.62]]")
s=s.replace("[.72,.2,.12,.45],[.4,.62,.06,.5]],fo:.46}","[.72,.2,.12,.45]],out:[[.42,.62,2.2]],fo:.46}")
s=s.replace("ampelum:{dir:'h',band:[.6,.7],riv:1,keepS:1,cw:1,","ampelum:{dir:'h',band:[.6,.7],riv:1,keepS:1,cw:1,out:[[.34,.42,2.2]],")
# timp mai lung: luna durează 20 s (era 9), termene mai largi la cereri și la incursiuni
rep("const MONTH_MS=9000;","const MONTH_MS=20000;")
rep("due:m+8+((rnd()*5)|0)","due:m+14+((rnd()*7)|0)")
rep("st.raid={due:m+3,str,dir};\n    log('Iscoadele semnalează o ceată de daci liberi dinspre '+dir+' (circa '+str+' luptători). Atac așteptat în '+dateStr(m+3)+'.','bad');}","st.raid={due:m+6,str,dir};\n    log('Iscoadele semnalează o ceată de daci liberi dinspre '+dir+' (circa '+str+' luptători). Atac așteptat în '+dateStr(m+6)+'.','bad');}")
# ================= copaci modelați în Blender (mdl/trees.json): lemn instanțiat + frunziș ancorat pe ramuri =================
rep("let VEGBASE=null;\nfunction buildVegChunk(cx,cy){","""let VEGBASE=null,TREEG=null;
fetch('mdl/trees.json').then(r=>r.ok?r.json():null).then(j=>{if(!j)return;const G={};for(const k in j){const d=j[k];const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(d.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(d.n,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(d.uv,2));g.setIndex(d.i);let h=0;for(let i=1;i<d.p.length;i+=3)h=Math.max(h,d.p[i]);G[k]={geo:g,a:d.a,leaf:d.leaf,bark:d.bark,h}}
  if(G.oak0&&G.beech0&&G.birch0&&G.spruce0){TREEG=G;try{if(typeof S!=='undefined'&&S&&VEGGRP)buildVegetation()}catch(e){}}}).catch(()=>{});
function buildVegChunk(cx,cy){""")
rep("cols={oak:[],beech:[],birch:[],spruce:[]},rocks=[];","""cols={oak:[],beech:[],birch:[],spruce:[]},rocks=[];const wood={};const QY=new THREE.Quaternion(),YAX=new THREE.Vector3(0,1,0);
  const spawnTree=(key,px,py,pz,sc,rot)=>{const TT=TREEG[key];if(!TT)return;(wood[key]=wood[key]||[]).push([px,py,pz,rot,sc]);if(!TT.a.length)return;const lk=TT.leaf,cs=Math.cos(rot),sn=Math.sin(rot);
    for(const a of TT.a){V.set(px+(a[0]*cs+a[2]*sn)*sc,py+a[1]*sc,pz+(-a[0]*sn+a[2]*cs)*sc);
      if(lk==='spruce'){E2.set(-Math.PI/2+.22+a[4],0,0,'YXZ');Q.setFromEuler(E2);QY.setFromAxisAngle(YAX,a[3]+rot+Math.PI/2);QY.multiply(Q);const ln=a[5]*sc;SCL.set(ln,ln,ln);cards.spruce.push(new THREE.Matrix4().compose(V.clone(),QY.clone(),SCL.clone()));cols.spruce.push(.5+.45*a[1]/TT.h)}
      else{E2.set((rr2()-.5)*1.9+a[4]*.4,a[3]+rot+(rr2()-.5)*1.4,(rr2()-.5)*1.9);Q.setFromEuler(E2);const ln=a[5]*Math.max(sc,.6);SCL.set(ln,ln,ln);cards[lk].push(new THREE.Matrix4().compose(V.clone(),Q.clone(),SCL.clone()));cols[lk].push(Math.min(1,.42+.4*a[1]/TT.h+.05*Math.hypot(a[0],a[2])))}}};""")
rep("        if(sp==='spruce'){const Hh=13*s;","""        if(TREEG){const r0=rr2();let key,sc=s;if(r0<.035)key='snag'+(rr2()<.5?0:1);else{key=sp+(rr2()<.5?0:1);sc*=r0<.2?(.45+rr2()*.2):(sp==='spruce'?.93:sp==='oak'?1.06:.98)}spawnTree(key,px,py,pz,sc,rr2()*6.2832);
          continue}
        if(sp==='spruce'){const Hh=13*s;""")
rep("  for(const k in cards){const a=cards[k];if(!a.length)continue;shufflePairs(a,cols[k]);","  for(const k in wood){const a=wood[k],TT=TREEG[k];const im=mk(TT.geo,TT.bark==='birch'?M3.birch:M3.bark,a.length);a.forEach(([x,y,z,r,sc],i)=>{QY.setFromAxisAngle(YAX,r);im.setMatrixAt(i,new THREE.Matrix4().compose(new THREE.Vector3(x,y,z),QY,new THREE.Vector3(sc,sc,sc)))});im.castShadow=true;im.receiveShadow=true;VEGGRP.add(im)}\n  for(const k in cards){const a=cards[k];if(!a.length)continue;shufflePairs(a,cols[k]);")
# ================= copaci, etapa 2: frunziș randat în Blender, salcie, specii după sit =================
rep("leaf_birch:'tex/leaf_birch.png',","leaf_birch:'tex/leaf_birch.png',leaf_spruce:'tex/leaf_spruce.png',leaf_willow:'tex/leaf_willow.png',")
rep("function applyPhotos(){for(const k of ['oak','beech','birch']){const img=PHOTO['leaf_'+k];","function applyPhotos(){for(const k of ['oak','beech','birch','spruce','willow']){const img=PHOTO['leaf_'+k];")
rep("M3.leaf={};for(const k of ['oak','beech','birch','spruce'])M3.leaf[k]=leafMat3(leafTex3(k),k);","M3.leaf={};for(const k of ['oak','beech','birch','spruce'])M3.leaf[k]=leafMat3(leafTex3(k),k);M3.leaf.willow=leafMat3(leafTex3('birch'),'willow');")
rep("cards={oak:[],beech:[],birch:[],spruce:[]},cols={oak:[],beech:[],birch:[],spruce:[]},rocks=[];","cards={oak:[],beech:[],birch:[],spruce:[],willow:[]},cols={oak:[],beech:[],birch:[],spruce:[],willow:[]},rocks=[];")
rep("let VEGBASE=null,TREEG=null;","""let VEGBASE=null,TREEG=null;
/* ponderea speciilor pe sit (pădurea de șes și de deal); pe înălțimi domină fagul și molidul, la apă salcia */
const SITETREE={apulum:[.55,.3,.12,.03],potaissa:[.6,.22,.18,0],ampelum:[.15,.55,.1,.2],porolissum:[.4,.45,.15,0],drobeta:[.82,.08,.1,0],micia:[.55,.3,.15,0],tibiscum:[.5,.35,.15,0],romula:[.9,0,.1,0],dierna:[.45,.45,.1,0],sarmizegetusa:[.15,.5,.1,.25]};
function treeSpecies(x,y,r1,r2){if(TREEG&&TREEG.willow0){let wet=false;for(let dy=-2;dy<=2&&!wet;dy++)for(let dx=-2;dx<=2;dx++){if(inb(x+dx,y+dy)&&S.ter[idx(x+dx,y+dy)]===WA){wet=true;break}}if(wet&&r1<.7)return'willow'}
  const id=S.mode==='campaign'?S.mission:'';const W=SITETREE[id]||[.35,.3,.15,.2];const hi=hAt(x,y)>2.4;const mont=W[3]>0||W[1]>=.45;
  const w=hi?(mont?[.05,.4,.1,.45]:[.3,.5,.2,0]):W;let u=r2*(w[0]+w[1]+w[2]+w[3]);const K=['oak','beech','birch','spruce'];for(let i=0;i<4;i++){if(u<w[i])return K[i];u-=w[i]}return'oak'}""")
rep("const sp=hAt(x,y)>2.4||rr2()<.35?'spruce':['oak','beech','birch'][(rr2()*3)|0];","const sp=TREEG?treeSpecies(x,y,rr2(),rr2()):(hAt(x,y)>2.4||rr2()<.35?'spruce':['oak','beech','birch'][(rr2()*3)|0]);")
rep("const im=mk(TT.geo,TT.bark==='birch'?M3.birch:M3.bark,a.length);","const im=mk(TT.geo,TT.bark==='birch'?M3.birch:TT.bark==='beech'?beechBark():M3.bark,a.length);")
rep("function buildVegChunk(cx,cy){","function beechBark(){if(!M3.beechB){const m=tinted(M3.bark,0xffffff);m.color.setRGB(1.35,1.38,1.42);if(m.normalScale)m.normalScale.multiplyScalar(.35);M3.beechB=m}return M3.beechB}\nfunction buildVegChunk(cx,cy){")
rep("'waternormals – three.js (MIT)'];","'waternormals – three.js (MIT)','copaci și frunziș – modelate în Blender pentru joc'];")
rep("diffuseColor.rgb=mix(diffuseColor.rgb*uSTint,au*lum*2.3,","diffuseColor.rgb=mix(diffuseColor.rgb*uSTint,au*lum*3.1,")

# etapa 3: arbuști la liziere, trunchiuri căzute, copaci izolați pe pajiști; refacerea unui bloc când se construiește peste ei
rep("    if(t===RK)for(let k=0;k<3;k++){sd=(x*331+y*7+k)%2147483646+1;","""    if(TREEG&&!S.bid[i]&&!S.road[i]){sd=(x*5381+y*33797)%2147483646+1;
      if(t===F){let edge=false;for(const[a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){if(inb(x+a,y+b)){const tt=S.ter[idx(x+a,y+b)];if(tt===G||tt===CL)edge=true}}
        if(edge){const n=1+(rr2()<.5?1:0);for(let k=0;k<n;k++){const px=(x+.1+rr2()*.8)*T3,pz=(y+.1+rr2()*.8)*T3;spawnTree('shrub'+(rr2()<.5?0:1),px,hAt(px/T3,pz/T3)-.05,pz,.8+rr2()*.5,rr2()*6.2832)}}
        if(rr2()<.045){const px=(x+.5)*T3,pz=(y+.5)*T3;spawnTree('log0',px,hAt(x+.5,y+.5),pz,.8+rr2()*.4,rr2()*6.2832)}}
      else if((t===G||t===CL)&&!inFort(x,y)){const h1=phash(x,y,77);
        if(h1<VEGSOLO){const px=(x+.3+rr2()*.4)*T3,pz=(y+.3+rr2()*.4)*T3;let sp2=treeSpecies(x,y,rr2()*.9,rr2());if(sp2==='spruce')sp2='oak';spawnTree(sp2+(rr2()<.5?0:1),px,hAt(px/T3,pz/T3),pz,1.05+rr2()*.3,rr2()*6.2832)}
        else if(h1<VEGSOLO+.022){const px=(x+.2+rr2()*.6)*T3,pz=(y+.2+rr2()*.6)*T3;spawnTree('shrub'+(rr2()<.5?0:1),px,hAt(px/T3,pz/T3)-.05,pz,.7+rr2()*.5,rr2()*6.2832)}}}
    if(t===RK)for(let k=0;k<3;k++){sd=(x*331+y*7+k)%2147483646+1;""")
rep("const mk=(base,mat,n)=>{const im=new THREE.InstancedMesh(chunkGeo(base,cx,cy),mat,n);im.userData.own=true;","const mk=(base,mat,n)=>{const im=new THREE.InstancedMesh(chunkGeo(base,cx,cy),mat,n);im.userData.own=true;im.userData.ck=cx+'_'+cy;")
rep("function beechBark(){","""const VEGSOLO=.014;
/* când se construiește peste un copac izolat sau un arbust, blocul de vegetație se reface */
function vegTouch(x,y,s){if(!TREEG||!VEGGRP)return;let hit=false;for(let yy=y;yy<y+s&&!hit;yy++)for(let xx=x;xx<x+s;xx++){if(phash(xx,yy,77)<VEGSOLO+.022){hit=true;break}}if(!hit)return;
  const cx=(x/VCH)|0,cy=(y/VCH)|0,ck=cx+'_'+cy;if(VEGQ.some(c=>c[0]===cx&&c[1]===cy))return;
  for(const o of VEGGRP.children.slice()){if(o.userData.ck===ck){VEGGRP.remove(o);if(o.userData.own)o.geometry.dispose()}}VEGLEAF=VEGLEAF.filter(o=>o.userData.ck!==ck);try{buildVegChunk(cx,cy)}catch(e){}}
function beechBark(){""")
rep("  S.ruins=S.ruins.filter(r=>!(r.x>=x&&r.x<x+d.s&&r.y>=y&&r.y<y+d.s));\n  dirty=true;mmT=-1e9; return true;","  S.ruins=S.ruins.filter(r=>!(r.x>=x&&r.x<x+d.s&&r.y>=y&&r.y<y+d.s));\n  try{vegTouch(x,y,d.s)}catch(e){}\n  dirty=true;mmT=-1e9; return true;")
rep("    S.road[i]=1;S.st.money-=2;n++;","    S.road[i]=1;S.st.money-=2;n++;try{vegTouch(x,y,1)}catch(e){}")
# nivel de detaliu în patru trepte pentru frunziș
rep("function applyLOD(){const z=VIEW.zoom;const k=z<.45?0:z<.75?1:2;const frac=[.32,.6,1][k];","function applyLOD(){const z=VIEW.zoom;const k=z<.45?0:z<.75?1:2;const frac=z<.45?.28:z<.75?.5:z<1.3?.75:1;")
# pâlpâire: rezoluția adaptivă urca și cobora la nesfârșit și golea ecranul la fiecare schimbare
rep("  const dt=now-(LASTFR||now);LASTFR=now;if(dt>0&&dt<200)FRAMEEMA=FRAMEEMA*.92+dt*.08;","  const dt=now-(LASTFR||now);LASTFR=now;const act=now-LASTIN<2000;if(act&&dt>0&&dt<120)FRAMEEMA=FRAMEEMA*.92+dt*.08;")
rep("if(now-DPRT>2500){DPRT=now;const max=Math.min(DPRCAP,window.devicePixelRatio||1);let nd=DPRCUR;if(FRAMEEMA>26&&DPRCUR>1)nd=Math.max(1,DPRCUR-.25);else if(FRAMEEMA<15&&DPRCUR<max)nd=Math.min(max,DPRCUR+.25);if(nd!==DPRCUR){DPRCUR=nd;R3.setPixelRatio(nd);R3.setSize(W,H,true)}}","if(act&&now-DPRT>4000){DPRT=now;let nd=DPRCUR;if(FRAMEEMA>30&&DPRCUR>1)nd=Math.max(1,DPRCUR-.25);if(nd!==DPRCUR){DPRCUR=nd;FRAMEEMA=18;R3.setPixelRatio(nd);R3.setSize(W,H,true);try{R3.render(SC,CAM3)}catch(e){}}}")

# ================= munți și dealuri: relief care urcă treptat, creste, stâncă doar pe pante abrupte, păduri pe versanți =================
rep("  for(let j=0;j<TFN;j++)for(let i=0;i<TFN;i++){const k=j*TFN+i;let h=0;for(let c=0;c<6;c++)h+=FW[k*6+c]*HM[c];const n=pfbm(i/14,j/14,64,S.seed%997,4);h+=FW[k*6+MT]*(n-.3)*16+FW[k*6+RK]*(n-.5)*3+(n-.5)*.4;H3[k]=h}",
"""  /* distanța (în celule) până la marginea masivului: înălțimea crește treptat spre interior, nu ca un podiș */
  const D=new Float32Array(N*N).fill(-1);{const q=[];for(let i=0;i<N*N;i++){const t=S.ter[i];if(t!==MT&&t!==RK){D[i]=0;q.push(i)}}for(let h=0;h<q.length;h++){const i=q[h],x=i%N,y=(i/N)|0;for(const[a,b] of [[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,-1],[1,-1],[-1,1]]){const xx=x+a,yy=y+b;if(xx<0||yy<0||xx>=N||yy>=N)continue;const k=yy*N+xx;if(D[k]<0){D[k]=D[i]+(a&&b?1.41:1);q.push(k)}}}for(let i=0;i<N*N;i++)if(D[i]<0)D[i]=8}
  const dAt=(tx,ty)=>{const fx=clamp(tx-.5,0,N-1.001),fy=clamp(ty-.5,0,N-1.001),x=fx|0,y=fy|0,ax=fx-x,ay=fy-y;const a=D[y*N+x],b=D[y*N+x+1],c=D[(y+1)*N+x],d=D[(y+1)*N+x+1];return a+(b-a)*ax+(c-a)*ay+(a-b-c+d)*ax*ay};
  const sd=S.seed%997;
  for(let j=0;j<TFN;j++)for(let i=0;i<TFN;i++){const k=j*TFN+i;let h=0;for(let c=0;c<6;c++)if(c!==MT&&c!==RK)h+=FW[k*6+c]*HM[c];const n=pfbm(i/14,j/14,64,sd,4);
    const wm=FW[k*6+MT],wr=FW[k*6+RK];if(wm+wr>.001){const d=dAt(i/TFR,j/TFR);const r1=1-Math.abs(2*pfbm(i/24+31,j/24+17,64,sd+5,3)-1),r2=1-Math.abs(2*pfbm(i/9+7,j/9+3,64,sd+9,3)-1);
      const hM=Math.min(d,11)*2.3*(.5+n)+r1*r1*Math.min(d,7)*2.4+r2*Math.min(d,4)*.35;const hR=Math.min(d,5)*1.2*(.55+.9*n)+r1*Math.min(d,3)*.8+r2*.2;
      h+=wm*(1.6+hM)+wr*(1.4+hR)}
    h+=(n-.5)*.4;H3[k]=h}""")
# stâncă doar pe pantă; pe porțiunile domoale ale munților: pajiște
rep("float lum=dot(cc,vec3(.3,.59,.11));float fw=grn*(1.-smoothstep(.09,.16,lum));float gw=grn-fw;","float lum=dot(cc,vec3(.3,.59,.11));float fw=grn*(1.-smoothstep(.09,.16,lum));float gw=grn-fw;float gm=gry*smoothstep(.6,.8,vWN.y)*(.7+.3*smoothstep(.35,.6,dd2.r));gry-=gm;")
rep("vec3 rat=gw*pg+fw*pf+sol*ps+gry*pr;","vec3 rat=(gw+gm)*pg+fw*pf+sol*ps+gry*pr;")
rep("vec3 nat=gw*vec3(1.127,1.049,.395)+","vec3 nat=gw*vec3(1.127,1.049,.395)+gm*vec3(.74,1.2,.34)+")
rep("float kk=gw*uPhA.x+fw*.5+sol*.6+gry*.8;vec3 tg=mix(cc,nat*lum,kk)*uPhA.y;","float kk=gw*uPhA.x+fw*.5+sol*.6+gry*.8+gm*.9;vec3 tg=mix(cc,nat*mix(lum,.24,gm),kk)*uPhA.y;")
# bolovanii vechi dispar când există stâncile modelate; aflorimente pe pante, păduri pe versanții domoli
rep("    if(t===RK)for(let k=0;k<3;k++){sd=(x*331+y*7+k)%2147483646+1;","    if(t===RK&&!(TREEG&&TREEG.rock0))for(let k=0;k<3;k++){sd=(x*331+y*7+k)%2147483646+1;")
rep("    if(t===MT)for(let k=0;k<3;k++){sd=(x*977+y*13+k)%2147483646+1;","    if(t===MT&&!(TREEG&&TREEG.rock0))for(let k=0;k<3;k++){sd=(x*977+y*13+k)%2147483646+1;")
rep("        else if(h1<VEGSOLO+.022){const px=(x+.2+rr2()*.6)*T3,pz=(y+.2+rr2()*.6)*T3;spawnTree('shrub'+(rr2()<.5?0:1),px,hAt(px/T3,pz/T3)-.05,pz,.7+rr2()*.5,rr2()*6.2832)}}}",
"""        else if(h1<VEGSOLO+.022){const px=(x+.2+rr2()*.6)*T3,pz=(y+.2+rr2()*.6)*T3;spawnTree('shrub'+(rr2()<.5?0:1),px,hAt(px/T3,pz/T3)-.05,pz,.7+rr2()*.5,rr2()*6.2832)}}
      else if((t===RK||t===MT)&&TREEG.rock0){const sl=Math.hypot(hAt(x+1,y+.5)-hAt(x,y+.5),hAt(x+.5,y+1)-hAt(x+.5,y)),hh=hAt(x+.5,y+.5);
        if(rr2()<(sl>6?.6:sl>4.2?.16:.025)){const n=1;for(let k=0;k<n;k++){const px=(x+.15+rr2()*.7)*T3,pz=(y+.15+rr2()*.7)*T3;const sc=(sl>6?1.6:.8)+rr2()*rr2()*3.2;spawnTree('rock'+((rr2()*3)|0),px,hAt(px/T3,pz/T3)-.25*sc,pz,sc,rr2()*6.2832)}}
        if(sl<5.6&&hh<27&&rr2()<(t===MT?.62:.5)){const px=(x+.2+rr2()*.6)*T3,pz=(y+.2+rr2()*.6)*T3;const sp2=treeSpecies(x,y,1,rr2());spawnTree(sp2+(rr2()<.5?0:1),px,hAt(px/T3,pz/T3),pz,(.75+rr2()*.5)*(sp2==='spruce'?.93:1),rr2()*6.2832)}}}""")
rep("const im=mk(TT.geo,TT.bark==='birch'?M3.birch:TT.bark==='beech'?beechBark():M3.bark,a.length);","const im=mk(TT.geo,TT.bark==='birch'?M3.birch:TT.bark==='beech'?beechBark():TT.bark==='rock'?cliffMat():M3.bark,a.length);")
rep("function beechBark(){","function cliffMat(){if(!M3.cliffR){let m=M3.rock;try{if(PHOTO.cliff_d&&PHOTO.cliff_n){m=new THREE.MeshStandardMaterial({map:photoTex(PHOTO.cliff_d,true),normalMap:photoTex(PHOTO.cliff_n,false),roughness:.95,metalness:0});m.color.setRGB(.6,.58,.54);m.envMapIntensity=.4;m.userData={ws:1,snow:1};MATREG.push(m);try{addRoofSnow(m)}catch(e){}}}catch(e){}M3.cliffR=m}return M3.cliffR}\nfunction beechBark(){")
# ================= case: șir prin glisare, coloniști care vin de la marginea hărții, loturi fără drum părăsite, modele Blender =================
rep("house:{n:'Locuință',cat:'casa',s:1,cost:10,style:'house',desc:'Lot de casă. Coloniștii vin dacă există drum la cel mult 2 celule.'}","house:{n:'Locuință',cat:'casa',s:1,cost:10,drag:'line',style:'house',desc:'Lot de casă. Atinge pentru un lot sau ține apăsat și glisează pentru un șir. Coloniștii sosesc de la marginea hărții dacă există drum la cel mult 2 celule; un lot rămas fără drum trei luni este părăsit.'}")
rep("    if(tool==='road')buildRoads(tiles);else clearTiles(tiles);hud();return}","    if(tool==='road')buildRoads(tiles);else if(tool==='house')placeRow(tiles);else clearTiles(tiles);hud();return}")
rep("function linePath(a,b){","""function placeRow(tiles){let n=0,why='';for(const[x,y] of tiles){if(!inb(x,y))continue;const e=canPlace('house',x,y);if(e){why=why||e;if(e.indexOf('Fonduri')===0)break;continue}if(place('house',x,y))n++}if(!n&&why)flash(why);else if(n>1)flash(n+' loturi de casă trasate. Coloniștii pornesc de la marginea hărții.')}
/* coloniști: un grup pornește de la capătul drumului imperial și merge până la lotul nou */
let SETTLERS=[],SETT=0;const SETTSET=new Set();
function spawnSettlers(b,vis){if(SETTLERS.length>16)return false;let yr=S.st.viaY;if(yr==null)yr=Math.floor(N/2);const fromE=!(S.fort)||b.x>N*.25;const g={hid:b.id,x:fromE?N-.6:S.fort?S.fort.x1+1.2:.2,y:yr,vis:!!vis,mem:[],dir:[fromE?-1:1,0]};const n=3+((b.id*7)%3);const K=['man','woman','child','man','woman'];for(let i=0;i<n;i++)g.mem.push({kind:K[i],off:-i*.5,side:((i%2)-.5)*.45,ph:i*1.7,tint:(typeof DYE!=='undefined'&&DYE.length)?DYE[(b.id+i*3)%DYE.length]:null});SETTLERS.push(g);if(!vis)SETTSET.add(b.id);return true}
function updSettlers(dt){if(!S)return;SETT+=dt;if(SETT>1){SETT=0;for(const b of S.b){if(b.type==='house'&&b.settled===0&&!SETTSET.has(b.id)&&!(b.cons>0)&&houseRoad(b))spawnSettlers(b,false)}}
  for(let i=SETTLERS.length-1;i>=0;i--){const g=SETTLERS[i],b=S.bm.get(g.hid);if(!b){SETTLERS.splice(i,1);SETTSET.delete(g.hid);continue}
    const sp=dt*2.2,dx=b.x-g.x,dy=b.y-g.y;
    if(Math.abs(dx)>.05){g.x+=Math.sign(dx)*Math.min(Math.abs(dx),sp);g.dir=[Math.sign(dx),0]}
    else if(Math.abs(dy)>.05){g.y+=Math.sign(dy)*Math.min(Math.abs(dy),sp);g.dir=[0,Math.sign(dy)]}
    else{SETTLERS.splice(i,1);if(!g.vis){SETTSET.delete(g.hid);b.settled=1;const add=Math.max(0,Math.min(LV[b.lvl].cap-b.pop,g.mem.length+1));b.pop+=add;dirty=true;BLDSIG='';try{floatAt(b,'+'+add+' coloniști','good')}catch(e){}}}}}
function linePath(a,b){""")
rep("if(type==='house'){b.lvl=0;b.pop=0;b.starve=0;b.decay=0}","if(type==='house'){b.lvl=0;b.pop=0;b.starve=0;b.decay=0;b.settled=0}")
rep("for(const h of houses){if(left<=0)break;if(!h.ok)continue;","for(const h of houses){if(left<=0)break;if(!h.ok||h.settled===0)continue;")
rep("let inc=0,short=0,fed=0,free=0;\n  for(const h of houses){\n    const i=idx(h.x,h.y);\n","let inc=0,short=0,fed=0,free=0,goneNR=0;\n  for(const h of houses){\n    const i=idx(h.x,h.y);\n    if(!(h.cons>0)&&!houseRoad(h)){h.nr=(h.nr||0)+1;if(h.nr>=3){if(!goneNR++)log('Loturile de casă rămase fără drum au fost părăsite.','bad');removeB(h,false);continue}try{if(h.nr===1)floatAt(h,'Fără drum','bad')}catch(e){}}else h.nr=0;\n")
rep("  st.imm=imm;","  st.imm=imm;try{if(imm>0){const hs=houses.filter(h=>h.ok&&h.settled!==0&&S.bm.has(h.id));if(hs.length)spawnSettlers(hs[(rnd()*hs.length)|0],true)}}catch(e){}")
rep("function updWalkers(dt){","function updWalkers(dt){try{updSettlers(dt)}catch(e){}")
rep("  for(const k in WALKR)rigCommit(WALKR[k],cnt[k]);updCarts()}","""  for(const g of SETTLERS){const yaw=Math.atan2(g.dir[0],g.dir[1]);for(const m of g.mem){const R=WALKR[m.kind];if(!R||cnt[m.kind]>=R.cap)continue;const tx=g.x+g.dir[0]*m.off-g.dir[1]*m.side,ty=g.y+g.dir[1]*m.off+g.dir[0]*m.side;const x=(tx+.5)*T3,z=(ty+.5)*T3;const ti=idx(Math.min(N-1,Math.max(0,Math.floor(tx+.5))),Math.min(N-1,Math.max(0,Math.floor(ty+.5))));const y=S.ter[ti]===WA?1.62:hAt(x/T3,z/T3)+.1;rigSet(R,cnt[m.kind]++,x,y,z,yaw,m.kind==='child'?.62:1,m.ph,(speed>0&&!modalOpen)?1:0,m.tint)}}
  for(const k in WALKR)rigCommit(WALKR[k],cnt[k]);updCarts()}""")
# case modelate în Blender (niveluri 1-3, câte trei variante)
rep("B3.house=b=>{\n  const L=T3,v=b.id%3,lv=b.lvl,empty=b.pop<=0&&lv===0;","""let HOUSEG=null;
fetch('mdl/houses.json').then(r=>r.ok?r.json():null).then(j=>{if(!j||!j.h1_0)return;HOUSEG=j;try{for(const k of Array.from(PROTO.keys()))if(k[0]==='h')PROTO.delete(k);BLDSIG=''}catch(e){}}).catch(()=>{});
function houseMdl(M){for(const k in M){const d=M[k],mat=M3[k]||M3.plaster;const ws=(mat.userData&&mat.userData.ws)||2.4;const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(d.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(d.n,3));const uv=new Float32Array(d.uv.length);for(let i=0;i<uv.length;i++)uv[i]=d.uv[i]/ws;g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));m3(g,mat)}}
B3.house=b=>{
  const L=T3,v=b.id%3,lv=b.lvl,empty=b.pop<=0&&lv===0;
  if(!empty&&HOUSEG&&lv>=1&&lv<=3&&HOUSEG['h'+lv+'_'+v]){houseMdl(HOUSEG['h'+lv+'_'+v]);if(lv===1){woodpile(8.6,3.2,4);cyl3(.22,.18,.5,1.6,0,9.1,M3.pot,10)}else if(lv===2){const g=new THREE.LatheGeometry([[0,0],[.18,.25],[.32,.7],[.3,1.1],[.12,1.35],[.1,1.6]].map(a=>new THREE.Vector2(a[0],a[1])),10);g.translate(9.1,0,8.2);m3(g,M3.pot)}return}""")

# ---- iarnă: zăpadă petic cu petic, fără alb ars; drumurile rămân vizibile
rep("{float sn=uSnow*smoothstep(.25,.62,dt2*.6+dt*.55);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.89,.93),sn);}",
    "{float big=texture2D(detMap,vTW.xz*.0031).r*texture2D(detMap,vTW.xz*.0127+.37).g*4.;float sn=uSnow*clamp(.42+.5*smoothstep(.55,1.5,big)+.22*(dt2-.5),0.,1.)*mix(.75,1.,smoothstep(.3,.6,dt));vec3 sc=vec3(.47,.5,.56)*mix(.82,1.1,dt3);diffuseColor.rgb=mix(diffuseColor.rgb*mix(1.,.7,uSnow),sc,sn);}")
rep("diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.88,.9,.94),sk*.92);}')};\n  m.customProgramCacheKey=()=>'rs4|'",
    "sk*=mix(.22,1.,smoothstep(.25,1.8,vGY));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.56,.59,.64),sk*.85);}')};\n  m.customProgramCacheKey=()=>'rs5|'")
