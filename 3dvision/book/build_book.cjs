// Build self-contained SVG math. npm install mathjax-full@3.2.2 before rebuilding.
const fs=require('fs'),path=require('path');
const {mathjax}=require('mathjax-full/js/mathjax.js');
const {TeX}=require('mathjax-full/js/input/tex.js');
const {SVG}=require('mathjax-full/js/output/svg.js');
const {liteAdaptor}=require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler}=require('mathjax-full/js/handlers/html.js');
const {AllPackages}=require('mathjax-full/js/input/tex/AllPackages.js');
const dir=__dirname,adaptor=liteAdaptor(); RegisterHTMLHandler(adaptor);
const tex=new TeX({packages:AllPackages,formatError:(_jax,err)=>{throw err}});
const html=mathjax.document('',{InputJax:tex,OutputJax:new SVG({fontCache:'none'})});
const esc=x=>x.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sections=x=>Object.fromEntries(x.trim().split(/^@@ /m).filter(Boolean).map(s=>{let i=s.indexOf('\n');return [+s.slice(0,i),s.slice(i+1).trim().split('\n')]}));
const chapters=sections(fs.readFileSync(path.join(dir,'chapters.txt'),'utf8'));
const eqs=sections(fs.readFileSync(path.join(dir,'equations.tex'),'utf8'));
const examples=fs.readFileSync(path.join(dir,'examples.tex'),'utf8').trim().split('\n');
if(Object.keys(chapters).length!==60||examples.length!==60)throw Error('Incorrect chapter or example count');
let equations=0,questions=0;
function math(latex,label){equations++;let svg=adaptor.outerHTML(html.convert(latex,{display:true,em:16,ex:8,containerWidth:800}));if(svg.includes('data-mjx-error')||svg.includes('merror'))throw Error(latex);return `<figure class="display-math"><div class="equation-scroll" role="math" aria-label="${esc(label)}">${svg}</div><details class="math-source"><summary>Equation notation (LaTeX)</summary><code>${esc(latex)}</code></details></figure>`}
const result={};
for(let n=1;n<=60;n++){let k=0,quiz=[],parts=[];for(const line of chapters[n]){if(line.startsWith('## '))parts.push(`<h3>${esc(line.slice(3))}</h3>`);else if(line.startsWith(':: ')){let source=line.slice(3);let latex=eqs[n]?.[k++]??source;parts.push(math(latex,source));}else if(line.startsWith('?? ')){let [q,a]=line.slice(3).split(' || ');if(!a)throw Error('Bad quiz '+n);quiz.push([q,a]);questions++;}else if(line.trim())parts.push(`<p>${esc(line)}</p>`)}if(eqs[n]&&k!==eqs[n].length)throw Error('Equation count mismatch '+n);if(quiz.length!==3)throw Error('Quiz count '+n);result[n]={article:parts.join('\n'),example:math(examples[n-1],examples[n-1]),quiz};}
fs.writeFileSync(path.join(dir,'book.js'),'const TEXTBOOK='+JSON.stringify(result)+';\n');console.log(`${Object.keys(result).length} chapters, ${equations} typeset equations, ${questions} worked questions`);
