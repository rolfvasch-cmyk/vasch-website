const y=require('yoastseo');const getR=require('yoastseo/researcher');const fs=require('fs');const strip=require('/home/claude/yoast/strip.js');
const C='/home/claude/vasch-website/vasch-site/content/';const slug=process.argv[2];const m=JSON.parse(fs.readFileSync(C+'manifest.json'));
let h=strip(fs.readFileSync(C+(slug||'index')+'.html','utf8')).replace(/\{\{U\}\}/g,'https://vasch.nl').replace(/\{\{T\}\}/g,'https://vasch.nl/x').replace(/\{\{[A-Z_]+\}\}/g,'');
const p=new y.Paper(h,{keyword:process.argv[3]||m[slug].focus,locale:'nl_NL',slug});const NL=getR('nl');const r=new NL(p);
const a=new y.assessors.SEOAssessor(r);a.assess(p);
const res=r.getResearch('findKeywordInFirstParagraph');console.log(JSON.stringify(res).slice(0,600));
