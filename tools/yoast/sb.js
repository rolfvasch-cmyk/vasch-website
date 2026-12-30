const y=require('yoastseo');const getR=require('yoastseo/researcher');const fs=require('fs');const strip=require('./strip.js');
const f='/home/claude/vasch-website/vasch-site/content/'+(process.argv[2]||'index')+'.html';
let h=strip(fs.readFileSync(f,'utf8')).replace(/\{\{[A-Z_]+\}\}/g,'');
const p=new y.Paper(h,{locale:'nl_NL'});const r=new (getR('nl'))(p);const a=new y.assessors.ContentAssessor(r);a.assess(p);
for(const x of r.getResearch('getSentenceBeginnings').filter(x=>x.count>=3))console.log(x.word,x.count,'|',x.sentences.map(s=>(s.text||s).toString().slice(0,70)).join(' || '));
