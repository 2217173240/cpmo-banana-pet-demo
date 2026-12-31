// SPDX-License-Identifier: AGPL-3.0-only
// Standalone Banana pet demo adapter for an explicitly opted-in local CPM-o build.
import { CuteRigPlayer } from 'banana-live2d-player';
const clamp=(x:number,lo=-1,hi=1)=>Math.min(hi,Math.max(lo,Number.isFinite(x)?x:0));
export function createStage(host:{getPlaybackLevel:()=>number}) {
  let canvas:HTMLCanvasElement,player:CuteRigPlayer,frame=0,seq=0,w=1,h=1,last=0,elapsed=0,tap=0,status='idle',mic=0,strength=.7,reduced=false,x=0,y=0,eyeX=0,eyeY=0,mouth=0;
  let mask:ImageData|null=null, extent:{x:number,y:number,width:number,height:number}|null=null;
  const sample=document.createElement('canvas'); sample.width=80;sample.height=80;
  const ctx=sample.getContext('2d',{willReadFrequently:true})!;
  function measure(){
    ctx.clearRect(0,0,80,80); ctx.drawImage(canvas,0,0,80,80); mask=ctx.getImageData(0,0,80,80);
    let l=80,r=-1,t=80,b=-1;
    for(let j=0;j<80;j++) for(let i=0;i<80;i++) if(mask.data[(j*80+i)*4+3]>24){l=Math.min(l,i);r=Math.max(r,i);t=Math.min(t,j);b=Math.max(b,j);}
    extent=r<0?null:{x:l*w/80,y:t*h/80,width:(r-l+1)*w/80,height:(b-t+1)*h/80};
  }
  let sampled=-1,disposed=false;
  function tick(now:number){
    if(disposed) return;
    const dt=last?Math.min(.06,(now-last)/1000):1/60;last=now;elapsed+=dt; tap=Math.max(0,tap-dt);
    const alpha=1-Math.exp(-dt*12); eyeX+=(x-eyeX)*alpha;eyeY+=(y-eyeY)*alpha;
    const k=strength*(reduced ? .35 : 1);
    const target=status==='speaking'?clamp(host.getPlaybackLevel()*1.5,0,1):0;
    mouth=target===0 && status!=='speaking'?0:mouth+(target-mouth)*alpha;
    const nod=status==='listening'?(-3-mic*4):status==='thinking'?Math.sin(elapsed*1.2)*4:status==='tool'?Math.sin(elapsed*2)*3:0;
    const pulse=tap>0?Math.sin(tap/.6*Math.PI):0;
    player.setParams({ParamEyeBallX:eyeX,ParamEyeBallY:-eyeY,ParamAngleX:eyeX*22*k,ParamAngleY:(-eyeY*14+nod)*k,ParamAngleZ:(-eyeX*6+pulse*9)*k,ParamBodyAngleX:eyeX*8*k,ParamBodyAngleY:-eyeY*4*k,ParamBodyAngleZ:(-eyeX*4+pulse*5)*k,ParamMouthOpenY:mouth,ParamMouthForm:pulse*.6});
    player.setExternalForce(pulse>0?{gravityX:0,gravityY:0,impulseX:pulse*.4,impulseY:0}:null);
    player.step(dt);
    if(elapsed-sampled>.09){measure();sampled=elapsed;}
    frame=requestAnimationFrame(tick);
  }
  return {
    init(c:HTMLCanvasElement,width:number,height:number) {canvas=c;player=new CuteRigPlayer(canvas,{autoPlay:false,cursorFollow:false,view:{zoom:1.14,panY:-.08},renderOptions:{head9AxisEnabled:true,backgroundStyle:'transparent'}});this.resize(width,height);frame=requestAnimationFrame(tick);},
    resize(width:number,height:number){w=Math.max(1,width);h=Math.max(1,height);canvas.width=Math.round(w);canvas.height=Math.round(h);canvas.style.width=w+'px';canvas.style.height=h+'px';},
    async loadRole(role:{baseUrl:string,custom?:{model:string}}){const token=++seq;const model=role.custom?.model;if(!model)throw Error('Missing rig');const base=new URL(role.baseUrl+'/',location.origin); const pack=await fetch(new URL('pack.json',base)).then(r=>{if(!r.ok)throw Error('Missing original pack settings');return r.json()});
      await player.loadRigUrl(new URL(model,base).href,{renderConfig:pack.render,resolveAssetUrl:src=>{const match=/^\.\/characters\/ai-deepseek\/(parts\/[a-zA-Z0-9_-]+\.png)$/.exec(src);if(!match)throw Error('Unexpected asset path in original DeepSeek-chan rig');return new URL(match[1],base).href}});if(token===seq){sampled=-1;}},
    setStatus(s:string){status=s;},setMicLevel(v:number){mic=clamp(v,0,1);},setAnimationStrength(v:number){strength=clamp(v,0,1);},setReduceMotion(v:boolean){reduced=v; player.setPhysicsConfig({enabled:!v});},
    setLookAt(gx:number,gy:number){x=clamp(gx);y=clamp(gy);},clearLookAt(){x=y=0;},
    playTap(){tap=.6;},
    modelBounds(){return extent;},hitRect(){return extent;},maskExtent(){return extent?{left:extent.x,right:extent.x+extent.width}:null;},
    hitTest(px:number,py:number){return !!mask&&px>=0&&px<w&&py>=0&&py<h&&mask.data[(Math.floor(py/h*80)*80+Math.floor(px/w*80))*4+3]>24;},
    drawMaskDebug(target:HTMLCanvasElement){if(!mask)return false;target.width=80;target.height=80;target.style.width=w+'px';target.style.height=h+'px';const out=new ImageData(80,80);for(let i=0;i<6400;i++){out.data[i*4]=255;out.data[i*4+3]=mask.data[i*4+3]>24?100:0;} target.getContext('2d')?.putImageData(out,0,0);return true;},
    destroy(){disposed=true;seq++;cancelAnimationFrame(frame);player?.destroy();mask=null;extent=null;},
    // Local test-only diagnostics (not required by CPM-o).
    inspect(){return {status,mouth,eyeX,eyeY,tap,params:player.getParams(),extent};},
  };
}
