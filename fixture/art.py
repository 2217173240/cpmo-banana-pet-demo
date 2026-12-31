# SPDX-License-Identifier: AGPL-3.0-only

"""Original layered artwork for the star kitten. Regenerate with Pillow."""
from PIL import Image,ImageDraw
from pathlib import Path
import json,math
out=Path(__file__).parent/'parts'
out.mkdir(exist_ok=True)
parts=[]
ink='#492e48'; milk='#fff4d9'; ginger='#ffae65'; pink='#ff8883'
def start():
 global im,d
 im=Image.new('RGBA',(640,640))
 d=ImageDraw.Draw(im)
def oval(x,y,w,h,c,o=None,t=8):
 d.ellipse((x-w,y-h,x+w,y+h),c,o,t)
def line(p,c,w):
 d.line(p,c,w,joint='curve')
 for x,y in (p[0],p[-1]):oval(x,y,w//2,w//2,c)
def save(id,g,x,y,mirror=False):
 img=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if mirror else im
 a,b,r,s=img.getbbox()
 img.crop((a,b,r,s)).save(out/(id+'.png'))
 parts.append(dict(id=id,name=id,nameZh=id,src='parts/'+id+'.png',group=g,zIndex=len(parts),pivot=[x/640,y/640],meshCols=12,meshRows=12,bounds=dict(x=a,y=b,w=r-a,h=s-b),opacity=1,visible=True))
start()
line([(439,532),(513,507),(544,460),(543,411)],ink,83)
line([(439,532),(513,507),(544,460),(543,411)],ginger,64)
oval(543,411,32,32,milk)
oval(320,468,168,121,milk,ink,11)
for x in [228,412]:oval(x,547,58,38,milk,ink,10)
d.rounded_rectangle((162,401,478,492),45,'#469bba',ink,10)
d.rounded_rectangle((179,414,463,463),25,'#71e1d5')
oval(320,481,38,38,'#ffc45e',ink,9)
oval(311,468,12,7,'#fff9ce')
oval(320,489,7,8,ink)
save('body_inner','body',320,450)
start()
p=[(130,254),(130,111),(141,82),(160,76),(189,87),(280,167)]
line(p,ink,31); d.polygon(p,ginger);line(p,ginger,10)
d.polygon([(157,210),(161,115),(234,175)],pink)
for i,s in enumerate('RL'):save('cat_ear_'+s,'head',168 if not i else 472,210,i)
start()
oval(320,299,233,174,'#ffd19a',ink,11)
oval(320,286,221,149,milk)
for x,y in [(288,158),(323,168),(358,158)]:oval(x,y,12,22,ginger)
for x in (173,467):
 oval(x,353,43,20,'#ffafa1')
 for k in [-13,0,13]:line([(x+k,347),(x+k-5,356)],pink,4)
for i in (-1,1):
 for y in (332,362):line([(320+i*197,y),(320+i*253,y+(y-349)*.7)],ink,7)
oval(320,331,12,8,'#b66462')
save('face_base','head',320,370)
for j,s in enumerate('RL'):
 x=221+198*j
 start();oval(x,294,42,54,'#fffdf7',ink,7);save('eye_'+s+'_sclera','face',x,294)
 start();oval(x,294,36,49,ink);oval(x,318,24,16,'#985557');oval(x-10,275,13,14,'white');oval(x+14,296,6,6,'white');save('eye_'+s+'_iris','face',x,294)
 start();line([(x-29,297),(x-12,282),(x,279),(x+12,282),(x+29,297)],ink,10);save('eye_'+s+'_closed','face',x,294)
start();oval(320,368,27,26,ink);oval(320,377,18,11,pink);save('mouth_cavity','face',320,368)
start()
for x in (303,337):d.arc((x-17,335,x+17,364),0,180,ink,7)
save('mouth_closed','face',320,354)
rig=dict(modelName='Milu',canvasWidth=640,canvasHeight=640,headPivot=[.5,.58],neckPivot=[.5,.68],eyeLCenter=[419/640,294/640],eyeRCenter=[221/640,294/640],mouthCenter=[.5,359/640],parts=parts)
(out.parent/'rig.json').write_text(json.dumps(rig,indent=2))
