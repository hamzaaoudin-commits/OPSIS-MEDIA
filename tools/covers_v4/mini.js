const {optimize}=require('svgo'),fs=require('fs');const j=JSON.parse(fs.readFileSync(process.argv[2]));let a=0,b=0;
for(const k in j){const r=optimize(j[k],{floatPrecision:1,plugins:[{name:'convertPathData',params:{floatPrecision:1,noSpaceAfterFlags:false,makeArcs:false,straightCurves:false}}]}).data;
 a+=j[k].length;b+=r.length;j[k]=r}
fs.writeFileSync(process.argv[3],JSON.stringify(j));console.log(a,b)
