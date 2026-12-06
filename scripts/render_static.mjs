// Generated SVGs are committed; change this source, then regenerate.
import { writeFileSync, mkdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
function buildCards(){
 const out={};
 const themes={dark:{bg:"#0D1117",surface:"#11161D",border:"#242C37",fg:"#F0F6FC",muted:"#8B949E",accent:"#D29922",green:"#3FB950"},light:{bg:"#FFFFFF",surface:"#F6F8FA",border:"#D0D7DE",fg:"#1F2328",muted:"#59636E",accent:"#805600",green:"#1A7F37"}};
 const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
 for(const [mode,p] of Object.entries(themes)){
 const text=(x,y,s,size=14,color=p.fg,cls="sans",weight=400,extra="")=>`<text x="${x}" y="${y}" font-size="${size}" fill="${color}" class="${cls}" font-weight="${weight}" ${extra}>${esc(s)}</text>`;
 const line=(x1,y1,x2,y2,color=p.border)=>`<path d="M${x1} ${y1}L${x2} ${y2}" fill="none" stroke="${color}"/>`;
 const wrap=(name,w,h,title,body,defs="")=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" role="img" aria-label="${esc(title)}"><title>${esc(title)}</title><defs>${defs}</defs><style>.sans{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif}.mono{font-family:'SF Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}.cursor{animation:blink 2.4s ease-in-out infinite}.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 3s ease-in-out infinite}.curve{stroke-dasharray:1;stroke-dashoffset:0;animation:draw 1.6s ease-out both}@keyframes blink{0%,100%{opacity:1}50%{opacity:.25}}@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.6;transform:scale(.82)}}@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@media(prefers-reduced-motion:reduce){.cursor,.pulse,.curve{animation:none}}</style><rect x=".5" y=".5" width="${w-1}" height="${h-1}" rx="9" fill="${p.bg}" stroke="${p.border}"/>${body}</svg>\n`;
 const save=(name,w,h,title,body,defs)=>{out[`cards/${name}-${mode}.svg`]=wrap(name,w,h,title,body,defs)};
 const gridId=`hero-${mode}-grid`;
 save("hero",900,185,"Soham Chavan — Build. Measure. Prove.",`<rect x="1" y="1" width="898" height="183" rx="9" fill="url(#${gridId})" opacity=".05"/>`+text(27,28,"SOHAM CHAVAN / ENGINEERING INDEX",11,p.muted,"mono",500)+text(873,28,"↗",17,p.muted,"sans",400,'text-anchor="end"')+text(450,79,"Soham Chavan",43,p.fg,"sans",650,'text-anchor="middle"')+text(450,116,"Build. Measure. Prove.",22,p.fg,"mono",400,'text-anchor="middle"')+`<rect x="594" y="98" width="8" height="21" rx="1" fill="${p.accent}" class="cursor"/>`+line(28,138,872,138)+text(450,162,"QUANTITATIVE SYSTEMS  ·  RELIABLE SOFTWARE  ·  APPLIED AI",12,p.muted,"mono",400,'text-anchor="middle"'),`<pattern id="${gridId}" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".8" fill="${p.fg}"/></pattern>`);
 let b="";const kpis=[["281.3M","PATHS / SEC"],["107×","LOWER RMSE"],["~145K","EVENTS / SEC"],["862","DOCUMENTED TESTS"],["2","HACKATHON PRIZES"]];kpis.forEach(([n,l],i)=>{const x=18+i*180;if(i)b+=line(x-18,22,x-18,93);b+=text(x,53,n,29,i===0?p.accent:p.fg,"mono",600)+text(x,79,l,10,p.muted,"mono",500)});
 save("engineering-metrics",900,115,"Repository benchmark metrics: 281.3M paths/sec, 107× lower RMSE, approximately 145K events/sec, 862 tests, 2 prizes",b);
 const vals=[50.5,99.4,193.7,281.3],threads=[1,2,4,8];
 const spark=vals.map((v,i)=>`${640+i*70},${162-v/281.3*39}`).join(" ");
 save("pathforge",900,190,"PathForge — 281.3M paths/s, 5.57× scaling",text(27,28,"01 / FLAGSHIP · QUANTITATIVE COMPUTING",11,p.muted,"mono",500)+text(873,28,"↗",18,p.muted,"sans",400,'text-anchor="end"')+text(27,78,"PathForge",35,p.fg,"sans",650)+text(27,107,"Deterministic parallel Monte Carlo pricing.",16,p.muted)+text(27,150,"C++20  ·  PYBIND11  ·  340 TESTS",12,p.muted,"mono",500)+line(550,48,550,165)+text(580,80,"281.3M",40,p.accent,"mono",600)+text(580,103,"PATHS / SEC · 5.57× SCALING",12,p.muted,"mono",500)+`<polyline points="${spark}" fill="none" stroke="${p.accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>`+vals.map((v,i)=>`<circle cx="${640+i*70}" cy="${162-v/281.3*39}" r="2.8" fill="${p.accent}"/>`).join(""));
 let chart=text(26,27,"PATHFORGE / APPLE M3 THREAD SCALING",12,p.muted,"mono",500)+text(26,51,"Million paths per second",19,p.fg,"sans",600);
 for(const v of [0,100,200,300]){const y=192-v/300*116;chart+=line(100,y,850,y)+text(88,y+4,v,11,p.muted,"mono",400,'text-anchor="end"')}
 const xs=[150,370,590,810], ys=vals.map(v=>192-v/300*116);
 chart+=`<polyline pathLength="1" points="${xs.map((x,i)=>`${x},${ys[i]}`).join(" ")}" fill="none" stroke="${p.accent}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="curve"/>`;
 xs.forEach((x,i)=>{chart+=`<circle cx="${x}" cy="${ys[i]}" r="4" fill="${p.bg}" stroke="${p.accent}" stroke-width="2"/>`+text(x,ys[i]-10,vals[i],12,p.fg,"mono",500,'text-anchor="middle"')+text(x,214,`${threads[i]} thread${threads[i]===1?"":"s"}`,11,p.muted,"mono",400,'text-anchor="middle"')});
 save("pathforge-benchmark",900,240,"Apple M3 benchmark: 50.5, 99.4, 193.7, 281.3 million paths per second",chart);
 const bento=[
 ["vollens","02 / NUMERICAL METHODS","VolLens","20/20 in range","Static arbitrage checks","LIVE DEMO"],
 ["risk-monitor","03 / EVENT-TIME SYSTEMS","Streaming Risk Monitor","19/20 jumps","~145K events/s",""],
 ["microstructure","04 / MATCHING ENGINES","Market Microstructure","195 tests","Exact price-time priority",""],
 ["inference-bench","05 / AI INFRASTRUCTURE","Inference Bench","+36–105%","Throughput · 64 clients",""],
 ["docket","06 / APPLIED AI · TEAM","Docket","2 prizes","Cal Hacks 13.0",""],
 ["currently-building","07 / RESEARCH INFRASTRUCTURE","Experiment Runner","Active","Reproducible experiments","IN PROGRESS"]];
 for(const [name,label,title,metric,sub,status] of bento){
 let body=text(19,25,label,10,p.muted,"mono",500)+text(420,25,"↗",17,p.muted,"sans",400,'text-anchor="end"')+text(19,63,title,25,p.fg,"sans",650)+line(19,78,421,78)+text(19,119,metric,29,status==="IN PROGRESS"?p.green:p.accent,"mono",600)+text(19,148,sub,13,p.muted,"sans",400);
 if(status){const bw=status==="LIVE DEMO"?105:119;body+=`<rect x="${421-bw}" y="151" width="${bw}" height="24" rx="12" fill="${p.surface}" stroke="${p.border}"/><circle cx="${432-bw}" cy="163" r="3.5" fill="${p.green}" class="pulse"/>`+text(442-bw,167,status,10,p.green,"mono",600)}
 save(name,440,185,`${title} — ${metric} · ${sub}`,body);
 }
 }
 return out;
}
const root = new URL('../', import.meta.url);
mkdirSync(fileURLToPath(new URL('cards/', root)), {recursive:true});
for (const [name, svg] of Object.entries(buildCards())) writeFileSync(fileURLToPath(new URL(name, root)), svg, 'utf8');
