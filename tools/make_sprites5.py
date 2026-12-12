# 5차: 레퍼런스(파란 벨벳 + 짙은 갈색 조각 목재) 스타일 가구 / 고급 바닥 / 대칭 페르시안 러그 / 계단·지하 해치
# 실행: python tools/make_sprites5.py   (1~4차는 처음에 한 번만 돌리면 되고, 5차는 몇 번을 돌려도 같은 결과)
import os,re,random,math
from PIL import Image,ImageDraw,ImageEnhance
S=32
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);OUT=os.path.join(ROOT,'assets','sprites')
os.makedirs(OUT,exist_ok=True)
html=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
def hx(c,a=255):
    if len(c)==4:c='#'+''.join(ch*2 for ch in c[1:])
    return tuple(int(c[i:i+2],16) for i in(1,3,5))+(a,)
def mixc(c,k):return tuple(int(v+(255-v)*k) if k>0 else int(v*(1+k)) for v in c[:3])+(255,)
def pal(ol,d,m,l,h):return dict(ol=hx(ol),d=hx(d),m=hx(m),l=hx(l),h=hx(h))
# ---- 팔레트 (레퍼런스 시트에서 뽑은 색 + 같은 계열) ----
WD=pal('#2a170a','#55381c','#7b583a','#9a7658','#b99770')      # 조각 목재(중간)
WDD=pal('#1e1008','#3e2412','#5d3b20','#7a5333','#946a45')     # 짙은 월넛
WDL=pal('#2d1b0e','#6e4f33','#97754f','#b39070','#cdb08c')     # 밝은 오크
BL=pal('#243646','#4d6578','#7894ab','#93abc0','#b0c3d3')      # 푸른 벨벳
BL2=pal('#1c2a3d','#34496a','#4f6a94','#6a86ad','#8aa3c4')     # 짙은 남청
GR=pal('#243a2c','#46644f','#6c8d72','#86a88c','#a6c4aa')      # 세이지 그린
CR=pal('#6a5e4a','#cfc8b8','#e8e3d4','#f6f2e6','#ffffff')      # 크림
BRK=pal('#2a1410','#4a2418','#6b3524','#864632','#a35a3e')     # 벽난로 벽돌
GLD=pal('#4a3410','#9a7428','#cfa23c','#e8c25a','#fbe596')     # 황동
VAR={'':BL,'b':BL2,'g':GR}
EMB=hx('#8a6a46');INK=hx('#1c1008');GLASS=hx('#a9c4d4')
def lite(P):  # 방석용: 한 단계 밝은 같은 팔레트
    return dict(ol=P['ol'],d=P['m'],m=P['l'],l=P['h'],h=mixc(P['h'],.35))
class Cv:
    def __init__(s,w,h):s.w,s.h=w,h;s.im=Image.new('RGBA',(w,h),(0,0,0,0));s.d=ImageDraw.Draw(s.im)
    def r(s,x,y,w,h,c):
        if w>0 and h>0:s.d.rectangle([x,y,x+w-1,y+h-1],fill=c)
    def p(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h:s.im.putpixel((int(x),int(y)),c)
    def box(s,x,y,w,h,P,rd=1,hi=1):
        s.r(x,y,w,h,P['ol']);s.r(x+1,y+1,w-2,h-2,P['m'])
        if hi and w>3 and h>3:
            s.r(x+1,y+1,w-2,1,P['h']);s.r(x+1,y+2,1,h-4,P['l']);s.r(x+1,y+h-2,w-2,1,P['d']);s.r(x+w-2,y+2,1,h-4,P['d'])
        if rd:
            for cx,cy in((x,y),(x+w-1,y),(x,y+h-1),(x+w-1,y+h-1)):s.p(cx,cy,(0,0,0,0))
    def disc(s,cx,cy,r,c,o=None):
        if o:s.d.ellipse([cx-r-1,cy-r-1,cx+r+1,cy+r+1],fill=o)
        s.d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=c)
    def save(s,name):s.im.save(os.path.join(OUT,name+'.png'))
def cushion(c,x,y,w,h,kind='x'):
    c.box(x,y,w,h,CR);c.r(x+2,y+h-3,w-4,1,CR['d']);cx,cy=x+w//2,y+h//2
    if kind=='x':
        for i in(-2,-1,0,1,2):c.p(cx+i,cy+i,EMB);c.p(cx+i,cy-i,EMB)
    else:
        for i in range(-2,3):c.p(cx+i,cy-2+abs(i),EMB);c.p(cx+i,cy+2-abs(i),EMB)
        c.p(cx,cy,EMB)
def legs(c,xs,y,h,P=WD,w=3):
    for x in xs:
        c.r(x,y,w,h,P['ol']);c.r(x+1,y,w-2,h-1,P['m']);c.r(x+1,y,1,h-1,P['l'])
# ======================== 가구 ========================
def armchair(v):
    P=VAR[v];c=Cv(32,32)
    c.box(5,0,22,18,P);cushion(c,9,3,14,11,'x')
    c.box(1,10,9,19,P);c.box(22,10,9,19,P);c.r(3,11,5,1,P['h']);c.r(24,11,5,1,P['h'])
    c.box(9,17,14,11,lite(P));c.r(10,27,12,1,P['d']);legs(c,(3,26),29,3,WD);legs(c,(10,21),28,3,WD)
    return c
def sofa(v):
    P=VAR[v];W=96;c=Cv(W,32)
    c.box(3,0,W-6,19,P)
    for cx in(14,39,64):cushion(c,cx,3,18,12,'x' if cx==39 else 'd')
    c.box(0,9,11,21,P);c.box(W-11,9,11,21,P);c.r(2,10,7,1,P['h']);c.r(W-9,10,7,1,P['h'])
    for x0,w in((11,25),(36,24),(60,25)):c.box(x0,18,w,11,lite(P))
    c.r(11,28,W-22,1,P['d']);legs(c,(4,W-7),29,3,WD);legs(c,(44,50),29,2,WD)
    return c
def bench(v):
    P=VAR[v];c=Cv(64,32)
    c.box(2,7,60,15,P);c.r(4,9,56,1,P['h'])
    for x in(11,27,37,53):c.box(x,13,3,3,CR,0,0)
    c.box(4,22,56,4,WD);c.r(7,23,50,1,WD['h'])
    legs(c,(5,56),25,6,WD,4);return c
def chair(v):
    c=Cv(32,32)
    if v=='':
        c.box(7,0,18,4,WD);legs(c,(8,22),3,12,WD,3)
        for x in(12,15,18):c.r(x,4,2,10,WD['ol']);c.r(x,4,1,10,WD['l'])
        c.box(7,14,18,8,CR);
        for x in range(9,23,4):
            for y in(16,19):c.r(x,y,2,2,CR['d'])
        c.box(6,22,20,3,WD);legs(c,(7,22),24,7,WD,3)
    else:
        P=VAR[v];c.box(8,0,16,16,P);c.r(14,6,4,1,P['h'])
        for x,y in((12,5),(19,5),(12,11),(19,11)):c.p(x,y,P['d'])
        c.box(6,15,20,8,lite(P));legs(c,(7,22),22,9,WD,3)
    return c
def desk(w,v):
    P={'':WDL,'b':WDD,'g':WD}[v];W=w*S;c=Cv(W,32)
    c.box(0,8,W,5,P);c.r(2,9,W-4,1,P['h']);c.box(2,13,W-4,15,P,0)
    n=1 if w==1 else 2;dw=(W-8)//n
    for i in range(n):
        x=4+i*dw;c.box(x,15,dw-2,5,WD if P is WDD else P,0);c.box(x,21,dw-2,5,P,0)
        c.r(x+dw//2-3,17,4,1,GLD['m']);c.r(x+dw//2-3,23,4,1,GLD['m'])
    legs(c,(1,W-4),27,4,P,3)
    # 책상 위: 편지·잉크
    c.box(5,3,10,6,CR,0);c.r(7,5,6,1,CR['d']);c.r(7,7,4,1,CR['d'])
    c.r(W-10,2,4,7,INK);c.r(W-9,0,1,4,hx('#e8dcc0'))
    if w>1:c.disc(W//2+4,5,2,GLD['m'],GLD['ol'])
    return c
def dresser():
    c=Cv(64,32)
    c.box(14,0,36,14,WD);c.box(17,2,10,10,dict(ol=BL['ol'],d=BL['d'],m=hx('#b9d0de'),l=hx('#d4e4ee'),h=hx('#eef6fa')),0)
    c.box(28,1,8,12,dict(ol=BL['ol'],d=BL['d'],m=hx('#b9d0de'),l=hx('#d4e4ee'),h=hx('#eef6fa')),0);c.box(37,2,10,10,dict(ol=BL['ol'],d=BL['d'],m=hx('#b9d0de'),l=hx('#d4e4ee'),h=hx('#eef6fa')),0)
    c.box(0,13,64,5,WDL);c.box(2,18,60,11,WDL,0)
    for i in range(3):x=5+i*19;c.box(x,20,17,7,WD,0);c.r(x+7,23,3,1,GLD['m'])
    legs(c,(2,59),28,4,WDL,3)
    c.box(4,8,6,5,CR,0);c.r(5,6,4,2,hx('#e87aa0'));c.r(52,9,6,4,hx('#6aa8c8'));c.p(54,7,hx('#f4f0e0'))
    return c
def table(w,h,v):
    W,H=w*S,h*S;c=Cv(W,H);top=8
    if v=='':
        c.box(0,top-2,W,H-top-8,WD);c.box(2,H-12,W-4,5,WDD)
        legs(c,(3,W-6),H-8,8,WD,3)
        # 레이스 러너
        rh=min(14,H-top-16);rx,rw=10,W-20;ry=(top+H-14)//2-rh//2
        c.r(rx,ry,rw,rh,CR['m']);c.r(rx,ry,rw,1,CR['h']);c.r(rx,ry+rh-1,rw,1,CR['d'])
        for x in range(rx+2,rx+rw-2,4):c.p(x,ry+rh//2,CR['d']);c.p(x+1,ry+rh//2-1,CR['d'])
    else:
        P=VAR[v];c.box(1,top-3,W-2,H-top-2,P,1);c.r(3,top-2,W-6,1,P['h'])
        c.r(3,top+(H-top-8)//2,W-6,1,P['l'])   # 상판/천 늘어진 경계
        sk=H-12                                  # 천 아랫단(스캘럽)
        for x in range(2,W-2,6):c.r(x,sk,4,3,P['d']);c.p(x+1,sk+3,P['d']);c.p(x+2,sk+3,P['d'])
        for x in range(8,W-8,12):c.r(x,top+(H-top-8)//2+2,1,H//2-4,P['d'])
        legs(c,(4,W-7),H-5,5,WD,3)
        if w>=3:
            for x in range(10,W-18,24):
                for y in([top+3,top+H//2] if h>1 else [top+1]):
                    c.disc(x+8,y+4,5,CR['m'],CR['ol']);c.disc(x+8,y+4,3,CR['h'],CR['d'])
    return c
def shelf(w,h):
    W,H=w*S,h*S;c=Cv(W,H);rnd=random.Random(w*13+h*7)
    c.box(0,0,W,7,WDL);c.r(2,2,W-4,1,WDL['h']);c.box(1,6,W-2,H-6,WD,0)
    rows=max(1,(H-12)//16);ih=(H-12)//rows
    cols=[hx(x) for x in('#2f4f70','#46688a','#7a3a3a','#c0a060','#5a4632','#355a48','#a06a3a','#6a5a8a','#d8cfb8')]
    for k in range(rows):
        y0=9+k*ih;c.r(3,y0,W-6,ih-2,hx('#1c120a'))
        x=4
        while x<W-7:
            bw=rnd.choice((2,3,3,4));bh=rnd.randrange(ih-9,ih-3);col=rnd.choice(cols)
            c.r(x,y0+ih-2-bh,bw,bh,col);c.r(x,y0+ih-2-bh,1,bh,mixc(col,.3));c.r(x+bw-1,y0+ih-2-bh,1,bh,mixc(col,-.4))
            if bw>2 and rnd.random()<.6:c.r(x+1,y0+ih-2-bh+2,bw-2,1,GLD['l'])
            x+=bw
            if rnd.random()<.12:x+=2
        c.r(2,y0+ih-2,W-4,2,WD['l']);c.r(2,y0+ih-1,W-4,1,WD['d'])
    return c
def cabinet():
    W,H=64,64;c=Cv(W,H)
    c.box(0,0,W,6,WDL);c.box(2,5,W-4,34,WD,0);c.r(4,8,W-8,29,hx('#26343c'))
    c.r(5,9,W//2-6,27,GLASS);c.r(W//2+1,9,W//2-6,27,GLASS);c.r(W//2-1,8,2,30,WD['m'])
    for x in(9,20,38,49):
        c.disc(x+4,19,4,CR['m'],CR['d']);c.disc(x+4,19,2,CR['h'],CR['d'])
        c.r(x,30,9,4,CR['m']);c.r(x+1,29,7,1,CR['h'])
    c.r(5,9,2,27,hx('#d8eaf2'));c.r(W//2+1,9,2,27,hx('#d8eaf2'))
    c.box(0,38,W,5,WDL);c.box(2,43,W-4,17,WD,0)
    for x in(5,35):c.box(x,45,24,13,WDL,0);c.r(x+4,48,16,7,WD['m']);c.r(x+11,50,3,3,GLD['m'])
    legs(c,(2,W-6),60,4,WD,4);return c
def ward():
    W,H=32,64;c=Cv(W,H)
    c.box(0,0,W,7,WDL);c.box(2,6,W-4,48,WD,0)
    for x in(4,17):
        c.box(x,9,11,40,WDL,0)
        c.r(x+2,12,7,16,WD['d']);c.r(x+2,13,7,1,WD['l']);c.r(x+3,11,5,2,WD['d'])
        c.r(x+2,31,7,15,WD['d']);c.r(x+2,32,7,1,WD['l'])
    c.r(14,28,1,2,GLD['m']);c.r(17,28,1,2,GLD['m'])
    c.box(2,52,W-4,7,WDL);c.r(13,54,6,3,GLD['m']);legs(c,(2,W-5),59,4,WD,3);return c
def piano():
    W,H=96,64;c=Cv(W,H)
    c.box(0,5,W,6,WDL);c.r(2,6,W-4,1,WDL['h'])
    # 위 장식: 액자 · 촛대
    c.box(28,0,14,7,GLD,0);c.r(30,2,10,3,hx('#6a9a68'));c.r(32,3,2,1,hx('#f0c840'));c.r(37,3,2,1,hx('#e8e0d0'))
    c.box(18,1,5,5,hx('#9ab8d4') and dict(ol=BL['ol'],d=BL['d'],m=BL['l'],l=BL['h'],h=BL['h']),0);c.r(8,2,3,4,CR['m']);c.r(8,1,3,1,hx('#ffe08a'))
    c.box(68,1,8,5,GLD,0);c.r(70,2,4,3,hx('#d8b090'))
    c.box(2,10,W-4,46,WD,0)
    c.box(31,13,34,18,CR);c.r(47,13,2,18,CR['d']);c.r(34,17,11,1,EMB);c.r(34,20,11,1,EMB);c.r(51,17,11,1,EMB);c.r(51,20,11,1,EMB);c.r(30,12,36,2,INK)
    c.box(4,33,W-8,5,WDD,0)
    c.r(7,38,W-14,13,hx('#ece6d6'));c.r(7,38,W-14,1,hx('#a89e88'))
    for x in range(7,W-7,5):c.r(x,38,1,13,hx('#8a8070'))
    for i,x in enumerate(range(10,W-12,5)):
        if i%7 not in(2,6):c.r(x,38,3,8,INK)
    c.box(4,52,W-8,4,WDL,0);c.box(8,57,W-16,3,WD,0)
    legs(c,(3,W-6),56,8,WD,3);c.r(40,58,6,5,GLD['m']);c.r(50,58,6,5,GLD['m']);return c
def fire(f):
    W,H=64,32;c=Cv(W,H)
    c.box(0,0,W,6,WD);c.r(2,1,W-4,1,WD['h'])
    c.box(20,-2 if False else 0,5,5,hx('#3a2a20') and GLD,0)   # 장식
    c.box(38,0,4,4,CR,0)
    c.r(3,6,W-6,26,BRK['ol']);c.r(4,6,W-8,26,BRK['m'])
    rnd=random.Random(5)
    for y in range(7,32,4):
        c.r(4,y+3,W-8,1,BRK['d']);o=(y//4)%2*6
        for x in range(4+o,W-4,12):c.r(x,y,1,3,BRK['d'])
        for x in range(5,W-5,5):
            if rnd.random()<.4:c.r(x,y,3,1,BRK['l'])
    c.d.pieslice([13,8,50,44],180,360,fill=BRK['l'],outline=BRK['ol'])
    c.d.pieslice([17,13,46,44],180,360,fill=hx('#120807'))
    c.r(17,27,29,5,hx('#120807'))
    c.r(18,28,28,2,hx('#3a1a10'));c.r(21,27,10,3,WDD['m']);c.r(34,27,9,3,WDD['m'])
    if f==0:fl=[(23,28),(28,19),(32,24),(36,16),(40,25),(44,28)]
    else:fl=[(23,28),(27,22),(32,17),(37,23),(41,19),(44,28)]
    c.d.polygon(fl,fill=hx('#e0702a'));c.d.polygon([(27,28),(32,22 if f==0 else 21),(38,28)],fill=hx('#f4c040'));c.d.polygon([(30,28),(33,25),(35,28)],fill=hx('#ffe9a0'))
    c.r(3,30,W-6,2,hx('#5a5048'));return c
def clock():
    c=Cv(32,32)
    c.box(9,0,14,13,WD);c.disc(16,6,5,CR['m'],WD['ol']);c.d.line([(16,6),(16,3)],fill=INK);c.d.line([(16,6),(19,7)],fill=INK)
    c.box(11,12,10,15,WDD);c.r(13,14,6,11,hx('#1c120a'));c.r(15,15,2,7,GLD['l']);c.disc(16,23,2,GLD['m'],GLD['ol'])
    c.box(8,26,16,5,WD);return c
def lamp():
    c=Cv(32,32)
    c.d.polygon([(8,12),(24,12),(21,3),(11,3)],fill=BL['m'],outline=BL['ol'])
    for x in(12,16,20):c.r(x,4,1,7,BL['l'])
    c.r(10,12,12,2,GLD['m']);c.r(10,12,12,1,GLD['h'])
    for x in range(9,24,3):c.r(x,14,1,3,GLD['l'])
    c.r(15,14,2,12,GLD['m']);c.r(15,14,1,12,GLD['h'])
    c.box(10,26,12,4,WDD);c.r(12,25,8,1,GLD['m']);return c
def plant():
    c=Cv(32,32);G=[hx('#2f6a3a'),hx('#3e8a48'),hx('#58a85c'),hx('#245030')]
    c.d.polygon([(9,21),(23,21),(21,31),(11,31)],fill=hx('#a85a34'),outline=hx('#3a1c10'));c.r(8,19,16,3,hx('#c8703c'));c.r(8,19,16,1,hx('#e09258'))
    c.r(15,10,2,10,G[0]);c.d.polygon([(16,16),(8,12),(11,18)],fill=G[1],outline=G[3]);c.d.polygon([(16,15),(24,10),(21,17)],fill=G[2],outline=G[3])
    for cx,cy,r in((16,7,6),):
        for a in range(0,360,30):
            x=cx+math.cos(math.radians(a))*(r-1);y=cy+math.sin(math.radians(a))*(r-1);c.disc(int(x),int(y),2,hx('#f4b81c'),hx('#9a5a10'))
        c.disc(cx,cy,3,hx('#6a3a18'),hx('#2a1408'));c.p(cx-1,cy-1,hx('#a06a30'));c.p(cx+1,cy+1,hx('#2a1408'))
    return c
def statue():
    c=Cv(32,32)
    c.box(7,23,18,8,dict(ol=hx('#4a443c'),d=hx('#8a847a'),m=hx('#b8b2a6'),l=hx('#d0cabe'),h=hx('#e8e2d6')))
    c.d.polygon([(11,23),(21,23),(20,13),(12,13)],fill=hx('#ece6da'),outline=hx('#6a645a'));c.disc(16,8,5,hx('#f4efe4'),hx('#6a645a'))
    c.r(13,7,1,1,hx('#8a847a'));c.r(18,7,1,1,hx('#8a847a'));c.r(13,15,6,1,hx('#cfc8bc'));return c
def trunk():
    c=Cv(32,32)
    c.box(2,6,28,8,dict(ol=WD['ol'],d=WD['m'],m=WD['l'],l=WD['h'],h=mixc(WD['h'],.2)));c.box(2,13,28,17,WD)
    for x in(6,24):c.r(x,6,3,24,GLD['d']);c.r(x,6,1,24,GLD['m'])
    c.r(2,16,28,2,GLD['d']);c.r(2,16,28,1,GLD['m']);c.box(13,13,6,7,GLD);c.r(15,16,2,2,INK)
    for x,y in((3,28),(27,28),(3,7),(27,7)):c.p(x,y,GLD['h'])
    return c
def flowers():
    c=Cv(32,32)
    c.d.polygon([(11,24),(21,24),(23,15),(9,15)],fill=hx('#9ac0d0'),outline=BL['ol']);c.r(10,15,12,2,hx('#cfe4ee'));c.r(12,20,8,1,hx('#7aa0b4'))
    c.r(16,10,1,6,hx('#3a8048'));c.r(12,12,1,4,hx('#3a8048'));c.r(20,11,1,5,hx('#3a8048'))
    for x,y,col,r in((16,8,'#f4b81c',4),(11,10,'#f0a0b8',3),(21,9,'#f4f0e4',3),(14,5,'#a898d8',3),(19,5,'#e86a5a',3)):
        c.disc(x,y,r,hx(col),mixc(hx(col),-.5));c.p(x-1,y-1,mixc(hx(col),.5))
    c.disc(16,8,2,hx('#6a3a18'));return c
def candle():
    c=Cv(32,32)
    c.r(15,16,2,10,GLD['m']);c.box(9,26,14,4,GLD);c.d.arc([6,14,26,24],20,160,fill=GLD['m'],width=2)
    for x,y in((8,8),(22,8),(15,4)):
        c.r(x,y+3,3,9,CR['m']);c.r(x,y+3,1,9,CR['h']);c.r(x+1,y,1,3,hx('#ffd060'));c.p(x+1,y-1,hx('#ff9a30'))
    c.r(8,17,3,1,GLD['m']);c.r(22,17,3,1,GLD['m']);return c
def tea():
    c=Cv(32,32)
    c.box(3,23,26,4,WD);c.d.polygon([(6,22),(20,22),(18,13),(8,13)],fill=CR['m'],outline=CR['ol']);c.r(8,17,10,2,hx('#8aa8c8'))
    c.r(12,10,3,3,CR['m']);c.r(19,15,5,2,CR['m']);c.d.ellipse([21,17,29,23],fill=CR['m'],outline=CR['ol']);c.r(23,18,4,2,hx('#8a5a30'));return c
def fruit():
    c=Cv(32,32)
    c.d.polygon([(6,18),(26,18),(22,28),(10,28)],fill=hx('#a87a48'),outline=WD['ol']);c.r(8,21,16,1,WD['h'])
    for x,y,col in((11,14,'#d0383a'),(17,12,'#e88a2a'),(22,15,'#78b848'),(14,17,'#e8c840')):c.disc(x,y,4,hx(col),mixc(hx(col),-.55));c.p(x-1,y-2,hx('#ffffff'))
    return c
def books():
    c=Cv(32,32)
    for i,(col,y,w) in enumerate((('#7a3a3a',21,22),('#355a8a',14,20),('#c8a860',7,18))):
        x=5+i*2;c.box(x,y,w,7,dict(ol=mixc(hx(col),-.7),d=mixc(hx(col),-.3),m=hx(col),l=mixc(hx(col),.25),h=mixc(hx(col),.45)),0);c.r(x+2,y+3,w-4,1,GLD['l'])
    return c
def chand():
    W=64;c=Cv(W,64)
    c.r(31,0,2,12,GLD['m']);c.d.arc([8,8,56,36],0,180,fill=GLD['ol'],width=5);c.d.arc([9,9,55,35],0,180,fill=GLD['m'],width=3)
    c.box(22,10,20,5,GLD)
    for x in(10,22,40,52):c.r(x,15,3,9,CR['m']);c.r(x,11,3,4,hx('#ffd060'));c.r(x+1,9,1,2,hx('#ff9a30'))
    for x in(6,16,26,36,46,56):c.r(x,30,2,5+x%5,hx('#cfeaff'));c.r(x,29,2,1,hx('#fff'))
    return c
def harp():
    c=Cv(32,64)
    c.box(4,54,24,8,WD);c.box(19,8,7,48,GLD);c.d.arc([2,2,28,36],180,300,fill=GLD['ol'],width=5);c.d.arc([3,3,27,35],180,300,fill=GLD['m'],width=3);c.box(4,3,22,5,GLD)
    for i in range(8):x=7+i*2;c.r(x,10+i*2,1,40-i*3,hx('#fff4d0'))
    return c
def globe():
    c=Cv(32,32)
    c.box(10,26,12,4,WDD);c.r(15,18,2,9,GLD['m']);c.d.arc([5,2,27,24],200,340,fill=GLD['m'],width=2)
    c.disc(16,12,9,hx('#cdb88a'),WD['ol']);c.disc(16,12,7,hx('#7a9ab0'))
    for pts in(((10,7),(15,6),(14,11),(10,12)),((17,12),(22,10),(22,16),(18,18))):c.d.polygon(pts,fill=hx('#9a8a58'))
    c.r(12,8,2,1,hx('#d8eaf0'));return c
def telescope():
    c=Cv(32,32)
    for a,b in(((16,18),(8,31)),((16,18),(24,31)),((16,18),(16,31))):c.d.line([a,b],fill=WDD['m'],width=3)
    c.d.polygon([(6,18),(10,12),(27,2),(29,7)],fill=GLD['m'],outline=GLD['ol']);c.d.polygon([(23,3),(27,2),(29,7),(25,8)],fill=BL2['m'],outline=BL2['ol']);c.r(9,13,3,2,GLD['h']);return c
def easel():
    c=Cv(32,32)
    c.d.line([(8,31),(14,6)],fill=WDD['m'],width=3);c.d.line([(24,31),(18,6)],fill=WDD['m'],width=3);c.d.line([(16,12),(16,31)],fill=WD['m'],width=2)
    c.box(5,6,22,17,GLD,0);c.r(7,8,18,13,hx('#8ab8c8'));c.d.polygon([(7,21),(14,13),(20,21)],fill=hx('#4a8a5a'));c.d.polygon([(14,21),(21,15),(25,21)],fill=hx('#6aa860'));c.disc(21,11,3,hx('#f4c84a'));c.r(5,26,22,2,WD['m']);return c
FURN={'armchair_1x1':lambda v:armchair(v),'sofa_3x1':lambda v:sofa(v),'bench_2x1':lambda v:bench(v),'chair_1x1':lambda v:chair(v)}
def gen_furniture():
    for v in('','b','g'):
        sfx='_'+v if v else ''
        armchair(v).save('armchair_1x1'+sfx);sofa(v).save('sofa_3x1'+sfx);bench(v).save('bench_2x1'+sfx);chair(v).save('chair_1x1'+sfx)
        desk(1,v).save('desk_1x1'+sfx);desk(2,v).save('desk_2x1'+sfx)
    for fn in os.listdir(OUT):
        if fn.startswith('table_'):os.remove(os.path.join(OUT,fn))
    for w,h in sorted({(int(a),int(b)) for a,b in re.findall(r"\['table',\d+,\d+,(\d+),(\d+)",html)}):
        for v in('','b','g'):table(w,h,v).save(f'table_{w}x{h}'+('_'+v if v else ''))
    for m0 in sorted({(int(a),int(b)) for a,b in re.findall(r"\['shelf',\d+,\d+,(\d+),(\d+)",html)}):shelf(*m0).save(f'shelf_{m0[0]}x{m0[1]}')
    cabinet().save('cabinet_2x2');ward().save('ward_1x2');piano().save('piano_3x2');dresser().save('dresser_2x1')
    fire(0).save('fire_2x1_0');fire(1).save('fire_2x1_1');clock().save('clock_1x1');lamp().save('lamp_1x1');plant().save('plant_1x1')
    statue().save('statue_1x1');trunk().save('trunk_1x1');flowers().save('flowers_1x1');candle().save('candle_1x1');tea().save('tea_1x1')
    fruit().save('fruit_1x1');books().save('books_1x1');chand().save('chand_2x2');harp().save('harp_1x2');globe().save('globe_1x1')
    telescope().save('telescope_1x1');easel().save('easel_1x1')
def bed(v):
    P=VAR[v];W,H=64,96;c=Cv(W,H)
    # 머리판(조각) + 기둥
    c.box(5,5,54,30,WD,0);c.box(8,8,48,24,WDD,0)
    c.d.arc([12,10,52,50],180,360,fill=WD['l']);c.r(14,16,36,1,WD['l']);c.r(14,28,36,1,WD['d'])
    for x in range(14,50,6):c.disc(x+1,23,2,WD['m'],WD['d'])
    c.disc(32,16,4,WD['l'],WD['ol']);c.disc(32,16,2,WD['m'])
    for x in(0,57):
        c.box(x,3,7,92,WD,0);c.r(x+2,8,3,80,WD['l']);c.disc(x+3,2,3,GLD['m'],GLD['ol']);c.r(x+1,20,5,2,WD['d'])
    # 베개 + 시트
    c.box(8,33,47,12,CR,0)
    c.box(10,31,21,13,CR);c.box(33,31,21,13,CR);c.r(12,34,17,1,CR['h']);c.r(35,34,17,1,CR['h'])
    # 퀼트 이불
    c.box(8,44,48,34,P,0);c.r(8,44,48,6,CR['m']);c.r(8,50,48,1,CR['d'])
    for j in range(52,76,8):
        c.r(9,j,46,1,P['d'])
        for i in range(10,54,8):c.r(i,j+1,1,7,P['d']);c.r(i+1,j+1,6,1,P['h'])
    # 발판(조각)
    c.box(6,78,52,15,WD,0);c.r(9,81,46,9,WDD['m']);c.d.arc([14,78,50,100],180,360,fill=WD['l'])
    c.disc(32,85,3,WD['l'],WD['ol']);c.disc(32,85,1,GLD['m'])
    for x in(0,57):c.box(x,60,7,35,WD,0);c.r(x+2,64,3,26,WD['l']);c.box(x,92,7,4,WDD,0)
    return c
def gen_beds():
    for v in('','b','g'):bed(v).save('bed_2x3'+('_'+v if v else ''))
# ======================== 바닥 ========================
def jitter(col,rnd,a=.07):
    k=rnd.uniform(-a,a);return mixc(col,k)
def tile_wood(base,v):
    c=Cv(32,32);B=hx(base);rnd=random.Random(v*91+int(base[1:],16)%997)
    for by in range(2):
        for bx in range(2):
            horiz=(bx+by)%2==0
            for k in range(4):
                col=jitter(B,rnd,.09)
                x,y=(bx*16,by*16+k*4) if horiz else (bx*16+k*4,by*16)
                w,h=(16,4) if horiz else (4,16)
                c.r(x,y,w,h,col)
                c.r(x,y,w,1,mixc(col,.20)) if horiz else c.r(x,y,1,h,mixc(col,.20))
                c.r(x,y+h-1,w,1,mixc(col,-.45)) if horiz else c.r(x+w-1,y,1,h,mixc(col,-.45))
                if horiz:c.r(x+w-1,y,1,h,mixc(col,-.35))
                else:c.r(x,y+h-1,w,1,mixc(col,-.35))
                for _ in range(2):
                    if horiz:gx=x+rnd.randrange(1,10);c.r(gx,y+rnd.randrange(1,3),rnd.randrange(3,7),1,mixc(col,-.16))
                    else:gy=y+rnd.randrange(1,10);c.r(x+rnd.randrange(1,3),gy,1,rnd.randrange(3,7),mixc(col,-.16))
    return c
def tile_marble(base,v,gold=False):
    c=Cv(32,32);B=hx(base);D=mixc((int(B[0]*.38),int(B[1]*.38),int(B[2]*.42),255),0);rnd=random.Random(v*17+3)
    tp=v%2
    for cy in range(2):
        for cx in range(2):
            light=(cx+cy+tp)%2==0;col=B if light else D;x,y=cx*16,cy*16
            c.r(x,y,16,16,col)
            for _ in range(3):  # 대리석 결
                px0=x+rnd.randrange(1,14);py0=y+rnd.randrange(1,14);L=rnd.randrange(3,8)
                for t in range(L):c.p(px0+t,py0+(t//2)*(1 if rnd.random()<.8 else 0),mixc(col,-.08 if light else .08))
            for _ in range(3):c.p(x+rnd.randrange(1,15),y+rnd.randrange(1,15),mixc(col,.07 if light else .05))
            c.r(x,y,16,1,mixc(col,-.35));c.r(x,y,1,16,mixc(col,-.35))   # 줄눈
            c.r(x+1,y+1,14,1,mixc(col,.30 if light else .14));c.r(x+1,y+1,1,14,mixc(col,.18 if light else .08))
            if gold and not light:c.r(x+7,y+7,2,2,GLD['m']);c.p(x+7,y+7,GLD['h'])
    return c
def tile_carpet(base,v):
    c=Cv(32,32);B=hx(base);rnd=random.Random(v*5+11);c.r(0,0,32,32,B)
    L=mixc(B,.10);Dk=mixc(B,-.14)
    for y in range(32):
        for x in range(32):
            if (x+y)%16==0 or (x-y)%16==0:c.p(x,y,Dk)
            elif (x+y)%16==1 or (x-y)%16==1:c.p(x,y,mixc(B,.06))
    for ox in(0,16):
        for oy in(0,16):c.p(ox+8,oy+8,mixc(B,.30));c.p(ox+7,oy+8,L);c.p(ox+9,oy+8,L);c.p(ox+8,oy+7,L);c.p(ox+8,oy+9,L)
    for _ in range(46):c.p(rnd.randrange(32),rnd.randrange(32),mixc(B,rnd.choice((-.08,.07))))
    return c
def tile_stone(base,v):
    c=Cv(32,32);B=hx(base);rnd=random.Random(v*7+int(base[1:],16)%311)
    for r_ in range(4):
        off=(r_%2)*8
        for k in range(-1,3):
            x=k*16+off;y=r_*8;col=jitter(B,rnd,.08)
            x0=max(0,x);x1=min(32,x+16)
            if x1<=x0:continue
            c.r(x0,y,x1-x0,8,col)
            c.r(x0,y,x1-x0,1,mixc(col,-.40));c.r(x0,y+1,x1-x0,1,mixc(col,.22))
            if x>=0:c.r(x,y,1,8,mixc(col,-.40));c.r(x+1,y+1,1,7,mixc(col,.14))
            if x+16<=32 and x>=0:pass
            for _ in range(3):c.p(rnd.randrange(x0+1,max(x0+2,x1-1)),y+rnd.randrange(2,7),mixc(col,rnd.choice((-.13,.10))))
    if v%3==0:c.d.line([(6,10),(9,13),(8,17)],fill=mixc(B,-.45))
    return c
def gen_floors():
    for fn in os.listdir(OUT):
        if re.match(r'floor_\d_\d\.png$',fn) or re.match(r'floor_\d_[0-9a-f]{6}_\d\.png$',fn):os.remove(os.path.join(OUT,fn))
    combos=sorted({(int(a),b.lower()) for a,b in re.findall(r"',(\d),'(#[0-9a-fA-F]{6})','#[0-9a-fA-F]{6}'\]",html)})
    fns={0:tile_wood,1:tile_marble,2:tile_carpet,3:tile_stone,4:lambda b,v:tile_marble(b,v,True)}
    for st,col in combos:
        for v in range(4):fns[st](col,v).im.save(os.path.join(OUT,f'floor_{st}_{col[1:]}_{v}.png'))
    return len(combos)
# ======================== 러그 (좌우·상하 대칭) ========================
RUGP=[('#7a1f33','#2c1018','#d9b36a','#c46a7a'),('#24406e','#101c34','#d9b36a','#7aa0d4'),('#2f5a3a','#122818','#d9b36a','#8cc096'),('#1f4a4e','#0c2022','#d9b36a','#7ab0b4')]
def rug(w,h,pi):
    W,H=w*S,h*S;F,Bd,G,A=[hx(x) for x in RUGP[pi]]
    c=Cv(W,H);d=c.d
    Q=Image.new('RGBA',(W//2,H//2),(0,0,0,0));q=ImageDraw.Draw(Q);qw,qh=W//2,H//2
    def R(x,y,ww,hh,col):q.rectangle([x,y,x+ww-1,y+hh-1],fill=col)
    R(0,0,qw,qh,Bd)                                  # 바깥 테두리
    R(1,1,qw-1,qh-1,G);R(2,2,qw-2,qh-2,Bd)           # 금색 가는선
    R(4,4,qw-4,qh-4,mixc(F,-.12))                    # 넓은 띠
    R(6,6,qw-6,qh-6,F)
    # 띠 안쪽 무늬: 작은 마름모를 4px 간격
    bw=10
    for x in range(8,qw,8):
        for (yy) in (7,):
            q.polygon([(x,yy+2),(x+2,yy),(x+4,yy+2),(x+2,yy+4)],fill=G)
    for y in range(8,qh,8):
        q.polygon([(7,y+2),(9,y),(11,y+2),(9,y+4)],fill=G)
    R(bw+6,bw+6,qw-bw-6,qh-bw-6,Bd);R(bw+7,bw+7,qw-bw-7,qh-bw-7,G);R(bw+8,bw+8,qw-bw-8,qh-bw-8,mixc(F,-.30))
    fx=bw+10                                         # 필드 시작
    R(fx,fx,qw-fx,qh-fx,mixc(F,-.30))
    # 필드 격자 무늬(중심 기준 대칭)
    for x in range(qw-4,fx,-8):
        for y in range(qh-4,fx,-8):
            q.point((x,y),fill=A)
            if ((qw-x)//8+(qh-y)//8)%2==0:q.point((x-1,y),fill=A);q.point((x+1,y),fill=A);q.point((x,y-1),fill=A);q.point((x,y+1),fill=A)
    # 모서리 장식
    cx0,cy0=fx+3,fx+3
    q.polygon([(cx0,cy0+5),(cx0+5,cy0),(cx0+10,cy0+5),(cx0+5,cy0+10)],fill=G)
    q.polygon([(cx0+3,cy0+5),(cx0+5,cy0+3),(cx0+7,cy0+5),(cx0+5,cy0+7)],fill=Bd)
    # 중앙 메달리온(중심은 사분면의 오른쪽-아래 모서리)
    if w>=3 and h>=3:
        mw=min(qw,qh)-fx-6
        mw=min(mw,34)
        for k,col in enumerate((G,Bd,A,F,Bd,G)):
            r_=mw-k*5
            if r_>2:q.polygon([(qw-r_*1.5,qh),(qw,qh-r_),(qw,qh),(qw-r_*1.5,qh)],fill=col) if False else q.pieslice([qw-r_*2,qh-r_*2,qw+r_*2,qh+r_*2],180,270,fill=col)
    else:
        for x in range(qw-8,fx+4,-16):
            q.polygon([(x,qh-5),(x+5,qh),(x,qh),(x-5,qh)],fill=G) if False else None
        # 러너: 길이 방향 마름모 이어 붙이기
        if w>=h:
            for x in range(qw,fx+4,-16):
                q.polygon([(x-8,qh),(x,qh-8),(x+8,qh)],fill=G);q.polygon([(x-5,qh),(x,qh-5),(x+5,qh)],fill=Bd);q.polygon([(x-2,qh),(x,qh-2),(x+2,qh)],fill=A)
        else:
            for y in range(qh,fx+4,-16):
                q.polygon([(qw,y-8),(qw-8,y),(qw,y+8)],fill=G);q.polygon([(qw,y-5),(qw-5,y),(qw,y+5)],fill=Bd);q.polygon([(qw,y-2),(qw-2,y),(qw,y+2)],fill=A)
    full=Image.new('RGBA',(W,H),(0,0,0,0))
    full.paste(Q,(0,0));full.paste(Q.transpose(Image.FLIP_LEFT_RIGHT),(qw,0))
    bot=Image.new('RGBA',(W,qh),(0,0,0,0));bot.paste(Q.transpose(Image.FLIP_TOP_BOTTOM),(0,0));bot.paste(Q.transpose(Image.ROTATE_180),(qw,0))
    full.paste(bot,(0,qh))
    # 짧은 쪽 술(프린지)
    fr=ImageDraw.Draw(full);side=(W<=H)
    ends=[(0,0,W,0),(0,H-1,W,H-1)] if not side else [(0,0,0,H),(W-1,0,W-1,H)]
    return full
def gen_rugs():
    sizes=sorted({(int(a),int(b)) for a,b in re.findall(r"\['rug',\d+,\d+,(\d+),(\d+)",html)})
    for fn in os.listdir(OUT):
        if fn.startswith('rug_'):os.remove(os.path.join(OUT,fn))
    for w,h in sizes:
        for pi in range(4):rug(w,h,pi).save(os.path.join(OUT,f'rug_{w}x{h}_{pi}.png'))
    return len(sizes)
# ======================== 계단 · 지하 해치 ========================
def stairs(up):
    W,H=64,96;c=Cv(W,H)
    sx0,sw=9,46
    if up:
        c.box(sx0,0,sw,14,hx('#d8c8a0') and dict(ol=WD['ol'],d=hx('#8a7a5a'),m=hx('#b8a678'),l=hx('#d0c090'),h=hx('#e8dcb0')),0)      # 위층 바닥
        for k in range(7,-1,-1):
            yt=14+k*10 if False else 84-k*10
            c.r(sx0,yt+5,sw,6,WDD['d']);c.r(sx0,yt+5,sw,1,WDD['ol'])        # 챌판
            c.r(sx0,yt,sw,5,WD['l']);c.r(sx0,yt,sw,1,WD['h'])               # 디딤판
            c.r(sx0+12,yt,22,11,hx('#7a1f33'));c.r(sx0+12,yt,22,1,hx('#a8404f'));c.r(sx0+12,yt+5,22,6,hx('#4a1020'))   # 카펫 러너
            c.r(sx0+10,yt,2,11,GLD['m']);c.r(sx0+34,yt,2,11,GLD['m'])      # 황동 봉
    else:
        c.box(sx0,8,sw,84,hx('#140c0c') and dict(ol=WD['ol'],d=hx('#140c0c'),m=hx('#140c0c'),l=hx('#140c0c'),h=hx('#140c0c')),0)
        for k in range(7):
            yt=82-k*10;w=sw-k*5;x0=sx0+sw//2-w//2;sh=max(.25,1-k*.11)
            col=tuple(int(v*sh) for v in(176,140,104))+(255,)
            c.r(x0,yt,w,9,col);c.r(x0,yt,w,1,tuple(min(255,int(v*max(.4,sh)+25)) for v in(214,184,140))+(255,));c.r(x0,yt+9,w,1,(16,8,6,255))
            if w>22:cw=w//2;c.r(sx0+sw//2-cw//2,yt,cw,9,tuple(int(v*sh) for v in(122,31,51))+(255,))
        c.d.polygon([(sx0,8),(sx0+9,14),(sx0+9,86),(sx0,92)],fill=hx('#3a2616'));c.d.polygon([(sx0+sw,8),(sx0+sw-9,14),(sx0+sw-9,86),(sx0+sw,92)],fill=hx('#2c1c10'))
    # 난간 + 기둥(뉴얼) + 발루스터
    top=10 if up else 6
    for x0 in(0,W-9):
        c.box(x0,top,9,H-top,WD,0);c.r(x0+3,top+2,3,H-top-6,WD['l']);c.r(x0+3,top+2,1,H-top-6,WD['h'])
        for y in range(top+6,H-14,7):c.r(x0+2,y,5,3,WDD['m']);c.r(x0+2,y,5,1,WD['h'])
        c.box(x0,H-18,9,16,WDD,0);c.disc(x0+4,H-22,4,GLD['m'],GLD['ol']);c.p(x0+3,H-24,GLD['h'])
    if not up:
        c.box(0,0,W,8,WD,0);c.r(0,0,W,1,WD['h']);c.r(0,5,W,1,WD['d'])
        for x in range(10,54,6):c.r(x,2,3,5,WD['l'])
    return c
def hatch(opened):
    c=Cv(64,64)
    c.box(0,0,64,64,WDD,0);c.r(3,3,58,58,hx('#0a0606'))
    if opened:
        for k in range(6):
            y=6+k*9;w=52-k*3;x0=32-w//2;sh=1-k*.12
            c.r(x0,y,w,8,tuple(int(v*sh) for v in(150,112,76))+(255,));c.r(x0,y,w,1,tuple(int(v*sh)+20 for v in(190,150,110))+(255,));c.r(x0,y+8,w,1,(14,8,6,255))
        c.r(3,3,5,58,hx('#1c120a'));c.r(56,3,5,58,hx('#1c120a'))
    else:
        for y in(8,24,40):
            c.box(3,y,58,13,WD,0)
            for x in(8,28,48):c.r(x,y+3,2,2,hx('#1c1c20'))
            c.r(5,y+2,54,1,WD['l'])
        c.d.line([(6,10),(58,52)],fill=WDD['ol'],width=5);c.d.line([(6,10),(58,52)],fill=WDD['m'],width=3)
        c.d.line([(58,10),(6,52)],fill=WDD['ol'],width=5);c.d.line([(58,10),(6,52)],fill=WDD['m'],width=3)
        c.r(2,0,60,2,WD['l'])
    c.r(0,0,64,2,WD['m']);c.r(0,62,64,2,WDD['d']);return c
def gen_stairs():
    stairs(True).save('stair_up_2x3');stairs(False).save('stair_dn_2x3');hatch(False).save('hatch_shut_2x2');hatch(True).save('hatch_open_2x2')
# ======================== 나머지 소품은 톤만 정리 ========================
MINE=set()
def mute_rest():
    marker=os.path.join(OUT,'.v5');mt=os.path.getmtime(marker) if os.path.exists(marker) else 0
    skip=('floor_','wall','player','rug_','hatch_','art_','door_','sconce','window','paint_','stair')
    for fn in sorted(os.listdir(OUT)):
        if not fn.endswith('.png') or fn.startswith(skip) or fn in MINE:continue
        fp=os.path.join(OUT,fn)
        if os.path.getmtime(fp)<=mt:continue
        im=Image.open(fp).convert('RGBA');a=im.split()[3];rgb=im.convert('RGB')
        rgb=ImageEnhance.Color(rgb).enhance(.82);rgb=ImageEnhance.Brightness(rgb).enhance(.94)
        o=rgb.convert('RGBA');o.putalpha(a);o.save(fp)
if __name__=='__main__':
    before={fn for fn in os.listdir(OUT)}
    gen_furniture();gen_beds();gen_stairs()
    nf=gen_floors();nr=gen_rugs()
    MINE.update(fn for fn in os.listdir(OUT) if fn not in before or fn.startswith(('armchair','sofa','bench','chair','desk','table','shelf','cabinet','ward','piano','dresser','fire','clock','lamp','plant','statue','trunk','flowers','candle','tea','fruit','books','chand','harp','globe','telescope','easel','bed_')))
    mute_rest()
    open(os.path.join(OUT,'.v5'),'w').write('v5')
    print('5차 완료: 가구·침대·계단·해치, 바닥',nf,'종, 러그',nr,'종')
