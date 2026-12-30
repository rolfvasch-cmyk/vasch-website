const y=require('yoastseo');const getR=require('yoastseo/researcher');const fs=require('fs');
const C='/home/claude/vasch-website/vasch-site/content/';
const m=JSON.parse(fs.readFileSync(C+'manifest.json','utf8'));
const NL=getR('nl');
const only=process.argv[2];
const out=[];
for(const [slug,p] of Object.entries(m)){
  if(only&&slug!==only)continue;
  const f=C+(slug===''?'index':slug)+'.html'; if(!fs.existsSync(f))continue;
  let h=fs.readFileSync(f,'utf8').replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi,'').replace(/<nav\b[^>]*>[\s\S]*?<\/nav>/gi,'').replace(/\{\{U\}\}/g,'https://vasch.nl').replace(/\{\{T\}\}/g,'https://vasch.nl/wp-content/plugins/vasch-site/assets').replace(/\{\{[A-Z_]+\}\}/g,'');
  const kw=p.focus||'';
  const paper=new y.Paper(h,{keyword:kw,title:p.title||'',titleWidth:(p.title||'').length*8.2,description:p.desc||'',slug:slug,permalink:'https://vasch.nl/'+(slug?slug+'/':''),locale:'nl_NL'});
  const r=new NL(paper);
  const seo=new y.assessors.SEOAssessor(r);seo.assess(paper);
  const ct=new y.assessors.ContentAssessor(r);ct.assess(paper);
  const bad=a=>a.getValidResults().filter(x=>x.getScore()<9&&x.getScore()>=0).map(x=>({id:x.getIdentifier(),s:x.getScore(),t:x.getText().replace(/<[^>]+>/g,'')}));
  out.push({slug,kw,seo:Math.round(seo.calculateOverallScore()),read:Math.round(ct.calculateOverallScore()),seoBad:bad(seo),readBad:bad(ct)});
}
fs.writeFileSync('/tmp/yoast.json',JSON.stringify(out,null,1));
const col=s=>s>70?'groen':s>40?'oranje':'rood';
const n=k=>out.filter(o=>col(o[k])==='groen').length;
console.log('pagina\'s',out.length,'SEO groen',n('seo'),'leesbaarheid groen',n('read'));
const sc={};for(const o of out){sc[o.slug]={seo:o.seo,read:o.read};}
fs.writeFileSync(C+'yoast-scores.json',JSON.stringify(sc));
