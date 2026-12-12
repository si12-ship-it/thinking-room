# 가구 스프라이트 생성기: python tools/make_sprites.py  (타일당 32px, index.html에서 사용하는 가구 크기를 자동 수집)
import re,random,os
from PIL import Image,ImageDraw
S=32;HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);OUT=os.path.join(ROOT,'assets','sprites')
os.makedirs(OUT,exist_ok=True)
html=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
used={(m.group(1),int(m.group(4) or 1),int(m.group(5) or 1)) for m in re.finditer(r"\['([a-z]+)',(\d+),(\d+)(?:,(\d+),(\d+))?",html)}
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))+(255,)
def mix(c,k):return tuple(int(v+(255-v)*k) if k>0 else int(v*(1+k)) for v in c[:3])+(255,)
OL=hx('#140a06');WD=hx('#8a5430');WD2=hx('#5a3218');WD3=hx('#6b3a1f');RED=hx('#8a2234');CRM=hx('#efe6d0');GLD=hx('#d9b36a')
class Sp:
    def __init__(s,w,h):
        global LAST;LAST=s;s.im=Image.new('RGBA',(w*S,h*S),(0,0,0,0));s.d=ImageDraw.Draw(s.im);s.r=random.Random(w*7+h*3)
    def rect(s,x,y,w,h,c):
        if w>0 and h>0:s.d.rectangle([x,y,x+w-1,y+h-1],fill=c)
    def grad(s,x,y,w,h,c,k):
        for j in range(h):s.rect(x,y+j,w,1,mix(c,k*(1-2*j/max(1,h-1))))
    def block(s,x,y,w,h,c,grain=True,k=.22):
        s.rect(x,y,w,h,OL);s.grad(x+1,y+1,w-2,h-2,c,k)
        if grain:
            for _ in range(w*h//40):s.rect(s.r.randrange(x+2,max(x+3,x+w-3)),s.r.randrange(y+2,max(y+3,y+h-2)),s.r.randrange(2,7),1,mix(c,s.r.choice([-.18,.12])))
        s.rect(x+1,y+1,w-2,1,mix(c,.45));s.rect(x+1,y+1,1,h-2,mix(c,.25));s.rect(x+1,y+h-2,w-2,1,mix(c,-.35));s.rect(x+w-2,y+1,1,h-2,mix(c,-.25))
def disc(p,x,y,r,c):p.d.ellipse([x-r,y-r,x+r,y+r],fill=c)
def ell(p,a,b,c_,d,c,o=OL):p.d.ellipse([a-1,b-1,c_+1,d+1],fill=o);p.d.ellipse([a,b,c_,d],fill=c)
def bed(w,h):
    p=Sp(w,h);W,H=w*S,h*S
    p.block(2,4,W-4,H-6,WD2);p.block(0,0,W,24,WD3);p.block(5,4,W-10,15,mix(WD3,.1),True,.12)
    for x in(7,W//2+1):p.block(x,26,W//2-8,18,CRM,False,.2);p.rect(x+3,29,W//2-14,1,mix(CRM,.6));p.rect(x+3,40,W//2-14,1,mix(CRM,-.3))
    p.block(5,42,W-10,H-56,RED,False,.18);p.block(5,42,W-10,12,CRM,False,.12)
    for j in range(62,H-18,10):
        for i in range(14,W-12,10):p.d.polygon([(i,j-4),(i+4,j),(i,j+4),(i-4,j)],fill=mix(RED,.12),outline=mix(RED,-.4))
    p.block(0,H-16,W,16,WD3)
    for x in(4,W-5):disc(p,x,H-16,4,GLD);disc(p,x-1,H-17,1,mix(GLD,.6))
def sofa(w,h):
    p=Sp(w,h);W,H=w*S,h*S;C=hx('#7a2a22')
    p.block(0,1,W,17,C,False,.2)
    for i in range(12,W-12,12):p.rect(i,6,2,2,GLD);p.rect(i+6,11,2,2,GLD)
    n=max(2,w);sw=(W-22)//n
    for i in range(n):p.block(11+i*sw,16,sw,15,mix(C,.1),False,.25)
    p.block(0,8,12,H-9,mix(C,-.1),False,.2);p.block(W-12,8,12,H-9,mix(C,-.1),False,.2)
def table(w,h):
    p=Sp(w,h);W,H=w*S,h*S
    for x in(3,W-8):p.block(x,H-8,5,8,WD2,False)
    p.block(1,4,W-2,H-12,WD);p.rect(5,8,W-10,1,mix(WD,.4))
    p.block(8,H//2-8,W-16,10,CRM,False,.1);p.rect(8,H//2-8,W-16,2,RED)
    for x in range(14,W-24,22):ell(p,x,H//2-6,x+10,H//2+1,mix(CRM,.3),mix(CRM,-.3))
def desk(w,h):
    p=Sp(w,h);W,H=w*S,h*S
    p.block(1,10,W-2,H-12,WD);p.block(1,10,W-2,9,mix(WD,.15),False)
    for i in range(4,W-12,16):p.block(i,21,12,8,WD2,False);p.rect(i+5,24,3,2,GLD)
    p.block(5,3,12,9,CRM,False,.1);p.rect(7,6,8,1,mix(CRM,-.4));p.rect(7,8,6,1,mix(CRM,-.4))
    p.rect(W-10,5,5,6,hx('#222233'));p.rect(W-9,2,1,5,hx('#f0e0b0'))
def shelf(w,h):
    p=Sp(w,h);W,H=w*S,h*S;r=p.r;p.block(0,0,W,H,hx('#3a2010'));rows=max(1,H//16)
    for k in range(rows):
        y0=k*(H//rows)+2;rh=H//rows-4;p.rect(2,y0,W-4,rh,hx('#150a05'));x=3
        while x<W-6:
            bw=r.randrange(3,6);bh=r.randrange(rh-8,rh-1);c=hx(r.choice(['#7a1f33','#2f4a55','#b8934a','#4a3a20','#5a2a40','#3a5a3a','#8a4a1a']))
            p.rect(x,y0+rh-bh,bw,bh,c);p.rect(x,y0+rh-bh,1,bh,mix(c,.35));p.rect(x+bw-1,y0+rh-bh,1,bh,mix(c,-.4));p.rect(x+1,y0+rh-bh+3,bw-2,1,GLD)
            x+=bw+(0 if r.random()>.2 else 2)
        p.rect(1,y0+rh,W-2,3,WD3)
def chair(w,h):
    p=Sp(w,h);p.block(8,2,16,12,WD3)
    for x in(11,15,19):p.rect(x,4,2,8,WD2)
    p.block(7,14,18,10,hx('#a82a3a'),False,.25)
    for x in(8,21):p.block(x,24,4,7,WD2,False)
def lamp(w,h):
    p=Sp(w,h);p.block(8,28,16,3,WD2,False);p.rect(15,12,2,16,hx('#8a6a2a'))
    p.d.polygon([(8,12),(24,12),(21,2),(11,2)],fill=hx('#f0c070'),outline=OL);p.rect(12,4,8,6,hx('#ffe9a8'))
def plant(w,h):
    p=Sp(w,h);r=p.r;p.d.polygon([(9,20),(23,20),(21,31),(11,31)],fill=hx('#9a5230'),outline=OL);p.rect(9,20,14,3,hx('#b86a40'))
    for _ in range(16):
        a=r.randrange(5,26);b=r.randrange(2,14);ell(p,a-3,b,a+3,b+9,hx(r.choice(['#2f6a3a','#3a8048','#4a9a58','#25552d'])),hx('#12301a'))
def statue(w,h):
    p=Sp(w,h);p.block(7,22,18,9,hx('#8a8078'),False);ell(p,11,12,21,24,hx('#e8e0d0'),hx('#6a6258'));ell(p,12,2,20,12,hx('#f4eee0'),hx('#6a6258'))
def piano(w,h):
    p=Sp(w,h);W,H=w*S,h*S;B=hx('#16121c')
    p.block(0,2,W,24,B,False,.3);p.rect(3,6,W-6,3,hx('#3a3040'));p.block(2,26,W-4,H-34,B,False,.15);p.rect(6,28,W-12,14,CRM)
    for i in range(6,W-6,6):p.rect(i,28,1,14,mix(CRM,-.4))
    for i in range(10,W-12,6):
        if (i//6)%7 not in(2,6):p.rect(i,28,4,9,hx('#111111'))
    for x in(4,W-8):p.block(x,H-10,4,10,B,False)
def billiard(w,h):
    p=Sp(w,h);W,H=w*S,h*S;F=hx('#1f7a52')
    for x in(2,W-9):p.block(x,H-14,7,14,WD2,False)
    p.block(0,4,W,H-14,WD3);p.block(6,10,W-12,H-26,F,False,.12)
    for i in range(8,W-8,6):
        for j in range(12,H-18,6):
            if (i+j)%12==0:p.rect(i,j,1,1,mix(F,.2))
    for cx in(9,W//2,W-9):
        for cy in(13,H-19):disc(p,cx,cy,3,hx('#050505'))
    for c,x,y in(('#efe6d0',-14,-4),('#c03030',4,-8),('#e0c020',9,-3),('#2050c0',4,2),('#111111',14,-5)):disc(p,W//2+x,H//2+y,3,hx(c));p.rect(W//2+x-1,H//2+y-2,1,1,hx('#ffffff'))
def wine(w,h):
    p=Sp(w,h);W,H=w*S,h*S;p.block(0,0,W,H,hx('#3a2010'))
    for i in range(4,W-8,8):
        for j in range(4,H-8,10):p.rect(i-1,j-1,8,9,hx('#150a05'));disc(p,i+3,j+3,3,hx('#1f4a2c'));p.rect(i+2,j+1,1,2,hx('#8fd0a0'));disc(p,i+3,j+3,1,GLD)
    for j in range(13,H-6,10):p.rect(2,j+1,W-4,2,WD3)
def counter(w,h):
    p=Sp(w,h);W,H=w*S,h*S;p.block(0,10,W,22,WD3);p.block(0,5,W,7,hx('#e8e0d0'),False,.1)
    for i in range(6,W-10,22):p.block(i,15,18,14,WD,False);p.rect(i+8,20,3,3,GLD)
    ell(p,8,0,20,7,hx('#b8734a'));p.rect(W-30,2,12,4,hx('#4a6a8a'));disc(p,60,3,3,hx('#d0d0d8'))
def boiler(w,h):
    p=Sp(w,h);W,H=w*S,h*S;M=hx('#4a4a56');p.block(4,4,W-8,H-8,M,False,.35)
    for i in range(10,W-10,12):p.rect(i,6,1,H-14,mix(M,-.3))
    for x in(8,W-12):
        for y in(8,H-14):disc(p,x,y,1,mix(M,.5))
    disc(p,18,20,9,hx('#c8c0a0'));disc(p,18,20,7,hx('#e8e0c0'));p.d.line([(18,20),(22,14)],fill=hx('#c03030'))
    p.block(W-34,26,24,22,hx('#14141a'),False);p.rect(W-30,32,16,12,hx('#e0702a'));p.rect(W-28,36,12,8,hx('#ffd060'));p.block(W-14,2,8,18,hx('#2a2a30'),False)
def ward(w,h):
    p=Sp(w,h);W,H=w*S,h*S;p.block(1,0,W-2,H-2,WD3);p.block(0,0,W,6,WD2,False)
    p.block(4,10,W//2-5,H-18,hx('#7a98a8'),False,.35);p.block(W//2+1,10,W//2-5,H-18,WD,False);p.rect(8,16,2,18,hx('#d0e0e8'))
    disc(p,W//2-2,H//2,1,GLD);disc(p,W//2+3,H//2,1,GLD)
def tub(w,h):
    p=Sp(w,h);W,H=w*S,h*S;p.d.rounded_rectangle([1,4,W-2,H-3],radius=12,fill=hx('#f2eee4'),outline=OL)
    p.d.rounded_rectangle([6,12,W-7,H-9],radius=9,fill=hx('#9ab8c8'),outline=hx('#6a8898'));p.rect(10,16,12,2,hx('#cde4ee'));p.rect(W//2-3,0,6,8,GLD)
def barrel(w,h):
    p=Sp(w,h);p.d.rounded_rectangle([5,5,26,28],radius=6,fill=hx('#7a4a24'),outline=OL)
    for y in(10,22):p.rect(6,y,20,2,hx('#c9a24a'))
    p.rect(9,7,1,20,hx('#a8703a'));p.rect(22,7,1,20,hx('#4a2a12'));ell(p,8,2,24,8,hx('#9a6a38'))
def crate(w,h):
    p=Sp(w,h);p.block(3,8,26,22,hx('#8a6a3a'));p.rect(4,17,24,1,hx('#4a3418'))
    p.d.line([(5,10),(27,28)],fill=hx('#5a4220'),width=2);p.d.line([(27,10),(5,28)],fill=hx('#5a4220'),width=2)
    for x,y in((6,11),(25,11),(6,26),(25,26)):p.rect(x,y,2,2,hx('#c9c0a0'))
GEN={k:v for k,v in globals().items() if callable(v) and k in'bed sofa table desk shelf chair lamp plant statue piano billiard wine counter boiler ward tub barrel crate'.split()}
n=0
for t,w,h in sorted(used):
    if t in GEN:GEN[t](w,h);LAST.im.save(os.path.join(OUT,f'{t}_{w}x{h}.png'));n+=1
print(n,'sprites ->',OUT)

# ---------- 2차: 바닥/벽/주인공/나머지 가구 ----------
def save(im,name):im.save(os.path.join(OUT,name+'.png'))
def floor(a,v):
    im=Image.new('RGBA',(32,32),(0,0,0,0));d=ImageDraw.Draw(im);r=random.Random(a*10+v)
    K=lambda al:(0,0,0,al);L=lambda al:(255,225,170,al)
    if a==0:
        for j in range(0,32,8):
            d.rectangle([0,j,31,j+7],fill=K(r.randrange(0,30)));d.line([(0,j),(31,j)],fill=K(95));d.line([(0,j+1),(31,j+1)],fill=L(32))
            x=r.randrange(4,28);d.line([(x,j),(x,j+7)],fill=K(85))
            for _ in range(5):gx=r.randrange(0,24);gy=j+r.randrange(2,7);d.line([(gx,gy),(gx+r.randrange(3,9),gy)],fill=K(45))
    elif a==1:
        for i in(0,16):
            for j in(0,16):
                lt=((i+j)//16+v)%2;d.rectangle([i,j,i+15,j+15],fill=L(34) if lt else K(36),outline=K(85));d.line([(i+1,j+1),(i+14,j+1)],fill=L(70));d.line([(i+1,j+1),(i+1,j+14)],fill=L(40))
    elif a==2:
        for i in range(0,32,2):
            for j in range(0,32,2):
                if (i//2+j//2+v)%2==0:d.point((i,j),fill=L(45));d.point((i+1,j+1),fill=K(40))
        for _ in range(14):d.point((r.randrange(32),r.randrange(32)),fill=L(60))
    else:
        for j in(0,16):
            x=-r.randrange(0,8) if j else 0
            while x<32:
                w=r.choice([10,12,14]);d.rectangle([max(0,x),j,min(31,x+w-1),j+15],fill=L(22) if r.random()>.5 else K(28),outline=K(105));d.line([(max(0,x)+1,j+1),(min(30,x+w-2),j+1)],fill=L(45));x+=w
        if v%2:d.line([(5,20),(9,24),(8,29)],fill=K(110))
    save(im,f'floor_{a}_{v}')
for a in range(4):
    for v in range(4):floor(a,v)
def wall():
    pat=Image.new('RGBA',(32,20),(0,0,0,0));d=ImageDraw.Draw(pat)
    for i in range(0,32,8):d.rectangle([i,0,i+3,19],fill=(255,230,180,18))
    for i in(4,20):
        for j in(5,14):d.polygon([(i,j-4),(i+3,j),(i,j+4),(i-3,j)],fill=(255,215,150,48));d.point((i,j),fill=(60,20,20,90))
    sh=Image.new('RGBA',(32,20),(0,0,0,0));e=ImageDraw.Draw(sh)
    for y in range(20):e.line([(0,y),(31,y)],fill=(0,0,0,int(95*(1-y/20)**1.6)))
    save(Image.alpha_composite(pat,sh),'wall')
wall()
def player():
    im=Image.new('RGBA',(112,144),(0,0,0,0));d=ImageDraw.Draw(im)
    hr=hx('#5a3418');hl=hx('#7a4a26');sk=hx('#f0c9a0');dr=hx('#7a1f33');dl=hx('#a02a44');so=hx('#2a1810');sh=hx('#2a1a14')
    for dd in range(4):
        for F in range(4):
            ox,oy=F*28,dd*36;lf=1 if F==1 else -1 if F==3 else 0
            def R(x,y,w,h,c):d.rectangle([ox+x,oy+y,ox+x+w-1,oy+y+h-1],fill=c)
            def Pg(pts,c,o=so):d.polygon([(ox+x,oy+y) for x,y in pts],fill=c,outline=o)
            R(9,32-(2 if lf>0 else 0),4,3,sh);R(15,32-(2 if lf<0 else 0),4,3,sh)
            if dd>1:  # 옆모습
                e=dd==3;R(11,32-(2 if lf else 0),6,3,sh)
            Pg([(10,18),(18,18),(23,32),(5,32)],dr);Pg([(10,18),(14,18),(12,32),(5,32)],dl,dl);R(5,30,18,2,GLD);R(10,22,8,2,GLD)
            if dd==0:
                R(12,18,4,3,CRM);R(6,20+lf,3,8,dr);R(19,20-lf,3,8,dr);R(6,27+lf,3,2,sk);R(19,27-lf,3,2,sk)
            elif dd==1:R(6,20-lf,3,8,dr);R(19,20+lf,3,8,dr);R(6,27-lf,3,2,sk);R(19,27+lf,3,2,sk)
            else:R(12,20,5,8,dl);R(12,27+lf,5,2,sk)
            d.ellipse([ox+8,oy+2,ox+20,oy+17],fill=sk,outline=so)
            if dd==0:
                d.pieslice([ox+7,oy+1,ox+21,oy+14],180,360,fill=hr);R(8,5,3,13,hr);R(17,5,3,13,hr);R(11,5,6,3,hr);R(12,4,2,1,hl)
                R(11,10,2,3,so);R(16,10,2,3,so);R(10,13,2,1,hx('#e8a090'));R(17,13,2,1,hx('#e8a090'));R(13,14,2,1,hx('#b05a4a'))
            elif dd==1:
                d.ellipse([ox+7,oy+1,ox+21,oy+17],fill=hr);R(8,10,12,14,hr);R(12,4,2,10,hl);R(16,7,1,10,hl)
            else:
                e=dd==3;x0=8 if e else 11
                d.pieslice([ox+7,oy+1,ox+21,oy+14],180,360,fill=hr);R(8 if e else 14,5,6,18,hr);R(11 if not e else 11,5,6,3,hr)
                R(17 if e else 10,10,2,3,so);R(18 if e else 9,13,2,1,hx('#e8a090'))
            R(18,3,5,4,hx('#c03a4a'));R(19,4,2,1,hx('#e86a7a'))
    save(im,'player')
player()
def px_(p,x,y,w,h,c):p.rect(x,y,w,h,c)
def paint(idn):
    p=Sp(1,1);p.block(1,2,30,28,GLD,False,.3);p.rect(4,5,24,22,hx('#2a3a40') if idn=='paint' else hx('#3a2a2a') if idn=='family' else hx('#20283a') if idn=='crest' else hx('#6a5028'))
    if idn=='paint':
        p.d.polygon([(12,27),(20,27),(19,19),(13,19)],fill=hx('#4a6a8a'),outline=OL)
        for x,y in((8,10),(13,8),(19,9),(24,12),(10,15),(16,13),(22,16)):disc(p,x,y,2,hx('#d02a3a'));p.rect(x-1,y-1,1,1,hx('#ff8a8a'))
        for x,y in((6,18),(26,18)):p.d.polygon([(x,y-3),(x+1,y),(x+3,y),(x+1,y+1),(x,y+3),(x-1,y+1),(x-3,y),(x-1,y)],fill=hx('#efe6d0'))
    elif idn=='family':
        for i,x in enumerate((9,16,23)):
            disc(p,x,12,3,hx('#f0c9a0'));p.rect(x-3,15,7,10,hx(['#7a1f33','#2f4a55','#5a2a40'][i]));p.rect(x-3,9,7,3,hx('#5a3418'))
    elif idn=='crest':
        p.d.polygon([(8,7),(24,7),(24,18),(16,26),(8,18)],fill=hx('#7a1f33'),outline=GLD)
        def star(x,y,r):p.d.polygon([(x,y-r),(x+r*.3,y-r*.3),(x+r,y),(x+r*.3,y+r*.3),(x,y+r),(x-r*.3,y+r*.3),(x-r,y),(x-r*.3,y-r*.3)],fill=GLD)
        for x in(10,16,22):star(x,11,3)
        for i in range(9):star(10+(i%5)*3 if i<5 else 12+(i-5)*3,18+(0 if i<5 else 4),1.3)
    else:
        for y in(10,15,20):p.rect(8,y,16,1,GLD)
    save(p.im,f'paint_{idn}_1x1')
for i in('paint','family','crest','pl'):paint(i)
def clock():
    p=Sp(1,1);p.block(5,0,22,32,WD2);disc(p,16,10,8,OL);disc(p,16,10,7,CRM)
    import math
    for h in range(12):a=math.radians(h*30);p.rect(int(16+6*math.sin(a)),int(10-6*math.cos(a)),1,1,OL)
    a=math.radians(130);p.d.line([(16,10),(16+4*math.sin(a),10-4*math.cos(a))],fill=OL,width=2)
    a=math.radians(120);p.d.line([(16,10),(16+6*math.sin(a),10-6*math.cos(a))],fill=OL)
    p.block(10,20,12,10,hx('#1a1008'),False);p.rect(15,24,2,5,GLD);disc(p,16,27,2,GLD);save(p.im,'clock_1x1')
clock()
def fire(v):
    p=Sp(2,1);p.block(0,0,64,8,WD);p.block(3,7,58,25,hx('#4a3a34'));p.rect(9,12,46,20,hx('#0e0606'))
    for i in range(8,56,8):p.rect(i,8,1,4,mix(hx('#4a3a34'),-.4))
    p.rect(16,28,32,4,hx('#3a1a10'));p.rect(14,26,8,3,hx('#5a3418'));p.rect(42,26,8,3,hx('#5a3418'))
    p.d.polygon([(20,28),(24,16+v*2),(28,22),(32,10-v*2),(37,22),(41,15+v*2),(44,28)],fill=hx('#e0702a'));p.d.polygon([(26,28),(32,16),(38,28)],fill=hx('#f0c040'));p.d.polygon([(29,28),(32,22),(35,28)],fill=hx('#ffe9a0'))
    save(p.im,f'fire_2x1_{v}')
def stove(v):
    p=Sp(1,1);p.block(1,4,30,28,hx('#2a2a30'),False,.35);p.block(5,16,22,13,hx('#0c0c12'),False);p.block(7,6,8,5,hx('#5a5a64'),False);p.block(17,6,8,5,hx('#5a5a64'),False)
    p.d.polygon([(10,28),(16,19+v*2),(22,28)],fill=hx('#e0702a'));p.d.polygon([(13,28),(16,22),(19,28)],fill=hx('#ffd060'));p.rect(14,0,4,5,hx('#4a4a54'));save(p.im,f'stove_1x1_{v}')
for v in(0,1):fire(v);stove(v)
def sink():
    p=Sp(1,1);p.block(5,0,22,6,hx('#9ab8c8'),False);p.rect(15,6,2,4,GLD);p.block(4,11,24,20,hx('#f2eee4'),False,.15);p.block(8,14,16,8,hx('#b8c8d0'),False,.2);save(p.im,'sink_1x1')
def screen():
    p=Sp(1,1)
    for i in range(3):p.block(1+i*10,3,10,27,hx('#d8c8a0'),False,.2);p.d.polygon([(6+i*10,10),(8+i*10,16),(6+i*10,22),(4+i*10,16)],fill=hx('#8a4a50'))
    save(p.im,'screen_1x1')
sink();screen()
print('2차 스프라이트 완료')
