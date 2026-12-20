// index.html içindeki kayıtlardan veri.json üretir: node tools/gen_veri.js
const fs=require('fs');const P=require('path').join(__dirname,'..')+'/';
const s=fs.readFileSync(P+'index.html','utf8');
const K=eval(s.slice(s.indexOf('const K=[')+8,s.indexOf('const MS')).trim().replace(/;$/,''));
// MESEM kayıtlarını da ekle
const js=s.slice(s.rfind?0:0);
const ms=s.slice(s.indexOf('const MS=['));const MS=eval(ms.slice(9,ms.indexOf('];\n')+1));
for(const m of MS){const x=m[7]||{};K.push({id:m[0],c:'mesem',t:m[1],a:m[2],d:m[3],dt:m[4],y:m[5]||'',o:1,dv:x.dv||'Kamuya açık bir dava sonucu bulunamadı.'})}
const src=s.slice(s.indexOf('const ST=dv=>'));const ST=eval(src.slice(9,src.indexOf('};\n')+1));
const out=K.map(e=>({id:e.id,t:e.t,c:e.c,d:e.d,o:e.o,a:e.a??null,kz:!!e.kz,y:e.y,st:ST(e.dv)[0],ind:e.a!==undefined}));
fs.writeFileSync(P+'veri.json',JSON.stringify(out));
console.log(out.length,'kayıt');
