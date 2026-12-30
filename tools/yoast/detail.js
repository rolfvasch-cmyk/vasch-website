// gebruik: node detail.js slug [focus-override]
const y=require('yoastseo');const getR=require('yoastseo/researcher');const fs=require('fs');
const C='/home/claude/vasch-website/vasch-site/content/';
const m=JSON.parse(fs.readFileSync(C+'manifest.json','utf8'));
const NL=getR('nl');
const tw=require('./node_modules/yoastseo/build/languageProcessing/languages/nl/config/transitionWords.js');
const T=new Set(tw.singleWords);const TM=tw.multipleWords||[];
const slug=process.argv[2]; const p=m[slug];
const f=C+(slug===''?'index':slug)+'.html';
let h=require('./strip.js')(fs.readFileSync(f,'utf8')).replace(/\{\{U\}\}/g,'https://vasch.nl').replace(/\{\{T\}\}/g,'https://vasch.nl/wp-content/plugins/vasch-site/assets').replace(/\{\{[A-Z_]+\}\}/g,'');
const kw=process.argv[3]||p.focus||'';
const paper=new y.Paper(h,{keyword:kw,title:p.title||'',titleWidth:(p.title||'').length*8.2,description:p.desc||'',slug:slug,permalink:'https://vasch.nl/'+(slug?slug+'/':''),locale:'nl_NL',isFrontPage:slug===''});
const r=new NL(paper);
const seo=new y.assessors.SEOAssessor(r);seo.assess(paper);const ct=new y.assessors.ContentAssessor(r);ct.assess(paper);
console.log('kw:',kw,'seo',Math.round(seo.calculateOverallScore()),'read',Math.round(ct.calculateOverallScore()));
for(const x of seo.getValidResults().concat(ct.getValidResults())) if(x.getScore()<8) console.log(' ',x.getScore(),x.getIdentifier(),'|',x.getText().replace(/<[^>]+>/g,'').slice(0,140));
if(process.argv.includes('--tw')){
 const ft=r.getResearch('findTransitionWords');const sl=r.getResearch('countSentencesFromText')||[];
 const has=new Set((ft.sentenceResults||[]).map(x=>(x.sentence.text||String(x.sentence)).trim()));
 console.log('zinnen',ft.totalSentences,'met overgang',ft.transitionWordSentences,(100*ft.transitionWordSentences/ft.totalSentences).toFixed(1)+'%','nodig 30% =',Math.ceil(ft.totalSentences*.3));
 if(process.argv.includes('--list'))for(const x of sl){const q=x.sentence||x.text||'';const t=(q.text||String(q)).trim();if(!has.has(t))console.log('   -',t.slice(0,170));}
}
