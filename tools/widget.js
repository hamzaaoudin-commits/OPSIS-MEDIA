/* Données du widget d'écran d'accueil : app/widget/widget.json (histoire de chaque jour, titres, durées) + une image par couverture.
   Lancé par `npm run pack`. Le widget lit ces fichiers sur le site : rien à mettre à jour dans les stores.
   Format : {v:1, from:"AAAA-MM-JJ", days:[id, id…], s:{id:[titre, minutes, empreinte de l'image]}} */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=path.join(__dirname,'..'),out=path.join(root,'app/widget'),NB=1100;
(async()=>{
  fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch(),p=await b.newPage({viewport:{width:400,height:600}});
  await p.goto('file://'+path.join(root,'app.html'));await p.waitForTimeout(3000);
  const d=await p.evaluate(NB=>{
    const S=OPSIS.stories(),from=OPSIS.dayAdd(OPSIS.day(),-2),days=[],s={},svg={};
    /* une histoire publiée pour une date précise passe devant le calendrier, comme sur l'accueil */
    const dj=Object.keys(S).filter(k=>S[k].daily&&S[k].at).sort((a,b)=>String(S[a].at)<String(S[b].at)?-1:1);
    for(let i=0;i<NB;i++){const day=OPSIS.dayAdd(from,i);let id=null;dj.forEach(k=>{if(OPSIS.day(Date.parse(S[k].at))<=day)id=k;});days.push(id||OPSIS.ui.daily(day));}
    days.forEach(id=>{if(!s[id]){s[id]=[S[id].title,S[id].min];svg[id]=OPSIS.data.COVERS[S[id].p]||OPSIS.art(S[id].p);}});
    return {from,days,s,svg};},NB);
  let made=0;const keep={'widget.json':1};
  for(const id of Object.keys(d.svg)){
    const h=crypto.createHash('sha1').update('3'+d.svg[id]).digest('hex').slice(0,8),f=id+'-'+h+'.jpg';d.s[id].push(h);keep[f]=1;
    if(fs.existsSync(path.join(out,f)))continue;
    /* dessinée dans la page de l'app : mêmes polices et mêmes styles que dans l'app */
    await p.evaluate(h=>{let o=document.getElementById('wgo');if(!o){o=document.createElement('div');o.id='wgo';o.className='poster';document.body.appendChild(o);const st=document.createElement('style');st.textContent='#wgo{position:fixed!important;inset:0!important;width:400px!important;height:600px!important;max-width:none!important;border-radius:0!important;border:0!important;box-shadow:none!important;margin:0!important;z-index:2147483647!important;background:#09090A}#wgo>svg{position:absolute!important;inset:0!important;display:block;width:400px!important;height:600px!important}#wgo:before,#wgo:after{display:none!important}*{animation:none!important;transition:none!important}';document.head.appendChild(st);}o.innerHTML=h;return document.fonts.ready.then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));},d.svg[id]);
    await p.screenshot({path:path.join(out,f),type:'jpeg',quality:82});made++;
  }
  await b.close();
  for(const f of fs.readdirSync(out))if(!keep[f])fs.unlinkSync(path.join(out,f));   /* images d'histoires supprimées ou redessinées */
  fs.writeFileSync(path.join(out,'widget.json'),JSON.stringify({v:1,from:d.from,days:d.days,s:d.s}));
  console.log('widget :',Object.keys(d.s).length,'histoires,',made,'images refaites, jusqu\'au jour',NB,'après',d.from);
})();
