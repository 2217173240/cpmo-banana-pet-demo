# SPDX-License-Identifier: AGPL-3.0-only
from PIL import Image
from pathlib import Path
import json
d=Path(__file__).parent;(d/'parts').mkdir(exist_ok=True)
parts=[]
for z,l in enumerate(json.loads((d/'layers.json').read_text())):
 im=Image.open(d/'rendered'/f"{l['id']}.png").convert('RGBA')
 box=im.getchannel('A').getbbox()
 if not box:raise ValueError(l)
 x,y,r,b=box; im.crop(box).save(d/'parts'/f"{l['id']}.png")
 parts.append(dict(id=l['id'],name=l['id'],nameZh=l['id'],src='parts/'+l['id']+'.png',group=l['group'],zIndex=z,pivot=l['pivot'],meshCols=12,meshRows=12,bounds=dict(x=x,y=y,w=r-x,h=b-y),opacity=1,visible=True))
rig=dict(modelName='Aster',canvasWidth=800,canvasHeight=1000,headPivot=[.5,.34],neckPivot=[.5,.45],eyeRCenter=[327/800,.275],eyeLCenter=[473/800,.275],mouthCenter=[.5,.384],parts=parts)
(d/'rig.json').write_text(json.dumps(rig,indent=2))
