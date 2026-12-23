// builds globe data: dotted land + outlines of the 8 markets
const t=require('topojson-client'),g=require('d3-geo');
const land=t.feature(require('world-atlas/land-110m.json'),'land');const w=require('world-atlas/countries-110m.json');
const want={FR:'France',US:'United States of America',BR:'Brazil',CN:'China',KR:'South Korea',ID:'Indonesia',IN:'India',TH:'Thailand'};
const fs=t.feature(w,w.objects.countries).features,C={};
for(const k in want){const f=fs.find(f=>f.properties.name===want[k]);if(!f){console.log('missing',k);continue}
 let ps=f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates;
 if(k==='FR')ps=ps.filter(p=>p[0].some(c=>c[0]>-6&&c[0]<10&&c[1]>41));
 C[k]=ps.map(p=>p[0].map(c=>[+c[0].toFixed(1),+c[1].toFixed(1)]).flat())}
const N=11000,ga=Math.PI*(3-Math.sqrt(5)),d=[];for(let i=0;i<N;i++){const la=Math.asin(1-(i+.5)/N*2)*180/Math.PI,lo=((ga*i*180/Math.PI)%360)-180;if(la<-58)continue;if(g.geoContains(land,[lo,la]))d.push(Math.round(lo*10),Math.round(la*10))}
require('fs').writeFileSync('/home/user/nezar-site/assets/xp/globe.json',JSON.stringify({d,c:C}));console.log(d.length/2,Object.keys(C),require('fs').statSync('/home/user/nezar-site/assets/xp/globe.json').size)
