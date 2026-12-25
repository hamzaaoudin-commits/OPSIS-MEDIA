#!/usr/bin/env node
/* OPSIS — assemble l'application.
     node tools/build.js
   Produit :
     app.html        application autonome (données embarquées) : s'ouvre telle quelle, sans serveur
     app/            version à déployer : index.html léger + data/*.json + sw.js + manifest
   Configuration optionnelle : opsis.config.json { supabaseUrl, supabaseAnonKey, launchDate } */
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=path.join(__dirname,'..');
const rd=p=>fs.readFileSync(path.join(root,p),'utf8');
const wr=(p,c)=>{fs.mkdirSync(path.dirname(path.join(root,p)),{recursive:true});fs.writeFileSync(path.join(root,p),c);};
let cfg={launchDate:'2027-01-04'};
try{Object.assign(cfg,JSON.parse(rd('opsis.config.json')));}catch(e){}
const shell=rd('src/shell.html');
const runtime=fs.readdirSync(path.join(root,'src/runtime')).filter(f=>f.endsWith('.js')).sort().map(f=>rd('src/runtime/'+f)).join('\n');
let content=rd('data/content.json');const covers=rd('data/covers.json');
/* « Une vie en épisodes » : data/lives.json (id du portrait -> épisodes) est fusionné dans le contenu */
try{const lv=JSON.parse(rd('data/lives.json')),cj=JSON.parse(content);cj.LIVES=lv;content=JSON.stringify(cj);}catch(e){}
/* extensions « 15 minutes » : fichiers data/*.json fusionnés à l'exécution par le site (voir loadSnapshot) et ici, à la fabrication, pour l'app autonome */
const OVL=['adventure_stories_15m.json','crime_mystery_15m.json','personnes_finance_15m.json','personnes_identites_15m.json','histoire_15m_extension.json','lives_15m.json','15m_three_stories.json','long15.json'];
const ovl=OVL.map(n=>{try{return JSON.parse(rd('data/'+n));}catch(e){return null;}});
const ver=crypto.createHash('sha1').update(shell+runtime+content.length+covers.length+JSON.stringify(cfg)+JSON.stringify(ovl)).digest('hex').slice(0,10);
const safe=j=>j.replace(/<\//g,'<\\/').replace(/<!--/g,'<\\!--');
const cfgTag=(extra)=>'<script>window.OPSIS_CONFIG=Object.assign('+JSON.stringify(Object.assign({},cfg,extra||{}))+',window.OPSIS_CONFIG||{});</script>';
const rt='<script>\n'+runtime+'\n</script>';
const fontsCss=rd('src/fonts.css');
const fontsInline=()=>fontsCss.replace(/url\(fonts\/([^)]+)\)/g,(m,f)=>'url(data:font/woff2;base64,'+fs.readFileSync(path.join(root,'src/fonts',f)).toString('base64')+')');
/* images de démarrage iOS : noir plein, pour qu'aucun fond blanc ne précède l'intro */
const STARTUP=[[430,932,3],[428,926,3],[414,896,3],[414,896,2],[393,852,3],[390,844,3],[375,812,3],[375,667,2],[320,568,2],[834,1194,2],[820,1180,2],[810,1080,2],[768,1024,2],[1024,1366,2],[440,956,3],[420,912,3],[402,874,3],[834,1210,2],[1032,1376,2],[744,1133,2],[834,1112,2]];
function blackPng(w,h){const z=require('zlib');const raw=Buffer.alloc((w*3+1)*h);const crcT=[];for(let n=0;n<256;n++){let c=n;for(let k=0;k<8;k++)c=c&1?0xedb88320^(c>>>1):c>>>1;crcT[n]=c>>>0;}
const crc=b=>{let c=0xffffffff;for(const x of b)c=crcT[(c^x)&255]^(c>>>8);return(c^0xffffffff)>>>0;};
const ch=(t,d)=>{const l=Buffer.alloc(4);l.writeUInt32BE(d.length);const td=Buffer.concat([Buffer.from(t),d]);const c=Buffer.alloc(4);c.writeUInt32BE(crc(td));return Buffer.concat([l,td,c]);};
const ih=Buffer.alloc(13);ih.writeUInt32BE(w,0);ih.writeUInt32BE(h,4);ih[8]=8;ih[9]=2;
return Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),ch('IHDR',ih),ch('IDAT',z.deflateSync(raw,{level:9})),ch('IEND',Buffer.alloc(0))]);}
STARTUP.forEach(d=>wr('app/startup/'+d[0]*d[2]+'x'+d[1]*d[2]+'.png',blackPng(d[0]*d[2],d[1]*d[2])));
function page(inlineData,extra){
  let h=shell.replace('<!--OPSIS:CONFIG-->',cfgTag(extra)+(extra&&extra.lite?'\n<link rel="manifest" href="manifest.webmanifest">'+STARTUP.map(d=>`<link rel="apple-touch-startup-image" media="(device-width: ${d[0]}px) and (device-height: ${d[1]}px) and (-webkit-device-pixel-ratio: ${d[2]}) and (orientation: portrait)" href="startup/${d[0]*d[2]}x${d[1]*d[2]}.png">`).join('\n'):'')).replace('<!--OPSIS:RUNTIME-->',()=>rt);
  h=h.replace('<!--OPSIS:FONTS-->',()=>'<style>\n'+(inlineData?fontsInline():fontsCss)+'</style>');
  h=h.replace('<!--OPSIS:DATA-->',()=>inlineData?'<script type="application/json" id="opsis-data">'+safe(inlineData)+'</script>':'');
  return h;
}
/* 1) autonome */
const c=JSON.parse(content);c.COVERS=JSON.parse(covers);
c.TH=c.TH||{};
let packData='';
(function applyOverlays(c){
  /* même ordre et mêmes règles que loadSnapshot (src/runtime/10_content.js) */
  const find=(id,fn)=>{for(const k of Object.keys(c.D||{})){const a=c.D[k]||[];for(let i=0;i<a.length;i++)if(a[i]&&a[i].id===id){fn(a[i]);return true;}}return false;};
  const [adv,crime,fin,ident,hist,lives,three,long15]=ovl;
  if(adv){Object.keys(adv.stories||{}).forEach(id=>find(id,s=>{s.body=adv.stories[id].body;if(adv.stories[id].src)s.src=adv.stories[id].src;}));c.FMT=Object.assign(c.FMT||{},adv.FMT||{});}
  if(crime){Object.keys(crime.stories||{}).forEach(id=>{const it=crime.stories[id];find(id,s=>{if(it.append)s.body=(s.body||[]).concat(it.append);if(it.body)s.body=it.body;});});c.FMT=Object.assign(c.FMT||{},crime.FMT||{});}
  const people=pack=>{if(!pack)return;Object.keys(pack.stories||{}).forEach(id=>{const it=pack.stories[id];const ok=find(id,s=>{if(it.append)s.body=(s.body||[]).concat(it.append);if(it.body)s.body=it.body;if(it.src)s.src=it.src;});if(!ok&&it.data&&it.series){c.D[it.series]=c.D[it.series]||[];c.D[it.series].push(it.data);}});c.FMT=Object.assign(c.FMT||{},pack.FMT||{});Object.keys(pack.FIN||{}).forEach(id=>{c.FIN=c.FIN||{};c.FIN[id]=Object.assign(c.FIN[id]||{},pack.FIN[id]);});};
  people(fin);people(ident);
  if(hist){Object.keys(hist.stories||{}).forEach(id=>find(id,s=>{if(Array.isArray(s.body))s.body=s.body.concat(hist.stories[id]||[]);}));c.FMT=Object.assign(c.FMT||{},hist.FMT||{});
    if(hist.rewrites){Object.keys(hist.rewrites).forEach(id=>find(id,s=>{const rw=hist.rewrites[id],wc=b=>(b||[]).join(' ').split(/\s+/).length;if(Array.isArray(rw.body)&&wc(rw.body)<wc(s.body))return;if(rw.name)s.name=rw.name;if(rw.sub)s.sub=rw.sub;if(Array.isArray(rw.body))s.body=rw.body;if(rw.src)s.src=rw.src;}));}}
  if(lives&&lives.stories){Object.keys(lives.stories).forEach(id=>{const life=(c.LIVES||{})[id];if(!life||!Array.isArray(life.eps))return;(lives.stories[id]||[]).forEach(ep=>{if(!life.eps.some(e=>e.t===ep.t))life.eps.push(ep);});});}
  if(three){const ent=three.stories||{};Object.keys(ent).forEach(id=>{const it=ent[id];let tg=null;
      if(id==='pe01')find(id,s=>{tg=s;});else if(id==='pt00')tg=c.BOOK&&c.BOOK.prologue;else if(id==='pt53')tg=c.BOOK&&c.BOOK.kanye;
      if(tg&&Array.isArray(tg.body)){
        if(it.before&&Array.isArray(it.append)){const bi=tg.body.indexOf(it.before);if(bi>=0)tg.body.splice(bi,0,...it.append);else tg.body=tg.body.concat(it.append);}
        if(it.replaceFrom&&Array.isArray(it.tail)){const ri=tg.body.indexOf(it.replaceFrom);if(ri>=0)tg.body.splice(ri,tg.body.length-ri,...it.tail);}
        if(it.src&&id==='pe01')tg.src=it.src;
        if(it.src&&id==='pt00'&&c.BSRC)c.BSRC.pro=it.src;
        if(it.src&&id==='pt53'&&c.BSRC)c.BSRC['Kanye West']=it.src;
        if(id==='pt00'||id==='pt53')tg.words=tg.body.join(' ').split(/\s+/).filter(Boolean).length;}});
    c.FMT=Object.assign(c.FMT||{},three.FMT||{});}
  if(long15&&long15.stories){Object.keys(long15.stories).forEach(id=>{const it=long15.stories[id];let tg=null,por=null;
      find(id,s=>{tg=s;});
      if(!tg&&c.BOOK&&c.BOOK.portraits){por=c.BOOK.portraits.find(x=>x.id===id)||null;tg=por;}
      if(!tg)return;
      if(Array.isArray(it.body)){tg.body=it.body;if(por||tg.words!=null)tg.words=it.body.join(' ').split(/\s+/).filter(Boolean).length;}
      if(it.src){if(por&&c.BSRC)c.BSRC[por.name]=it.src;else tg.src=it.src;}});
    c.FMT=Object.assign(c.FMT||{},long15.FMT||{});}
  packData=JSON.stringify(c);   /* paquet de textes pour l'app native : tout sauf le flux, lu à part */
  /* flux de publication (data/feed.json) : mêmes règles que applyRows, appliqué après les extensions */
  try{const rows=(JSON.parse(rd('data/feed.json')).rows||[]).filter(r=>r&&r.id&&r.data&&r.series&&(!r.published_at||r.published_at<=new Date().toISOString()));
    const pos={};
    rows.forEach(r=>{const n=r.series.toUpperCase()+'D',arr=c.D[n];if(!arr)return;const ps=pos[n]||(pos[n]=arr.map((_,i)=>i));let i=arr.findIndex(x=>x.id===r.id);
      if(i>=0){arr[i]=r.data;ps[i]=r.pos;}else if(arr.length<30){let j=0;while(j<ps.length&&ps[j]<=r.pos)j++;arr.splice(j,0,r.data);ps.splice(j,0,r.pos);}
      if(r.duration){c.FMT=c.FMT||{};c.FMT[r.id]=r.duration;}});}catch(e){}
})(c);
wr('app.html',page(JSON.stringify(c),{serviceWorker:false}));
/* 2) déployable */
wr('app/index.html',page(null,{lite:true,dataUrl:'data/'}));
fs.mkdirSync(path.join(root,'app/fonts'),{recursive:true});fs.readdirSync(path.join(root,'src/fonts')).forEach(f=>fs.copyFileSync(path.join(root,'src/fonts',f),path.join(root,'app/fonts',f)));
wr('app/data/content.json',content);
wr('app/data/covers.json',covers);
OVL.forEach((n,i)=>{if(ovl[i])wr('app/data/'+n,JSON.stringify(ovl[i]));});
/* mise à jour des textes dans l'app native : pack.json + version.json (t ne change que si le contenu change) */
(function(){
  const p=JSON.parse(packData);delete p.COVERS;
  try{const x=JSON.parse(rd('data/pack_txt.json'));p.TXT=x.TXT;p.SYN=x.SYN;if(x.src!==crypto.createHash('sha1').update(rd('src/shell.html')).digest('hex'))console.warn('ATTENTION : src/shell.html a changé, lancer « npm run pack » avant de publier (sinon les apps gardent les anciens textes).');}catch(e){}
  const h=x=>crypto.createHash('sha1').update(x).digest('hex').slice(0,12);
  const v=h(JSON.stringify(p)+covers),cv=h(covers);
  let n=0;Object.keys(p.D).forEach(k=>{n+=(p.D[k]||[]).filter(s=>s&&s.id&&Array.isArray(s.body)&&s.body.length).length;});n+=(p.BOOK.portraits||[]).length;
  let old={};try{old=JSON.parse(rd('data/version.json'));}catch(e){}
  const m={schema:1,t:old.v===v?old.t:Math.max(Date.now(),(old.t||0)+1),v,covers:cv,n};p.v=v;
  wr('data/version.json',JSON.stringify(m));wr('app/data/version.json',JSON.stringify(m));wr('app/data/pack.json',JSON.stringify(p));
})();
/* mise à jour du design dans l'app native : shell.txt (la page) + shell.json (t ne change que si la page change).
   api = version des fonctions natives nécessaires (native.config.json : shellApi) : une app plus ancienne ignore une page qui en demande davantage. */
(function(){
  const html=rd('app/index.html'),v=crypto.createHash('sha1').update(html).digest('hex').slice(0,12);
  let a=0xdeadbeef,b=0x41c6ce57;for(let i=0;i<html.length;i++){const c=html.charCodeAt(i);a=Math.imul(a^c,2654435761);b=Math.imul(b^c,1597334677);}
  let old={},api=1;try{old=JSON.parse(rd('data/shell.json'));}catch(e){}try{api=JSON.parse(rd('native/native.config.json')).shellApi||1;}catch(e){}
  const m=JSON.stringify({schema:1,api,t:old.v===v?old.t:Math.max(Date.now(),(old.t||0)+1),v,len:html.length,h:(a>>>0).toString(16)+'-'+(b>>>0).toString(16)});
  wr('data/shell.json',m);wr('app/data/shell.json',m);wr('app/data/shell.txt',html);
})();
let feed='{"rows":[]}';try{feed=rd('data/feed.json');JSON.parse(feed);}catch(e){feed='{"rows":[]}';}
wr('app/data/feed.json',feed);   /* histoires publiées après l'instantané : voir tools/publish.js */
wr('app/manifest.webmanifest',JSON.stringify({name:'OPSIS',short_name:'OPSIS',description:'The world is made of stories.',start_url:'./',scope:'./',display:'standalone',orientation:'portrait',background_color:'#09090A',theme_color:'#09090A',lang:'fr',shortcuts:[{name:"L'histoire du jour",short_name:'Du jour',url:'./?go=jour'},{name:'Une histoire au hasard',short_name:'Au hasard',url:'./?go=hasard'}],icons:[{src:'icons/icon-192.png',sizes:'192x192',type:'image/png',purpose:'any maskable'},{src:'icons/icon-512.png',sizes:'512x512',type:'image/png',purpose:'any maskable'}]},null,2));
['favicon-192.png:icons/icon-192.png','favicon-512.png:icons/icon-512.png','apple-touch-icon.png:apple-touch-icon.png','favicon.svg:favicon.svg'].forEach(p=>{const [a,b]=p.split(':');fs.mkdirSync(path.dirname(path.join(root,'app',b)),{recursive:true});fs.copyFileSync(path.join(root,a),path.join(root,'app',b));});
wr('app/sw.js',`/* OPSIS service worker — généré, version ${ver} */
const V='opsis-${ver}',SHELL=['./','index.html','manifest.webmanifest','icons/icon-192.png'],OFFLINE=${JSON.stringify(['data/content.json','data/covers.json'].concat(OVL.map(n=>'data/'+n)).concat(fs.readdirSync(path.join(root,'src/fonts')).filter(f=>/latin-(300|400|500|600|700|800|900)-(normal|italic)\.woff2$/.test(f)).map(f=>'fonts/'+f)))};
/* installation : la coque, puis toutes les histoires et les polices, pour lire sans réseau */
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL).then(()=>c.addAll(OFFLINE).catch(()=>{}))).then(()=>self.skipWaiting()));});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('opsis-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);
  if(r.method!=='GET')return;
  /* l'API et l'authentification ne sont jamais mises en cache */
  if(u.pathname.indexOf('/rest/v1/')>=0||u.pathname.indexOf('/auth/v1/')>=0)return;
  /* demande explicite de mise à jour : on va chercher la dernière version sur le réseau et on la range */
  if(r.cache==='reload'&&u.origin===location.origin){e.respondWith(fetch(r).then(x=>{if(x.ok){const y=x.clone();caches.open(V).then(c=>c.put(r,y));}return x;}));return;}
  if(u.origin===location.origin&&u.pathname.slice(-14)==='/data/feed.json'){e.respondWith(fetch(r).catch(()=>caches.match(r)));return;}   /* le flux de publication se lit toujours en direct */
  if(u.origin===location.origin&&u.pathname.indexOf('/data/')>=0){
    /* données : on répond tout de suite avec la copie locale, et on la rafraîchit en arrière-plan */
    e.respondWith(caches.open(V).then(c=>c.match(r).then(m=>{const n=fetch(r).then(x=>{if(x.ok)c.put(r,x.clone());return x;}).catch(()=>m);return m||n;})));return;
  }
  if(u.origin===location.origin||u.hostname.indexOf('fonts.g')===0){
    e.respondWith(caches.open(V).then(c=>c.match(r).then(m=>m||fetch(r).then(x=>{if(x.ok)c.put(r,x.clone());return x;}).catch(()=>m))));
  }
});
`);
console.log('build',ver,'app.html',(fs.statSync(path.join(root,'app.html')).size/1e6).toFixed(2)+' Mo','| app/index.html',(fs.statSync(path.join(root,'app/index.html')).size/1e3).toFixed(0)+' Ko');

/* 4) pages légales publiques (URL exigées par l'App Store et Google Play) : /confidentialite /conditions /mentions */
(function(){
  const m=shell.match(/var LEGAL=(\{[\s\S]*?\});\s*\nvar LEGAL_DATE='([^']*)'/);if(!m){console.warn('LEGAL introuvable : pages légales non générées');return;}
  const L=JSON.parse(m[1]),date=m[2];
  const css='body{margin:0;background:#09090A;color:#EDE6DA;font:17px/1.65 Georgia,serif}main{max-width:720px;margin:0 auto;padding:56px 22px 90px}h1{font:800 40px/1.05 Impact,"Arial Narrow",sans-serif;text-transform:uppercase;margin:0 0 8px}h2{font:700 20px/1.3 system-ui,sans-serif;margin:34px 0 8px}p{margin:0 0 12px;color:#d8d2c6}a{color:#E2474C}.d{color:#8d887f;font:14px system-ui,sans-serif;margin-bottom:28px}nav{margin-top:48px;font:15px system-ui,sans-serif}nav a{margin-right:18px}.brand{font:700 13px system-ui,sans-serif;letter-spacing:.3em;color:#E2474C;margin-bottom:26px;display:block;text-decoration:none}';
  for(const k of Object.keys(L)){
    const d=L[k],body=d[1].map(a=>'<section><h2>'+a[0]+'</h2>'+a[1]+'</section>').join('');
    const nav=Object.keys(L).filter(x=>x!==k).map(x=>'<a href="/'+x+'">'+L[x][0]+'</a>').join('');
    const html='<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+d[0]+' · OPSIS</title><meta name="robots" content="index,follow"><style>'+css+'</style></head><body><main><a class="brand" href="/">OPSIS</a><h1>'+d[0]+'</h1><p class="d">Dernière mise à jour : '+date+'</p>'+body+'<nav>'+nav+'</nav></main></body></html>';
    wr('app/'+k+'.html',html);
  }
  console.log('pages légales :',Object.keys(L).join(', '));
})();
