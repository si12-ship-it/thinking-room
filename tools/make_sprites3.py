# 3차(정리판): 욕조 재작업 + 가구 디테일 보강(장식선·테두리 위주, 엉뚱한 소품·조각상·거품 등 제거) + 문/창문/벽촛대/초상화/계단. 실행: python tools/make_sprites3.py (1·2차 생성 후 덮어씀)
import make_sprites as m
from make_sprites import *
from PIL import Image,ImageDraw
def outline(im,c=(20,10,6,255)):
    o=im.copy();a=im.split()[3].load();po=o.load();W,H=im.size
    for y in range(H):
        for x in range(W):
            if a[x,y]==0 and any(0<=x+dx<W and 0<=y+dy<H and a[x+dx,y+dy]>200 for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):po[x,y]=c
    return o
def vgrad(W,H,c,k0,k1):
    g=Image.new('RGBA',(W,H));d=ImageDraw.Draw(g)
    for j in range(H):d.line([(0,j),(W,j)],fill=mix(c,k0+(k1-k0)*j/max(1,H-1)))
    return g
def maskrr(W,H,box,r):
    mk=Image.new('L',(W,H),0);ImageDraw.Draw(mk).rounded_rectangle(box,radius=r,fill=255);return mk
def tub(w,h):
    # 깔끔한 욕조: 테두리 + 물 + 수도꼭지 + 작은 발. (거품·오리·파문·배수구 등 장식 소품 없음)
    p=Sp(w,h);W,H=w*S,h*S;im=p.im
    for x in(6,W-12):p.rect(x,H-8,6,7,GLD);p.rect(x,H-8,6,1,mix(GLD,.4))
    p.d.rounded_rectangle([0,8,W-1,H-8],radius=16,fill=OL)
    im.paste(vgrad(W,H,hx('#f4f0e6'),.1,-.2),(0,0),maskrr(W,H,[1,9,W-2,H-9],15))
    p.d.rounded_rectangle([1,9,W-2,H-9],radius=15,outline=hx('#b8b0a0'))
    p.d.rounded_rectangle([7,16,W-8,H-16],radius=11,fill=hx('#6a8898'))
    im.paste(vgrad(W,H,hx('#7fb4cc'),.2,-.25),(0,0),maskrr(W,H,[9,18,W-10,H-18],9))
    p.rect(14,22,W-28,1,hx('#a8d4e6'))
    p.block(W//2-6,0,12,8,GLD,False,.3);p.rect(W//2-2,7,4,8,GLD)
GEN['tub']=tub
def wrap(name,fn):
    o=GEN[name]
    def g(w,h):o(w,h);fn(m.LAST,w*S,h*S,w,h)
    GEN[name]=g
# 디테일 보강: 장식선·테두리·질감 같은 구조적 디테일만 추가 (새 소품은 추가하지 않음)
def d_bed(p,W,H,w,h):
    for i in range(10,W-10,10):p.d.arc([i,6,i+8,16],180,360,fill=mix(WD3,.5));p.rect(i+3,12,2,5,mix(WD3,-.3))
    p.d.rectangle([7,44,W-8,H-16],outline=GLD)
    for i in range(8,W-8,4):p.rect(i,53,2,2,CRM)
def d_sofa(p,W,H,w,h):
    p.rect(2,2,W-4,1,GLD)
def d_table(p,W,H,w,h):
    for x in range(10,W-10,3):p.rect(x,H//2+2,1,2,CRM)
def d_desk(p,W,H,w,h):
    p.rect(3,19,W-6,1,mix(WD,-.4))
def d_piano(p,W,H,w,h):
    p.rect(W//2-3,H-6,6,2,GLD)
def d_ward(p,W,H,w,h):
    p.d.rectangle([W//2+3,12,W-7,H-12],outline=mix(WD,-.4));p.rect(W//2+5,16,1,H-34,mix(WD,.4));p.rect(10,20,1,12,(255,255,255,255));p.rect(14,24,1,6,(255,255,255,255))
    p.rect(2,H-4,5,4,WD2);p.rect(W-7,H-4,5,4,WD2)
def d_chair(p,W,H,w,h):
    for x in(12,16,20):p.rect(x,17,2,2,GLD)
    p.rect(8,22,16,1,GLD)
def d_lamp(p,W,H,w,h):
    p.rect(9,11,14,1,GLD)
    for x in range(9,23,3):p.rect(x,13,1,3,GLD)
def d_boiler(p,W,H,w,h):
    M=hx('#3a3a44');p.block(0,8,8,8,M,False);p.block(W-6,30,6,26,M,False)
def d_billiard(p,W,H,w,h):
    p.d.rectangle([5,9,W-6,H-15],outline=GLD)
for n,f in(('bed',d_bed),('sofa',d_sofa),('table',d_table),('desk',d_desk),('piano',d_piano),('ward',d_ward),('chair',d_chair),('lamp',d_lamp),('boiler',d_boiler),('billiard',d_billiard)):wrap(n,f)
for t,w,h in sorted(used):
    if t in GEN:GEN[t](w,h);m.LAST.im=outline(m.LAST.im) if t!='wine' else m.LAST.im;m.LAST.im.save(os.path.join(OUT,f'{t}_{w}x{h}.png'))
FL=hx('#ffd060');FH=hx('#ffe9a0')
# ----- 문 / 창문 / 촛대 / 초상화 / 계단 -----
def door(kind):
    p=Sp(1,1);p.block(0,0,32,32,hx('#4a2812'),False,.2) if kind!='sec' else p.block(0,0,32,32,hx('#3a2010'),False)
    if kind=='sec':
        for k in range(8):
            c=hx(['#7a1f33','#2f4a55','#b8934a','#4a3a20'][k%4]);p.rect(2+k*3,5+k%3,3,22-k%3,c);p.rect(2+k*3,5+k%3,1,22-k%3,mix(c,.35))
        p.rect(0,27,32,5,hx('#2a1710'));p.block(11,12,10,10,GLD,False,.3);disc(p,16,16,2,hx('#2a1710'));p.rect(15,16,2,4,hx('#2a1710'))
    else:
        p.block(3,0,26,32,hx('#6b3a1f'),True,.3)
        for y in(3,17):p.block(7,y,18,11,hx('#4a2812'),False,.2);p.rect(9,y+2,14,1,(0,0,0,70))
        for y in(4,25):p.rect(3,y,3,4,GLD)
        disc(p,23,19,2,hx('#e8c870'));p.rect(0,0,32,2,GLD)
        if kind=='lock':
            p.block(11,10,10,11,GLD,False,.3)
            for i in range(3):
                for j in range(3):p.rect(13+i*3,12+j*3,2,2,hx('#2a1710'))
            p.rect(19,10,1,1,hx('#ff3030'))
    p.im=outline(p.im);save(p.im,'door_'+{'n':'n','lock':'lock','sec':'sec'}[kind])
for k in('n','lock','sec'):door(k)
def window():
    p=Sp(1,1);p.im=Image.new('RGBA',(32,20),(0,0,0,0));p.d=ImageDraw.Draw(p.im)
    p.block(5,0,22,20,hx('#7a5a28'),False,.3);p.im.paste(vgrad(32,20,hx('#1a2a48'),.1,-.3),(0,0),Image.new('L',(32,20),0))
    for j in range(2,18):p.rect(7,j,18,1,mix(hx('#2a4a72'),.25-.5*j/18))
    disc(p,20,6,3,hx('#f0ecd0'));disc(p,21,5,2,hx('#2a4a72'));
    for x,y in((10,4),(14,9),(9,12),(22,12)):p.rect(x,y,1,1,(255,255,230,255))
    p.rect(15,2,2,16,GLD);p.rect(7,9,18,2,GLD)
    for x0,sg in((1,1),(25,1)):
        p.block(x0,0,6,19,hx('#7a1f33'),False,.2)
        for i in range(2,6,2):p.rect(x0+i,1,1,17,mix(hx('#7a1f33'),-.35))
    p.block(3,17,26,3,hx('#d9b36a'),False,.2);save(outline(p.im),'window')
window()
def portrait():
    p=Sp(1,1);p.im=Image.new('RGBA',(32,20),(0,0,0,0));p.d=ImageDraw.Draw(p.im)
    p.block(9,0,14,19,GLD,False,.3);p.rect(11,2,10,15,hx('#2a1c1c'));disc(p,16,8,3,hx('#f0c9a0'));p.rect(13,5,6,2,hx('#5a3418'));p.d.polygon([(11,17),(21,17),(19,12),(13,12)],fill=hx('#7a1f33'));p.rect(14,13,4,1,GLD)
    save(outline(p.im),'wall_portrait')
portrait()
def sconce(v):
    p=Sp(1,1);p.im=Image.new('RGBA',(32,20),(0,0,0,0));p.d=ImageDraw.Draw(p.im)
    p.rect(14,7,4,9,GLD);p.block(10,14,12,3,mix(GLD,-.1),False);p.d.arc([8,6,24,18],20,160,fill=GLD,width=2)
    for x in(10,20):p.rect(x,4,3,6,CRM)
    for x in(10,20):p.rect(x+1,1+v,1,3,FL);p.rect(x+1,v,1,1,FH)
    p.rect(15,2,2,5,CRM);p.rect(15,-0,2,3,FL) if v else p.rect(15,1,2,2,FL)
    save(outline(p.im),f'sconce_{v}')
for v in(0,1):sconce(v)
def stairs():
    p=Sp(1,1)
    for k in range(4):y=k*8;p.rect(1,y,30,5,hx('#8a5a3a'));p.rect(1,y,30,1,mix(hx('#8a5a3a'),.4));p.rect(1,y+5,30,3,hx('#4a2a18'))
    p.rect(8,0,16,32,hx('#7a1f33'))
    for k in range(4):p.rect(8,k*8,16,1,mix(hx('#7a1f33'),.3));p.rect(8,k*8+7,16,1,hx('#4a1020'));p.rect(7,k*8+6,18,1,GLD)
    p.rect(0,0,2,32,hx('#3a2010'));p.rect(30,0,2,32,hx('#3a2010'));p.rect(0,0,32,1,GLD);save(p.im,'stairs')
stairs()
print('3차 완료')
# 2P 캐릭터: 붉은 계열(드레스·리본·머리)만 푸른색으로 바꾼 변형
im=Image.open(os.path.join(OUT,'player.png')).convert('RGBA');q=im.load()
for y in range(im.height):
    for x in range(im.width):
        r,g,b,a=q[x,y]
        if a and r>b+25 and g<r*.66:q[x,y]=(b,g,r,a)
im.save(os.path.join(OUT,'player2.png'))
