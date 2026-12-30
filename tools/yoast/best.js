// zoekt per pagina een focus-zoekwoord waarbij zoveel mogelijk Yoast-SEO-punten groen zijn
const y=require('yoastseo');const getR=require('yoastseo/researcher');const fs=require('fs');const strip=require('./strip.js');
const C='/home/claude/vasch-website/vasch-site/content/';const m=JSON.parse(fs.readFileSync(C+'manifest.json','utf8'));
const fw=new Set(require('./node_modules/yoastseo/build/languageProcessing/languages/nl/config/functionWords.js').all);
const NL=getR('nl');const IGN=new Set(['externalLinks','textCompetingLinks','singleH1']);
function ev(slug,p,h,kw){const paper=new y.Paper(h,{keyword:kw,title:p.title||'',titleWidth:(p.title||'').length*8.2,description:p.desc||'',slug,permalink:'https://vasch.nl/'+(slug?slug+'/':''),locale:'nl_NL',isFrontPage:slug===''});
 const r=new NL(paper);const a=new y.assessors.SEOAssessor(r);a.assess(paper);return a.getValidResults().filter(x=>x.getScore()<8&&!IGN.has(x.getIdentifier())).map(x=>x.getIdentifier());}
const out={};
for(const [slug,p] of Object.entries(m)){
 if(process.argv[2]&&slug!==process.argv[2])continue;
 const f=C+(slug||'index')+'.html';if(!fs.existsSync(f))continue;
 const h=strip(fs.readFileSync(f,'utf8')).replace(/\{\{U\}\}/g,'https://vasch.nl').replace(/\{\{T\}\}/g,'https://vasch.nl/x').replace(/\{\{[A-Z_]+\}\}/g,'');
 const fk=(p.focus||'').toLowerCase();const base=ev(slug,p,h,p.focus||'');
 const ws=[...new Set((fk+' '+slug.replace(/-/g,' ')).split(/\s+/).filter(w=>w&&!fw.has(w)&&w.length>2&&w!=='kennisbank'))];
 const cands=new Set();for(const a of ws){cands.add(a);for(const b of ws)if(a!==b)cands.add(a+' '+b);}
 let best={kw:p.focus,fails:base};
 for(const kw of cands){const fl=ev(slug,p,h,kw);if(fl.length<best.fails.length||(fl.length===best.fails.length&&best.kw!==p.focus&&kw.split(' ').length>best.kw.split(' ').length))best={kw,fails:fl};}
 out[slug]={focus:p.focus,base,best};
}
fs.writeFileSync('/tmp/best.json',JSON.stringify(out,null,1));
let z0=0,z1=0;for(const v of Object.values(out)){if(!v.base.length)z0++;if(!v.best.fails.length)z1++;}
console.log('alle groen (excl. externe link) nu',z0,'met beste focus',z1,'van',Object.keys(out).length);
