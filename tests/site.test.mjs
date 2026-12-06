import {test,before,after} from "node:test";
import assert from "node:assert/strict";
import {createServer} from "node:http";
import {readFile} from "node:fs/promises";
import {resolve,extname,sep} from "node:path";
import {chromium} from "playwright";
let server,browser,url;
const root=resolve("_site");
before(async()=>{
  server=createServer(async(req,res)=>{
    try{
      const path=resolve(root,"."+new URL(req.url,"http://localhost").pathname.replace(/\/$/,"/index.html"));
      if(!path.startsWith(root+sep))throw Error("bad path");
      const body=await readFile(path);
      const types={".html":"text/html",".js":"text/javascript",".css":"text/css",".json":"application/json",".txt":"text/plain"};
      res.writeHead(200,{"Content-Type":types[extname(path)]||"application/octet-stream"});res.end(body);
    }catch{res.writeHead(404);res.end("Not found")}
  });
  await new Promise(r=>server.listen(0,"127.0.0.1",r));
  url="http://127.0.0.1:"+server.address().port+"/";
  browser=await chromium.launch({headless:true,args:["--enable-webgl","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--no-sandbox"]});
});
after(async()=>{await browser?.close();if(server)await new Promise(r=>server.close(r))});
test("WebGL skyline fits and remains above the plane; controls work without JS errors",async()=>{
  const page=await browser.newPage({viewport:{width:1280,height:900},reducedMotion:"reduce"});
  const errors=[];page.on("pageerror",e=>errors.push(e.message));page.on("console",m=>{if(m.type()==="error")errors.push(m.text())});
  await page.goto(url);await page.waitForSelector('#scene[data-ready="true"][data-mode="webgl"]',{timeout:25000});
  const snapshot=JSON.parse(await readFile(resolve(root,"data/contributions.json"),"utf8"));
  assert.equal(await page.locator("#total").textContent(),snapshot.days.reduce((a,d)=>a+d.count,0).toLocaleString("en-US"));
  assert.equal(await page.locator("#scene").getAttribute("data-towers"),"364");
  const check=async()=>{const d=await page.locator("#scene").evaluate(el=>({...el.dataset}));assert.equal(d.fit,"true");assert.ok(+d.elevation>=16&&+d.elevation<=54);assert.ok(+d.cameraY>0)};
  await check();const box=await page.locator("#scene").boundingBox();await page.mouse.move(box.x+box.width/2,box.y+box.height/2);await page.mouse.down();await page.mouse.move(box.x+box.width*.8,box.y+box.height*.95,{steps:5});await page.mouse.up();await page.waitForTimeout(300);await check();
  await page.locator("#scene").focus();await page.keyboard.press("ArrowLeft");assert.match(await page.locator("#pick").textContent(),/\d{4}-\d\d-\d\d · .* CONTRIBUTIONS/);
  await page.locator("#reset-view").click();await page.locator("#replay").click();
  await page.setViewportSize({width:390,height:844});await page.waitForTimeout(300);await check();
  await page.locator("#threads").fill("0");assert.equal(await page.locator("#thread-stat").textContent(),"50.5M/s");
  await page.locator("#skew").fill("0.4");assert.equal(await page.locator("#skew-value").textContent(),"0.40");
  await page.locator("#jump").click();assert.match(await page.locator("#risk-status").textContent(),/flagged/);
  await page.locator("#match").click();assert.match(await page.locator("#fills").textContent(),/A1 3.*A2 2/);
  await page.locator('[data-clients="16"]').click();assert.equal(await page.locator("#inference-stat").textContent(),"+11–51%");
  await page.locator('[data-clients="32"]').click();assert.equal(await page.locator("#inference-stat").textContent(),"Not reported");
  await page.locator("#docket-next").click();assert.match(await page.locator("#docket-status").textContent(),/source reference/);
  await page.locator("#hash").click();await page.waitForFunction(()=>document.querySelector("#trace").textContent.includes("config SHA-256"));
  await page.locator("#command").click();await page.locator("#search").fill("More systems");await page.locator("#commands button").first().click();assert.equal(await page.locator("#more details").getAttribute("open"),"");
  await page.locator('[data-demo="split"]').click();assert.match(await page.locator("#demo-split").textContent(),/5.01/);
  await page.screenshot({path:"dossier-mobile.png",fullPage:true});await page.setViewportSize({width:1280,height:900});await page.evaluate(()=>scrollTo(0,0));await page.waitForTimeout(300);await page.screenshot({path:"dossier-desktop.png",fullPage:true});
  assert.deepEqual(errors,[]);await page.close();
});
test("missing data is explicitly labeled sample; no WebGL falls back to interactive canvas",async()=>{
  const page=await browser.newPage({reducedMotion:"reduce"});
  await page.route("**/data/contributions.json",route=>route.fulfill({status:200,contentType:"application/json",body:"{}"}));
  await page.route("**/vendor/three.module.js",route=>route.fulfill({status:200,contentType:"text/javascript",body:"export const unavailable = true;"}));
  await page.goto(url);await page.waitForSelector('#scene[data-mode="2d"]');
  assert.match(await page.locator("#data-status").textContent(),/Illustrative sample/);
  await page.locator("#scene").focus();await page.keyboard.press("ArrowLeft");assert.match(await page.locator("#pick").textContent(),/CONTRIBUTIONS/);await page.close();
});
