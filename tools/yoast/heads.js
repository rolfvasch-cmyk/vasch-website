// node heads.js slug [focus] : koppen met/zonder zoekwoord, eerste alinea, dichtheid, uitgaande links
const fs=require('fs');const strip=require('./strip.js');
const C='/home/claude/vasch-website/vasch-site/content/';const m=JSON.parse(fs.readFileSync(C+'manifest.json','utf8'));
const fw=new Set(require('./node_modules/yoastseo/build/languageProcessing/languages/nl/config/functionWords.js').all);
const slug=process.argv[2];const kw=(process.argv[3]||m[slug].focus||'').toLowerCase();
let h=strip(fs.readFileSync(C+(slug||'index')+'.html','utf8')).replace(/\{\{[A-Z_]+\}\}/g,'');
const words=kw.split(/\s+/).filter(w=>!fw.has(w));
const txt=s=>s.replace(/<[^>]+>/g,' ').replace(/&#x27;/g,"'").replace(/&amp;/g,'&').replace(/\s+/g,' ').trim();
const tok=s=>new Set(txt(s).toLowerCase().match(/[a-z0-9à-ÿ'-]+/g)||[]);
const need=words.length===1?1:Math.floor(words.length/2)+1;
const hs=[...h.matchAll(/<(h[23])\b[^>]*>([\s\S]*?)<\/\1>/g)].map(x=>({t:txt(x[2]),ok:words.filter(w=>tok(x[2]).has(w)).length>=need}));
const n=hs.filter(x=>x.ok).length;
console.log('focus:',kw,'| woorden',words.join('+'),'| koppen',hs.length,'met kw',n,'nodig',Math.ceil(hs.length*.3),'-',Math.floor(hs.length*.75));
if(!process.argv.includes('--q'))hs.forEach((x,i)=>console.log((x.ok?' + ':' - ')+i+' '+x.t));
const p1=(h.match(/<p\b[^>]*>([\s\S]*?)<\/p>/)||[])[1]||'';console.log('eerste alinea:',txt(p1).slice(0,220));
const ext=[...h.matchAll(/href="(https?:\/\/[^"]+)"/g)].map(x=>x[1]).filter(u=>!u.includes('vasch.nl'));console.log('externe links:',ext.length,ext.slice(0,4).join(' '));
