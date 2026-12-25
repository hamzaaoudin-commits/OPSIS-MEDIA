const {chromium}=require('playwright'),fs=require('fs');const c=JSON.parse(fs.readFileSync(process.argv[2])),ks=process.argv[3].split(',');
(async()=>{const b=await chromium.launch(),p=await b.newPage();
for(const k of ks){await p.setContent('<div style="width:200px;height:300px;position:absolute;left:0;top:0">'+c[k]+'</div>');
const r=await p.evaluate(()=>{const s=document.querySelector('svg');return [...s.children].map((e,i)=>{let g={x:0,y:0,width:0,height:0};try{const q=e.getBoundingClientRect();g=q}catch(e){}return i+e.tagName[0]+(['defs','linearGradient','radialGradient','clipPath'].includes(e.tagName)?'':`[${[g.x,g.y,g.width,g.height].map(v=>Math.round(v)).join(' ')}]${(e.getAttribute('fill')||'').replace('#','')}`)}).join(' ')});console.log(k,r)}await b.close()})()
