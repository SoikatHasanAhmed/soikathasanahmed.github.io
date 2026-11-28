// Build the extended, original textbook chapters with offline MathJax SVGs.
const fs=require('fs'), path=require('path');
const {mathjax}=require('mathjax-full/js/mathjax.js');
const {TeX}=require('mathjax-full/js/input/tex.js');
const {SVG}=require('mathjax-full/js/output/svg.js');
const {liteAdaptor}=require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler}=require('mathjax-full/js/handlers/html.js');
const {AllPackages}=require('mathjax-full/js/input/tex/AllPackages.js');
const a=liteAdaptor(); RegisterHTMLHandler(a);
const html=mathjax.document('',{InputJax:new TeX({packages:AllPackages,formatError:(_j,e)=>{throw e}}),OutputJax:new SVG({fontCache:'none'})});
const esc=s=>s.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let result={}, eq=0, qs=0;
for(const chunk of fs.readFileSync(path.join(__dirname,'deep.txt'),'utf8').split(/^@@ /m).filter(x=>x.trim())){
 const [id,...lines]=chunk.trim().split('\n');let parts=[],quiz=[],words=0;
 for(const line of lines){if(line.startsWith('## '))parts.push(`<h3>${esc(line.slice(3))}</h3>`);else if(line.startsWith(':: ')){let s=line.slice(3);let svg=a.outerHTML(html.convert(s,{display:true,em:16,ex:8,containerWidth:800}));if(svg.includes('data-mjx-error')||svg.includes('merror'))throw Error(s);parts.push(`<figure class="display-math"><div class="equation-scroll" role="math" aria-label="${esc(s)}">${svg}</div><details class="math-source"><summary>Equation notation (LaTeX)</summary><code>${esc(s)}</code></details></figure>`);eq++;}else if(line.startsWith('?? ')){let [q,ans]=line.slice(3).split(' || ');if(!ans)throw Error('Missing answer '+id);quiz.push([q,ans]);qs++;}else if(line.trim()){parts.push(`<p>${esc(line)}</p>`);words+=line.trim().split(/\s+/).length;}}
 if(quiz.length<2||words<200)throw Error('Insufficient content '+id+' '+words);
 result[id]={article:parts.join('\n'),quiz,words};
}
if(Object.keys(result).length!==60)throw Error('Expected 60 topics');
fs.writeFileSync(path.join(__dirname,'deep.js'),'const DEEP='+JSON.stringify(result)+';\n');console.log('Built',Object.keys(result).length,'expanded sections,',eq,'new equations,',qs,'new worked questions,',Object.values(result).reduce((s,r)=>s+r.words,0),'new prose words');
