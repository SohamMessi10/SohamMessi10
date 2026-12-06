import {mkdirSync,writeFileSync} from 'node:fs';
function cards(){
const esc=s=>s.replace(/&/g,"&amp;").replace(/</g,"&lt;");
const t=(x,y,s,z=12,c="#A49489",font="monospace")=>`<text x="${x}" y="${y}" font-size="${z}" fill="${c}" font-family="${font}">${esc(s)}</text>`;
const wrap=(h,title,b)=>`<svg xmlns="http://www.w3.org/2000/svg" width="900" height="${h}" viewBox="0 0 900 ${h}" role="img" aria-label="${esc(title)}"><title>${esc(title)}</title><rect x=".5" y=".5" width="899" height="${h-1}" rx="8" fill="#1A1411" stroke="#2D231E"/>${b}</svg>\n`;
return {"cards/hero-dark.svg":wrap(171,"Soham Chavan — Build. Measure. Prove.",t(27,29,"SOHAM CHAVAN / PROOF OF WORK")+t(27,86,"Soham Chavan",46,"#F5EFEA","Georgia")+t(29,120,"Build. Measure. Prove.",24,"#F5B585","Georgia")+`<path d="M28 135H872" stroke="#2D231E"/>`+t(29,156,"QUANTITATIVE SYSTEMS · RELIABLE SOFTWARE · APPLIED AI")+t(680,29,"INTERACTIVE DOSSIER ↗",12,"#F5B585")),"cards/engineering-metrics-dark.svg":wrap(108,"281.3M paths/s; 107× lower RMSE; ~145K events/s; 862 tests; 2 prizes",[["281.3M","PATHS / SEC"],["107×","LOWER RMSE"],["~145K","EVENTS / SEC"],["862","DOCUMENTED TESTS"],["2","HACKATHON PRIZES"]].map(([n,l],i)=>{const x=20+i*180;return (i?`<path d="M${x-20} 19V89" stroke="#2D231E"/>`:"")+t(x,49,n,31,i===0?"#F5B585":"#F5EFEA","Georgia")+t(x,77,l,10)}).join(""))}
}
const root=new URL('../',import.meta.url);mkdirSync(new URL('cards/',root),{recursive:true});for(const [path,svg] of Object.entries(cards()))writeFileSync(new URL(path,root),svg);
