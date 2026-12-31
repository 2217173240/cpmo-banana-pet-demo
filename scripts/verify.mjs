import { chromium } from 'playwright-core';
import fs from 'node:fs/promises';
const base=process.env.DEMO_URL||'http://127.0.0.1:46792';
const executablePath=process.env.CHROME_PATH;
if(!executablePath) throw new Error('Set CHROME_PATH to a locally installed Chromium/Chrome.');
const browser=await chromium.launch({executablePath,headless:true,args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required','--mute-audio']});
const check=(condition,message)=>{if(!condition)throw new Error(message)};
let socket,config={role:'nova',followRange:1500,mouseScheme:'left_start_right_menu'},commands=[];
try {
  const page=await browser.newPage({viewport:{width:430,height:720}});
  await page.addInitScript(()=>Object.defineProperty(navigator.mediaDevices,'getUserMedia',{configurable:true,value:async()=>{const c=new AudioContext();const d=c.createMediaStreamDestination();window.__testSilentInput=c;return d.stream;}}));
  await page.route('**/api/v1/**',async route=>{
    const u=new URL(route.request().url());
    if(u.pathname.endsWith('/config/pet')){
      if(route.request().method()==='PUT'){Object.assign(config,route.request().postDataJSON().values);return route.fulfill({json:{code:0,data:{namespace:'pet',version:1}}});}
      return route.fulfill({json:{code:0,data:{namespace:'pet',label:'Pet',version:1,fields:Object.entries(config).map(([key,value])=>({key,value,source:'runtime'}))}}});
    }
    if(u.pathname.endsWith('/interaction/live'))return route.fulfill({json:{code:0,data:{active:false}}});
    return route.fulfill({status:404,json:{code:1,msg:'Offline test'}});
  });
  await page.routeWebSocket('**/ws',s=>s.onMessage(()=>{}));
  await page.routeWebSocket('**/ws/interaction',s=>{socket=s;s.onMessage(raw=>{const m=JSON.parse(raw);if(m.type!=='audio.chunk')commands.push(m.type+(m.action?':'+m.action:''));if(m.type==='session.start')s.send(JSON.stringify({type:'session.state',active:true,muted:false}));if(m.type==='session.end')s.close();});});
  const errors=[];page.on('pageerror',e=>errors.push(String(e)));
  await page.goto(base+'/pet.html');
  await page.locator('.pet-root[data-renderer="orb"]').waitFor({timeout:20000});
  await page.evaluate(()=>window.__cpmPet.onCommand('role:banana-demo'));
  const canvas=page.locator('.pet-canvas-wrap canvas');await canvas.waitFor({timeout:15000});await page.waitForTimeout(1800);
  const b=await canvas.boundingBox();check(b,'No rendered canvas');
  await page.evaluate(()=>{const c=document.createElement('div');c.style.cssText='position:fixed;top:9px;left:10px;font:12px system-ui;color:#555;background:rgba(255,255,255,.96);padding:4px;z-index:99999;pointer-events:none';c.textContent='DeepSeek-chan · 上善无形 / ZipZipPipe · CC BY-NC-SA 4.0 | fan art';document.body.append(c);});
  await fs.mkdir('out',{recursive:true});await page.screenshot({path:'out/ai-deepseek.png'});
  await page.evaluate(async()=>{const m=await import('/src/store/interactionSession.ts');window.testStore=m.useInteractionSessionStore;window.testRms=m.getPlaybackLevel;});
  await page.mouse.move(b.x+b.width*.9,b.y+b.height*.25,{steps:12});await page.waitForTimeout(650);await page.screenshot({path:'out/gaze.png'});
  await page.mouse.click(b.x+b.width*.5,b.y+b.height*.5);
  const read=()=>page.evaluate(()=>{const s=window.testStore.getState();return{status:s.status,active:s.session?.active,speaking:s.speaking,rms:window.testRms(),tasks:s.delegations.map(t=>[t.delegationId,t.status])}});
  await page.waitForFunction(()=>window.testStore.getState().session?.active===true,undefined,{timeout:15000});
  for(let i=0;i<20&&!socket;i++) await new Promise(r=>setTimeout(r,100));
  check(socket,'No session WebSocket; real click did not start the mock session');
  const send=m=>socket.send(JSON.stringify(m));
  send({type:'delegation.update',delegationId:'fixture-task',status:'running',summary:'Offline test',ts:Date.now()});
  await page.waitForTimeout(300);
  // Non-musical generated signal for PCM-path testing, not a model response.
  const pcm=Buffer.alloc(24000*2*6);
  for(let i=0;i<pcm.length/2;i++)pcm.writeInt16LE(Math.round(9000*Math.sin(2*Math.PI*233*i/24000)*(0.55+0.45*Math.sin(2*Math.PI*3*i/24000))),i*2);
  send({type:'transcript.delta',role:'assistant',text:'Synthetic playback fixture',turn:1});
  for(let i=0;i<pcm.length;i+=48000)send({type:'audio.out',pcm:pcm.subarray(i,i+48000).toString('base64'),sampleRate:24000,turn:1});
  await page.waitForTimeout(1800);
  const playing=await read();check(playing.speaking&&playing.rms>0.02,'Actual PCM was not playing');
  await page.screenshot({path:'out/speaking.png'});
  await page.evaluate(()=>window.__cpmPet.onCommand('interrupt'));
  send({type:'audio.out',pcm:pcm.subarray(0,48000).toString('base64'),sampleRate:24000,turn:1});
  await page.waitForTimeout(1100);const cut=await read();
  check(!cut.speaking&&cut.rms<0.01&&cut.tasks[0]?.[1]==='running','Interruption or task persistence failed');
  send({type:'delegation.update',delegationId:'fixture-task',status:'done',summary:'Done',ts:Date.now()});
  await page.waitForTimeout(300);
  await page.evaluate(()=>window.__cpmPet.onCommand('toggle-conversation'));
  await page.waitForTimeout(500);const end=await read();
  check(end.status==='idle','Expected idle');check(commands.includes('control:interrupt'),'Actual interrupt not sent');check(!errors.length,'Uncaught JS errors');
  const results={playing,cut,end,commands,errors};
  console.log(JSON.stringify(results,null,2));await fs.writeFile('out/results.json',JSON.stringify(results,null,2));
} finally { await browser.close(); }
