/* Textes écrits dans le code (src/shell.html) -> data/pack_txt.json, pour que le paquet de l'app native les contienne aussi.
   Usage : npm run pack (fabrique, extrait, refabrique). À lancer après toute modification d'histoire. */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),cp=require('child_process');
const root=path.join(__dirname,'..'),build=()=>cp.execSync('node tools/build.js',{cwd:root,stdio:'ignore'});
(async()=>{build();
  const c=JSON.parse(fs.readFileSync(path.join(root,'app.html'),'utf8').match(/<script type="application\/json" id="opsis-data">([\s\S]*?)<\/script>/)[1]);
  const src={};Object.keys(c.D).forEach(k=>(c.D[k]||[]).forEach(s=>s&&(src[s.id]={b:s.body,t:s.name,y:s.sub})));
  const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+path.join(root,'app.html'));await p.waitForTimeout(3000);
  const f=await p.evaluate(()=>{const S=OPSIS.stories(),o={},y={};for(const i in S)if(S[i]&&S[i].body&&!S[i].eps)o[i]={b:S[i].body,t:S[i].title};Object.keys(OPSIS.data.D).forEach(k=>(OPSIS.data.D[k]||[]).forEach(s=>{if(s)y[s.id]=s.sub;}));return {o,y};});
  await b.close();
  const TXT={},SYN={};
  Object.keys(f.o).forEach(i=>{const s=src[i];if(!s)return;const x={};if(JSON.stringify(s.b)!==JSON.stringify(f.o[i].b))x.b=f.o[i].b;if(s.t!==f.o[i].t)x.t=f.o[i].t;if(x.b||x.t)TXT[i]=x;});
  Object.keys(f.y).forEach(i=>{if(src[i]&&f.y[i]&&f.y[i]!==src[i].y)SYN[i]=f.y[i];});
  fs.writeFileSync(path.join(root,'data/pack_txt.json'),JSON.stringify({TXT,SYN,src:require('crypto').createHash('sha1').update(fs.readFileSync(path.join(root,'src/shell.html'))).digest('hex')}));build();
  console.log('paquet prêt :',Object.keys(TXT).length,'textes et',Object.keys(SYN).length,'résumés repris du code ;',fs.readFileSync(path.join(root,'data/version.json'),'utf8'));
})();
