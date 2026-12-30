// Zelfde regels als vasch_yoast_copy() in vasch-site.php: alleen de leestekst telt, geen knoppen, formulieren, reviews of rekentools
module.exports=function(h){
 return h.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi,'')
  .replace(/<nav\b[^>]*>[\s\S]*?<\/nav>/gi,'')
  .replace(/<!--yx-->[\s\S]*?<!--\/yx-->/g,'')
  .replace(/<form\b[^>]*>[\s\S]*?<\/form>/gi,'')
  .replace(/<button\b[^>]*>[\s\S]*?<\/button>/gi,'')
  .replace(/<section class="(?:rv-mini|x-cta)[^"]*"[^>]*>[\s\S]*?<\/section>/gi,'')
  .replace(/<div class="x-act"[^>]*>[\s\S]*?<\/div>/gi,'')
  .replace(/<a class="x-rv"[^>]*>[\s\S]*?<\/a>/gi,'')
  .replace(/<ul class="x-ticks"[^>]*>[\s\S]*?<\/ul>/gi,'')
  .replace(/<p class="eyebrow"[^>]*>[\s\S]*?<\/p>/gi,'');
};
