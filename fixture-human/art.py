# SPDX-License-Identifier: AGPL-3.0-only
"""Aster: original hand-authored vector character and rig, no external artwork.
Generate SVG layer sources; render with scripts/render-fixture.mjs and crop.py.
"""
import json
from pathlib import Path
R=Path(__file__).parent
D=R/'svg';D.mkdir(exist_ok=True)
W,H=800,1000
defs='''<defs>
<linearGradient id="hair" x1="0" y1="0" x2=".7" y2="1"><stop stop-color="#eeeeff"/><stop offset=".45" stop-color="#aea6dc"/><stop offset="1" stop-color="#62588c"/></linearGradient>
<linearGradient id="hairback" x1="0" y1="0" x2=".7" y2="1"><stop stop-color="#9385bf"/><stop offset="1" stop-color="#423a61"/></linearGradient>
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff6ec"/><stop offset=".78" stop-color="#ffe0d4"/><stop offset="1" stop-color="#e8a6a7"/></linearGradient>
<linearGradient id="navy" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#435477"/><stop offset=".5" stop-color="#273b57"/><stop offset="1" stop-color="#142239"/></linearGradient>
<linearGradient id="teal" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#91e4d6"/><stop offset=".5" stop-color="#429e9e"/><stop offset="1" stop-color="#1b5c69"/></linearGradient>
<linearGradient id="shirt" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fffdf5"/><stop offset="1" stop-color="#c3d2de"/></linearGradient>
<linearGradient id="iris" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#70443c"/><stop offset=".55" stop-color="#bb7850"/><stop offset="1" stop-color="#f4ca77"/></linearGradient>
<radialGradient id="blush"><stop stop-color="#ef948e" stop-opacity=".47"/><stop offset="1" stop-color="#ef948e" stop-opacity="0"/></radialGradient>
</defs>'''
layers=[]
def path(d, fill, stroke='#393447', sw=3, t=''):
 return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {t}/>'
def line(d,color='#8579b1',sw=2,opacity=1):return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" opacity="{opacity}"/>'
def ellipse(x,y,rx,ry,fill,stroke='none',sw=0):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def rect(x,y,w,h,fill,rx=0,stroke='none',sw=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def save(id,group,pivot,body):
 (D/(id+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{defs}{body}</svg>')
 layers.append(dict(id=id,group=group,pivot=pivot))
def side(s,body):
 return body if s=='R' else f'<g transform="translate(800 0) scale(-1 1)">{body}</g>'
# Deep back hair gives depth to the independent face and side locks.
save('back_hair','hair',[.5,.19],path('M222 455 Q174 329 193 206 Q211 92 310 76 Q410 22 524 91 Q606 135 610 247 Q624 365 581 465 Q547 530 563 624 Q513 604 480 535 Q432 617 400 627 Q360 617 321 538 Q290 596 240 624 Q265 538 222 455 Z','url(#hairback)')+line('M232 213 Q199 356 278 523','#b3a1d7',5,.65)+line('M565 208 Q606 353 518 536','#b3a1d7',5,.65)+line('M300 156 Q235 259 285 408','#d3c7ee',3,.5))
# Tapered sleeves, cuffs, and hands; separate meshes anchored at shoulders.
for s,p in [('R',.33),('L',.67)]:
 body=path('M288 474 Q244 489 220 562 L168 743 Q165 765 182 779 L237 801 Q256 807 269 779 L326 615 L339 520 Z','url(#navy)')+path('M238 545 L207 672 L239 646 L272 525 Z','url(#teal)','none',0)+line('M232 571 Q214 639 203 702','#8397b3',3,.85)+path('M176 746 L270 773 L254 817 L167 788 Z','url(#shirt)')+line('M176 768 L260 795','#187b86',4)+path('M185 794 Q171 817 165 854 Q162 875 172 879 L181 849 Q175 892 188 895 L199 853 Q191 892 203 894 L215 850 Q207 883 219 879 L236 829 L247 813 Z','url(#skin)','#8b6468',2)
 save('arm_'+s,'body',[p,.49],side(s,body))
save('skirt_pleated','body',[.5,.77],path('M309 738 Q400 770 491 738 L558 974 Q400 1007 242 974 Z','url(#navy)')+path('M313 748 L289 984 L332 989 L354 762 Z','#486183','none',0)+path('M373 767 L362 996 L397 997 L408 771 Z','#1a2b46','none',0)+path('M449 763 L476 991 L509 987 L480 752 Z','#516784','none',0)+line('M253 965 Q400 996 548 965','#95bfca',4)+line('M301 780 L277 960 M364 786 L352 972 M445 786 L463 973 M497 780 L532 960','#8296af',2,.65))
save('neck_shadow','body',[.5,.43],path('M351 386 Q354 451 329 479 L400 523 L470 479 Q446 451 449 386 Z','url(#skin)','#9b686e',2)+path('M354 407 Q400 456 446 407 L442 432 Q398 475 358 432 Z','#e9a8a4','none',0))
save('body_inner','body',[.5,.52],path('M329 455 L281 467 Q297 564 312 618 Q315 680 294 752 Q400 785 506 752 Q485 680 488 618 Q503 564 519 467 L471 455 L400 493 Z','url(#shirt)')+path('M335 457 L400 493 L465 457 L459 502 L414 547 L400 526 L386 547 L341 502 Z','#f0f4ed','#728c9b',2)+line('M400 535 L400 760','#91a3b3',2)+line('M345 576 Q353 626 370 650 M455 576 Q447 626 430 650','#8ca2b3',2,.6))
save('jacket_torso','body',[.5,.52],path('M325 458 Q293 453 263 476 Q290 571 311 626 L296 754 Q400 794 504 754 L489 626 Q510 571 537 476 Q507 453 475 458 L440 528 Q461 622 454 722 L346 722 Q339 622 360 528 Z','url(#navy)')+path('M325 458 L360 528 L346 722 L311 724 L326 619 L281 485 Z','url(#teal)','none',0)+path('M475 458 L440 528 L454 722 L489 724 L474 619 L519 485 Z','url(#teal)','none',0)+line('M331 478 L345 533 L333 708 M469 478 L455 533 L467 708','#c6eee9',3)+line('M302 729 Q400 759 498 729','#d2b47b',3)+path('M292 741 Q400 773 508 741 L507 769 Q400 805 293 769 Z','#17253b')+rect(383,752,34,24,'#d3b679',6,'#8d714e',2)+rect(393,758,14,12,'#435477',2))
save('tie','accessory',[.5,.49],path('M390 489 L410 489 L423 512 L413 535 L429 634 L400 663 L371 634 L387 535 L377 512 Z','url(#teal)')+line('M389 517 L411 517 M387 535 L410 628','#caebdf',3)+path('M400 554 L409 572 L400 590 L391 572 Z','#e3c88e','none',0))
save('badge','accessory',[.6,.58],path('M468 558 L500 588 L468 618 L436 588 Z','#dfc48b','#685b54',2)+path('M468 568 L490 588 L468 608 L446 588 Z','#203d53','none',0)+path('M468 573 L472 584 L484 588 L472 592 L468 604 L464 592 L452 588 L464 584 Z','#e7d3a5','none',0))
# Ears, skin + blush and nose
for s,p in [('R',.345),('L',.655)]:
 save('ear_'+s,'head',[p,.3],side(s,path('M271 258 Q238 247 241 289 Q242 320 272 329 Z','url(#skin)','#a17077',2)+line('M258 271 Q243 280 258 304','#ca8b8e',3)))
save('face_base','head',[.5,.345],path('M265 164 Q307 118 400 117 Q493 118 535 164 Q559 211 550 298 Q545 375 489 409 Q446 447 400 451 Q354 447 311 409 Q255 375 250 298 Q241 211 265 164 Z','url(#skin)','#694f66',3)+ellipse(302,343,41,24,'url(#blush)')+ellipse(498,343,41,24,'url(#blush)')+line('M267 300 Q273 346 300 372','#e3aba7',2,.65)+line('M533 300 Q527 346 500 372','#e3aba7',2,.65))
save('nose','face',[.5,.34],ellipse(401,342,9,4,'#e2a7a0')+line('M397 336 Q404 339 407 342','#d9a39f',2,.7))
# Eye masks intentionally match exact iris/eyelid framing. Independent sclera, irises, pupils and lashes.
for s,cx in [('R',327),('L',473)]:
 # canonical left eye mirrored about center
 p=[cx/800,.276]
 save('eye_'+s+'_sclera','face',p,side(s,path('M274 276 Q294 248 326 250 Q355 251 378 275 Q355 300 326 299 Q296 299 274 276 Z','#fffbfa','#694f66',1.6)))
 save('eye_'+s+'_iris','face',p,side(s,ellipse(327,275,25,26,'url(#iris)','#704a48',1.8)+ellipse(327,276,13,18,'#392d3e')+line('M306 281 Q327 300 348 281','#f8dc99',2,.8)+ellipse(328,290,12,4,'#eebc72')))
 save('eye_'+s+'_highlight_main','face',p,side(s,ellipse(318,266,8,8,'#fffaf6')))
 save('eye_'+s+'_highlight_sub','face',p,side(s,ellipse(339,284,4,4,'#ffffff')))
 save('eye_'+s+'_lashes_upper','face',p,side(s,path('M270 271 Q289 246 326 246 Q355 247 381 275 L378 278 Q350 253 326 255 Q295 253 275 280 L268 279 Z','#504055','none',0)+path('M275 272 L263 260 L281 266 Z','#504055','none',0)+path('M283 263 L276 251 L290 259 Z','#504055','none',0)))
 save('eye_'+s+'_lashes_lower','face',p,side(s,line('M281 283 Q301 300 326 300 Q352 300 371 283','#9d697c',2)))
 save('eye_'+s+'_crease','face',p,side(s,line('M290 245 Q326 230 363 247','#b9919a',2,.7)))
 save('eye_'+s+'_closed','face',p,side(s,line('M274 275 Q327 296 378 275','#504055',5)+line('M279 278 L268 270 M287 284 L280 277','#504055',3)))
 save('brow_'+s,'face',[cx/800,.225],side(s,path('M282 230 Q324 210 366 227 L365 233 Q324 219 282 236 Z','#79678f','none',0)))
save('mouth_cavity','face',[.5,.384],path('M376 382 Q400 375 424 382 Q421 412 400 413 Q379 412 376 382 Z','#653f51','#a45c73',2))
save('mouth_tongue','face',[.5,.395],ellipse(400,403,12,6,'#e496a4'))
save('mouth_teeth','face',[.5,.383],path('M380 383 Q400 377 420 383 L416 390 Q400 394 384 390 Z','#fff4e9','none',0))
save('mouth_closed','face',[.5,.384],line('M376 383 Q399 392 424 383','#9e6576',3)+line('M395 394 Q400 396 405 394','#efa5a9',2))
# Side hair, separate front bangs and ahoge for motion.
for s,p in [('R',.30),('L',.70)]:
 body=path('M260 137 Q218 163 216 247 Q211 333 232 405 Q246 473 204 519 Q259 502 281 448 Q305 406 289 358 Q271 298 280 248 L311 174 Z','url(#hair)')+path('M247 185 Q224 286 252 377 Q272 428 235 483 Q283 442 267 368 Q247 274 278 174 Z','#dad2ef','none',0)+line('M246 185 Q218 291 249 384 Q262 442 231 486','#fffaff',3,.8)+line('M272 225 Q252 297 277 357','#8074a8',2,.85)
 save('hair_side_'+s,'hair',[p,.17],side(s,body))
save('hair_bangs','hair',[.5,.17],path('M218 221 Q204 119 291 80 Q383 30 484 70 Q570 93 586 172 Q593 211 556 269 Q535 226 511 199 Q502 241 472 270 Q467 226 442 191 Q426 238 391 265 Q405 217 382 188 Q348 242 309 267 Q312 224 296 194 Q278 241 240 257 Q247 208 218 221 Z','url(#hair)')+path('M239 151 Q292 74 382 77 Q336 101 319 163 Q316 126 331 109 Q273 134 239 151 Z','#fffaff','none',0)+path('M423 76 Q517 88 557 151 Q517 127 487 127 Q468 111 423 76 Z','#f5efff','none',0)+line('M230 197 Q244 112 333 84','#d7cbed',4,.8)+line('M342 95 Q319 154 308 205','#8678ab',2,.7)+line('M394 88 Q402 141 389 192','#8879ad',2,.75)+line('M447 92 Q478 139 479 207','#7c6e9f',2,.8)+line('M518 117 Q550 156 551 213','#8b7bae',2,.8))
save('ahoge','hair',[.48,.08],path('M381 88 Q354 45 404 20 Q439 16 451 41 Q426 33 410 49 Q399 60 406 86 Z','url(#hair)','#756489',2)+line('M391 76 Q375 42 415 31','#fff7ff',3,.75))
save('hairclip','accessory',[.68,.18],path('M514 161 L529 138 L535 165 L561 177 L535 185 L525 211 L513 185 L487 175 Z','#f2d494','#897248',2)+path('M524 155 L529 172 L546 178 L528 182 L522 197 L519 181 L503 176 L519 171 Z','#fff2c7','none',0))
save('earring_R','accessory',[.31,.32],path('M257 318 Q248 338 257 352 Q266 337 257 318 Z','#d9b97a','#92704c',2)+ellipse(257,351,5,6,'#82ded0','#527d87',1))
save('earring_L','accessory',[.69,.32],side('L',path('M257 318 Q248 338 257 352 Q266 337 257 318 Z','#d9b97a','#92704c',2)+ellipse(257,351,5,6,'#82ded0','#527d87',1)))
(R/'layers.json').write_text(json.dumps(layers,indent=2))
