import {feature,merge} from 'topojson-client';import {geoPath,geoAzimuthalEqualArea} from 'd3-geo';import fs from 'fs';
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-110m.json'));const G=w.objects.countries.geometries;
const SA=['Argentina','Bolivia','Brazil','Chile','Colombia','Ecuador','Guyana','Paraguay','Peru','Suriname','Uruguay','Venezuela'];
const AF=['Algeria','Angola','Benin','Botswana','Burkina Faso','Burundi','Cameroon','Central African Rep.','Chad','Congo','Dem. Rep. Congo','Djibouti','Egypt','Eq. Guinea','Eritrea','eSwatini','Ethiopia','Gabon','Gambia','Ghana','Guinea','Guinea-Bissau',"Côte d'Ivoire",'Kenya','Lesotho','Liberia','Libya','Malawi','Mali','Mauritania','Morocco','Mozambique','Namibia','Niger','Nigeria','Rwanda','Senegal','Sierra Leone','Somalia','Somaliland','South Africa','S. Sudan','Sudan','Tanzania','Togo','Tunisia','Uganda','W. Sahara','Zambia','Zimbabwe'];
const m=l=>{const g=G.filter(x=>l.includes(x.properties.name));console.error(l.length,g.length);return {type:'Feature',geometry:merge(w,g)}};
const big=f=>{const p=f.geometry.coordinates.sort((a,b)=>b[0].length-a[0].length)[0];return [p[0]]};
const D=Math.PI/180;function rot(P,la,lo,an){const k=[Math.cos(la*D)*Math.cos(lo*D),Math.cos(la*D)*Math.sin(lo*D),Math.sin(la*D)],a=an*D;return P.map(r=>r.map(([x,y])=>{const v=[Math.cos(y*D)*Math.cos(x*D),Math.cos(y*D)*Math.sin(x*D),Math.sin(y*D)],c=Math.cos(a),s=Math.sin(a),d=k[0]*v[0]+k[1]*v[1]+k[2]*v[2],X=[k[1]*v[2]-k[2]*v[1],k[2]*v[0]-k[0]*v[2],k[0]*v[1]-k[1]*v[0]];const u=v.map((q,i)=>q*c+X[i]*s+k[i]*d*(1-c));return [Math.atan2(u[1],u[0])/D,Math.asin(u[2])/D]}))}
const af=big(m(AF)),sa=big(m(SA));const T=+process.argv[2]||46;
const S=rot(sa,44,-30.6,T);
const pr=geoAzimuthalEqualArea().rotate([5,3]).scale(+process.argv[3]||118).translate([+process.argv[4]||98,+process.argv[5]||112]);const p=geoPath(pr).digits(1);
fs.writeFileSync('geo.json',JSON.stringify({af:p({type:'Polygon',coordinates:af}),sa:p({type:'Polygon',coordinates:S}),b:[p.bounds({type:'Polygon',coordinates:af}),p.bounds({type:'Polygon',coordinates:S})]}));console.log(JSON.parse(fs.readFileSync('geo.json')).b);
