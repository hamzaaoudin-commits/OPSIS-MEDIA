/* Données du widget d'écran d'accueil : app/widget/widget.json (histoire de chaque jour, titres, durées) + une image par couverture.
   Lancé par `npm run pack`. Le widget lit ces fichiers sur le site : rien à mettre à jour dans les stores.
   Format : {v:1, from:"AAAA-MM-JJ", days:[id, id…], s:{id:[titre, minutes, empreinte de l'image, empreinte des deux faces, synopsis, [couleur haut, couleur bas, 0 : texte clair (1 = texte foncé, prévu par les apps)]]}} */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=path.join(__dirname,'..'),out=path.join(root,'app/widget'),NB=1100;
/* fond du widget large : même couleur que la couverture, assombrie si besoin pour que le texte clair reste lisible (contraste ≥ 4,5) */
function fond(h){var v=[1,3,5].map(function(i){return parseInt(h.substr(i,2),16);}),x=function(i){return ('0'+Math.round(i).toString(16)).slice(-2);},l=function(a){a=a.map(function(c){c/=255;return c<=.03928?c/12.92:Math.pow((c+.055)/1.055,2.4);});return .2126*a[0]+.7152*a[1]+.0722*a[2];};if(l(v)<=.13)return h;while(l(v)>.13)v=v.map(function(c){return c*.97;});return '#'+v.map(x).join('');}
(async()=>{
  fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch(),p=await b.newPage({viewport:{width:400,height:600}});
  await p.goto('file://'+path.join(root,'app.html'));await p.waitForTimeout(3000);
  const d=await p.evaluate(NB=>{
    const S=OPSIS.stories(),from=OPSIS.dayAdd(OPSIS.day(),-2),days=[],s={},svg={};
    /* une histoire publiée pour une date précise passe devant le calendrier, comme sur l'accueil */
    const dj=Object.keys(S).filter(k=>S[k].daily&&S[k].at).sort((a,b)=>String(S[a].at)<String(S[b].at)?-1:1);
    for(let i=0;i<NB;i++){const day=OPSIS.dayAdd(from,i);let id=null;dj.forEach(k=>{if(OPSIS.day(Date.parse(S[k].at))<=day)id=k;});days.push(id||OPSIS.ui.daily(day));}
    days.forEach(id=>{if(!s[id]){s[id]=[S[id].title,S[id].min];svg[id]=OPSIS.data.COVERS[S[id].p]||OPSIS.art(S[id].p);
      /* « Vos histoires » : l'illustration seule, sans le bandeau rouge */
      if(/^vh\d/.test(id))svg[id]=svg[id].replace(/<(?:rect x="0" y="0" width="28" height="300"|path d="M0 0h28v300H0Z")[^>]*\/>|<rect x="28" y="0" width="1\.5"[^>]*\/>|<text transform="translate\(18 150\)[^>]*>[^<]*<\/text>/g,'').replace('<g transform="translate(14 8)">','<g>');if(/^vh2\d/.test(id))svg[id]=svg[id].replace('viewBox="0 0 200 300"','viewBox="30 0 170 300"');}});
    return {from,days,s,svg};},NB);
  let made=0;const keep={'widget.json':1};
  for(const id of Object.keys(d.svg)){
    const h=crypto.createHash('sha1').update('3'+d.svg[id]).digest('hex').slice(0,8),f=id+'-'+h+'.jpg';d.s[id].push(h);keep[f]=1;
    if(fs.existsSync(path.join(out,f)))continue;
    /* dessinée dans la page de l'app : mêmes polices et mêmes styles que dans l'app */
    await p.evaluate(h=>{let o=document.getElementById('wgo');if(!o){o=document.createElement('div');o.id='wgo';o.className='poster';document.body.appendChild(o);const st=document.createElement('style');st.textContent='#wgo{position:fixed!important;inset:0!important;width:400px!important;height:600px!important;max-width:none!important;border-radius:0!important;border:0!important;box-shadow:none!important;margin:0!important;z-index:2147483647!important;background:#09090A}#wgo>svg{position:absolute!important;inset:0!important;display:block;width:400px!important;height:600px!important}#wgo:before,#wgo:after{display:none!important}*{animation:none!important;transition:none!important}';document.head.appendChild(st);}o.innerHTML=h;return document.fonts.ready.then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));},d.svg[id]);
    await p.screenshot({path:path.join(out,f),type:'jpeg',quality:82});made++;
  }
  /* mini-cover : les deux faces de la couverture, prises dans l'app (même dessin que la fiche qui se retourne) */
  const VC='5',W=268,H=402,c2=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2.5}),q=await c2.newPage();
  await q.goto('file://'+path.join(root,'app.html'));await q.waitForTimeout(8000);
  await q.evaluate(()=>{const o=document.querySelector('.onb');if(o)o.remove();
    const st=document.createElement('style');st.textContent='*{animation:none!important;transition:none!important}.fxs-front:after{display:none!important}#wgface{position:fixed!important;left:0!important;top:0!important;width:268px!important;height:402px!important;z-index:2147483647!important;transform:none!important;visibility:visible!important;border-radius:0!important;box-shadow:none!important}'+
      '#wgface.fxs-back{padding:16px 17px 15px!important}#wgface .fxs-meta,#wgface .fxs-bk-bot,#wgface .fxs-bk-top b{display:none!important}#wgface h3{font-size:25px!important;margin:10px 0 8px!important}#wgface .wgmin{font-weight:700;color:var(--fb);font-size:12px}'+
      '#wgface .wgb{display:flex;justify-content:space-between;align-items:center;margin-top:9px;flex:none}#wgface .wgl{background:#D2232C;color:#EDE6DA;font:700 15px var(--ui);padding:9px 22px;border-radius:9px;display:flex;gap:8px;align-items:center}#wgface .wgr{width:36px;height:36px;border-radius:50%;background:rgba(9,9,10,.42);color:#EDE6DA;display:grid;place-items:center}';document.head.appendChild(st);});
  let made2=0;
  for(const id of Object.keys(d.s)){
    const txt=await q.evaluate(id=>{const old=document.getElementById('wgface');if(old)old.remove();
      const x=document.createElement('button');x.setAttribute('data-pick',id);document.getElementById('phone').appendChild(x);x.click();x.remove();
      const f=document.querySelector('.fxs .fxs-front'),k=document.querySelector('.fxs .fxs-back');return {h:f.outerHTML.replace(/_\d+/g,'')+k.outerHTML.replace(/_\d+/g,'')+getComputedStyle(k.closest('.fxs')).getPropertyValue('--g0'),syn:k.querySelector('.fxs-syn').textContent.replace(/ ([:;!?»])/g,'\u00a0$1').replace(/« /g,'«\u00a0'),
        col:[...['--g0','--g1'].map(v=>getComputedStyle(k.closest('.fxs')).getPropertyValue(v).trim()||(v==='--g0'?'#17151b':'#0e0d11')),k.classList.contains('lt')?1:0]};},id);
    const hc=crypto.createHash('sha1').update(VC+(/^vh\d/.test(id)?'nb4':'')+txt.h).digest('hex').slice(0,8),fa='c-'+id+'-'+hc+'-a.webp',fb='c-'+id+'-'+hc+'-b.webp';
    if(!/^#[0-9a-f]{6}$/i.test(txt.col[0])||!/^#[0-9a-f]{6}$/i.test(txt.col[1]))throw new Error('couleur '+id+' '+txt.col);
    d.s[id].push(hc,txt.syn,[fond(txt.col[0]),fond(txt.col[1]),0]);keep[fa]=keep[fb]=1;
    if(fs.existsSync(path.join(out,fa))&&fs.existsSync(path.join(out,fb)))continue;
    for(const [face,f] of [['front',fa],['back',fb]]){
      await q.evaluate(([face,min,id])=>{const old=document.getElementById('wgface');if(old)old.remove();
        const host=document.querySelector('.fxs'),n=host.querySelector('.fxs-'+face).cloneNode(true);n.id='wgface';host.appendChild(n);
        const vh=face==='front'&&n.querySelector('.vhp2');
        if(vh){vh.classList.remove('vhp2');vh.querySelectorAll('rect[width="28"][height="300"],path[d="M0 0h28v300H0Z"],rect[x="28"][width="1.5"],text[transform^="translate(18 150)"]').forEach(e=>e.remove());const g=vh.querySelector('g[transform="translate(14 8)"]');if(g)g.removeAttribute('transform');if(/^vh2\d/.test(id))vh.querySelector('svg').setAttribute('viewBox','30 0 170 300');}
        const cs=getComputedStyle(host);['--c','--g0','--g1','--hl'].forEach(v=>{if(cs.getPropertyValue(v))n.style.setProperty(v,cs.getPropertyValue(v));});
        if(face==='back'){
          n.querySelector('.fxs-bk-top').insertAdjacentHTML('beforeend','<i class="wgmin" style="font-style:normal">'+min+' min</i>');
          n.insertAdjacentHTML('beforeend','<div class="wgb"><span class="wgl"><svg width="12" height="13" viewBox="0 0 12 13"><path d="M1 1l10 5.5L1 12z" fill="currentColor"/></svg>Lire</span><span class="wgr"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9a8.5 8.5 0 1 1-.6 5"/><path d="M4 4v5h5"/></svg></span></div>');
          const sy=n.querySelector('.fxs-syn');sy.textContent=sy.textContent.replace(/ ([:;!?»])/g,'\u00a0$1').replace(/« /g,'«\u00a0');sy.style.maxHeight='none';let z=18;sy.style.setProperty('line-height','1.34','important');
          for(;z>10;z-=.25){sy.style.setProperty('font-size',z+'px','important');if(sy.scrollHeight<=sy.clientHeight+1)break;}
        }
        return document.fonts.ready.then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));},[face,d.s[id][1],id]);
      const png=await q.screenshot({clip:{x:0,y:0,width:W,height:H},type:'png'});
      const web=await q.evaluate(b=>new Promise(r=>{const i=new Image();i.onload=()=>{const c=document.createElement('canvas');c.width=i.width;c.height=i.height;c.getContext('2d').drawImage(i,0,0);r(c.toDataURL('image/webp',.88).split(',')[1]);};i.src='data:image/png;base64,'+b;}),png.toString('base64'));
      fs.writeFileSync(path.join(out,f),Buffer.from(web,'base64'));
    }
    made2++;
  }
  console.log('mini-covers refaites :',made2);
  await b.close();
  for(const f of fs.readdirSync(out))if(!keep[f])fs.unlinkSync(path.join(out,f));   /* images d'histoires supprimées ou redessinées */
  fs.writeFileSync(path.join(out,'widget.json'),JSON.stringify({v:1,from:d.from,days:d.days,s:d.s}));
  console.log('widget :',Object.keys(d.s).length,'histoires,',made,'images refaites, jusqu\'au jour',NB,'après',d.from);
})();
