const {chromium}=require('playwright'),fs=require('fs');const c=JSON.parse(fs.readFileSync(process.argv[2])),live=Object.keys(JSON.parse(fs.readFileSync('/tmp/p3/new.json'))).sort();
(async()=>{const b=await chromium.launch();const p=await b.newPage();const o={};for(const k of live){await p.setContent('<body style="margin:0"><div style="width:200px;height:300px">'+c[k].replace('<svg ','<svg width="200" height="300" ')+'</div>');
o[k]=await p.evaluate(()=>{const s=document.querySelector('svg');return [...s.children].map((e,i)=>{let b={x:0,y:0,width:0,height:0};try{b=e.getBBox()}catch(x){};let f=e.getAttribute('fill')||'';if(f.startsWith('url')){const g=document.querySelector(f.slice(4,-1));f=g?[...g.children].map(x=>x.getAttribute('stop-color')+(x.getAttribute('stop-opacity')||'')).join('>'):f}
return [i,e.tagName,Math.round(b.x),Math.round(b.y),Math.round(b.x+b.width),Math.round(b.y+b.height),f]})})}
fs.writeFileSync('/tmp/fz/floors.json',JSON.stringify(o));await b.close()})()
