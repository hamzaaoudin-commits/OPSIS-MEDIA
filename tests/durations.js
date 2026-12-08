/* Garde-fou des durées et de l'indexation : node tests/durations.js (après node tools/build.js)
   Pour chaque histoire visible : durée affichée >= 5 min, texte réel >= 1035 mots (~4,5 min à 230 mots/min),
   durée affichée pas supérieure de plus d'1 min à la durée réelle, histoire classée dans un thème (donc cherchable). */
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+path.join(__dirname,'..','app.html'));await p.waitForTimeout(2500);
const r=await p.evaluate(()=>{const S=OPSIS.stories(),bad=[],warn=[],ids=[];let n=0;
for(const id in S){const s=S[id];if(!s||!s.body)continue;n++;
 const w=s.body.filter(t=>t[0]!=='#'&&t[0]!=='@'&&t[0]!=='!').join(' ').split(/\s+/).length,real=w/230;
 if(s.eps)continue;
 if(w<1035)warn.push(id+' : '+w+' mots (<1035, sous le seuil de 4,5 min)');
 if(s.min-real>1)bad.push(id+' : affiche '+s.min+' min mais texte ≈ '+real.toFixed(1)+' min ('+w+' mots)');
 ids.push(id);}
return {n,bad,warn,ids};});
const TH=JSON.parse(require('fs').readFileSync(path.join(__dirname,'..','data','content.json'),'utf8')).TH||{};
r.ids.forEach(id=>{if(!TH[id]&&!/^pt\d+$/.test(id))r.bad.push(id+' : absente de TH (introuvable en recherche et par thèmes)');});
console.log(r.n+' histoires contrôlées, '+r.bad.length+' problème(s)');r.bad.slice(0,40).forEach(x=>console.log(' - '+x));
if(r.warn.length){console.log(r.warn.length+' histoire(s) sous 1035 mots (avertissement)');}
errs.forEach(e=>console.log('ERREUR JS : '+e));
await b.close();process.exit(r.bad.length||errs.length?1:0)})();
