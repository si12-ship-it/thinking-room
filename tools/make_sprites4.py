# 4차: 밝고 활기찬 팔레트 + 가구 변형/신규 가구/데코 + 벽 장식(그림 15종) + 입체 계단 + 낮 창문
# 실행: python tools/make_sprites3.py  후  python tools/make_sprites4.py   (또는 이 파일만 실행: 1·2·3차를 자동 import)
import make_sprites3 as m3
from make_sprites3 import *
from PIL import Image,ImageDraw,ImageEnhance
import os,math,random
def rd(n):return Image.open(os.path.join(OUT,n)).convert('RGBA')
# ---- 0) 기존 가구/소품 전체를 더 선명하고 밝게 ----
for fn in sorted(os.listdir(OUT)):
    if not fn.endswith('.png') or fn.startswith(('floor_','wall','player')):continue
    im=rd(fn);a=im.split()[3];rgb=im.convert('RGB')
    rgb=ImageEnhance.Color(rgb).enhance(1.28);rgb=ImageEnhance.Brightness(rgb).enhance(1.12);rgb=ImageEnhance.Contrast(rgb).enhance(1.05)
    out=rgb.convert('RGBA');out.putalpha(a);out.save(os.path.join(OUT,fn))
# ---- 1) 색 변형(붉은 부분만 파랑/초록) ----
def recolor(name,v):
    im=rd(name+'.png');q=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=q[x,y]
            if a and r>=85 and r>b+45 and g<r*.5:q[x,y]=(b,g,r,a) if v=='b' else (g,r,b,a) if v=='g' else (r,b,g,a)
    im.save(os.path.join(OUT,f'{name}_{v}.png'))
for fn in sorted(os.listdir(OUT)):
    if fn.endswith('.png') and fn.startswith(('bed_','sofa_','chair_','table_','desk_')) and fn.count('_')==1:
        for v in('b','g'):recolor(fn[:-4],v)
# ---- 2) 신규 가구 ----
WDL=hx('#c68a52');WDM=hx('#a06a38');WDD=hx('#6e4222');BRS=hx('#e8c050');
def sv(p,name):save(outline(p.im),name)
def dresser():
    p=Sp(2,1);W=64;p.block(2,12,W-4,19,WDL,True,.2);p.block(0,9,W,5,mix(WDL,.2),False)
    for i in range(3):x=5+i*19;p.block(x,16,17,12,WDM,False,.15);p.rect(x+7,21,3,3,BRS)
    p.block(17,0,30,10,hx('#7fc8e8'),False,.3);p.d.rectangle([17,0,46,9],outline=BRS);p.rect(21,2,8,1,hx('#e8f8ff'));p.rect(5,4,6,5,hx('#e86a9a'));p.rect(7,1,2,4,hx('#f8c8d8'));p.rect(52,3,5,6,hx('#6ac8a0'));sv(p,'dresser_2x1')
def harp():
    p=Sp(1,2);p.block(4,52,24,10,WDM,False);p.block(18,8,6,48,BRS,False,.3);p.d.arc([2,2,26,34],180,300,fill=OL,width=5);p.d.arc([3,3,25,33],180,300,fill=BRS,width=3);p.block(4,3,22,5,BRS,False,.3)
    for i in range(8):x=7+i*2;p.rect(x,10+i*2,1,40-i*3,hx('#fff4d0'))
    sv(p,'harp_1x2')
def globe():
    p=Sp(1,1);p.block(10,26,12,4,WDD,False);p.rect(15,18,2,9,BRS);p.d.arc([5,2,27,24],200,340,fill=BRS,width=2);disc(p,16,12,9,OL);disc(p,16,12,8,hx('#4aa8e8'))
    for pts in(((10,7),(15,6),(14,11),(10,12)),((17,12),(22,10),(22,16),(18,18))):p.d.polygon(pts,fill=hx('#5ac078'))
    p.rect(12,8,2,1,hx('#d8f4ff'));sv(p,'globe_1x1')
def telescope():
    p=Sp(1,1)
    for a,b in(((16,18),(8,31)),((16,18),(24,31)),((16,18),(16,31))):p.d.line([a,b],fill=WDD,width=3)
    p.d.polygon([(6,18),(10,12),(27,2),(29,7)],fill=hx('#e8c050'),outline=OL);p.d.polygon([(23,3),(27,2),(29,7),(25,8)],fill=hx('#7a1f33'),outline=OL);p.rect(9,13,3,2,hx('#fff4c0'));sv(p,'telescope_1x1')
def armchair():
    p=Sp(1,1);R=hx('#c23a54');p.block(4,2,24,14,mix(R,-.1),False,.25);p.block(2,10,6,18,R,False,.25);p.block(24,10,6,18,R,False,.25);p.block(8,14,16,12,mix(R,.12),False,.3)
    for x in(5,25):p.rect(x,28,3,3,WDD)
    p.rect(14,5,4,1,hx('#ffd0d8'));sv(p,'armchair_1x1')
def easel():
    p=Sp(1,1);p.d.line([(8,31),(14,6)],fill=WDD,width=3);p.d.line([(24,31),(18,6)],fill=WDD,width=3);p.d.line([(16,12),(16,31)],fill=WDM,width=2)
    p.block(5,6,22,17,hx('#fff8e0'),False,.1);p.rect(7,8,18,13,hx('#8fd4f0'));p.d.polygon([(7,21),(14,13),(20,21)],fill=hx('#4ab06a'));p.d.polygon([(14,21),(21,15),(25,21)],fill=hx('#78c860'));disc(p,21,11,3,hx('#ffd84a'));p.rect(5,26,22,2,WDM);sv(p,'easel_1x1')
def trunk():
    p=Sp(1,1);p.block(2,10,28,20,hx('#b87a42'),True,.2);p.block(2,5,28,8,hx('#d49a58'),False,.2)
    for x in(6,24):p.rect(x,5,3,25,BRS)
    p.rect(2,17,28,2,BRS);p.block(13,15,6,7,BRS,False,.3);p.rect(15,18,2,2,OL);sv(p,'trunk_1x1')
def bench():
    p=Sp(2,1);R=hx('#c23a54');p.block(2,6,60,14,R,False,.25)
    for x in range(8,58,10):p.rect(x,10,2,2,BRS)
    for x in(4,54):p.block(x,20,5,11,WDD,False)
    p.rect(2,6,60,2,mix(R,.4));sv(p,'bench_2x1')
def cabinet():
    p=Sp(2,2);W=64;p.block(0,0,W,64,WDL,True,.15);p.block(3,3,W-6,36,hx('#a8dcf0'),False,.3)
    for x in(3,W//2-1):p.rect(x,3,1,36,WDM)
    for i,x in enumerate((6,18,38,50)):
        for y in(14,28):p.rect(x,y,8,2,hx('#fff4f4'));p.rect(x+1,y-4,6,4,[hx('#e86a9a'),hx('#6ac8e8'),hx('#ffd84a'),hx('#8ae88a')][i])
    p.rect(3,39,W-6,2,WDM)
    for x in(5,36):p.block(x,43,23,17,WDM,False,.15);p.rect(x+10,50,3,3,BRS)
    sv(p,'cabinet_2x2')
def statue():
    p=Sp(1,1);p.block(7,23,18,8,hx('#c8c0b8'),False,.3);p.d.polygon([(11,23),(21,23),(20,13),(12,13)],fill=hx('#f4efe6'),outline=hx('#8a8278'));ell(p,12,3,20,12,hx('#faf6ee'),hx('#8a8278'));p.rect(9,15,3,7,hx('#e6e0d4'));p.rect(14,5,1,1,hx('#8a8278'));p.rect(17,5,1,1,hx('#8a8278'));p.rect(13,16,6,1,hx('#d0c8bc'));sv(p,'statue_1x1')
def chand():
    p=Sp(2,2);W=64;p.rect(31,0,2,10,BRS);p.d.arc([8,8,56,34],0,180,fill=OL,width=5);p.d.arc([9,9,55,33],0,180,fill=BRS,width=3);p.block(22,9,20,5,BRS,False,.3)
    for x in(10,22,40,52):
        p.rect(x,14,3,10,hx('#fff4d8'));p.rect(x,10,3,4,hx('#ffd060'));p.rect(x+1,8,1,2,hx('#ffb030'))
    for x in(6,16,26,36,46,56):p.rect(x,30,2,5+x%5,hx('#cfeaff'));p.rect(x,29,2,1,hx('#ffffff'))
    save(p.im,'chand_2x2')
def deco():
    p=Sp(1,1);p.d.polygon([(11,24),(21,24),(23,16),(9,16)],fill=hx('#4a8ad8'),outline=OL);p.rect(10,16,12,2,hx('#8abaf0'))
    for x,y,c in((8,8,'#ff7aa8'),(15,5,'#ffe05a'),(22,8,'#ffffff'),(12,11,'#ff9a5a'),(19,12,'#d86aff')):disc(p,x,y,3,hx(c));p.rect(x-1,y-1,1,1,hx('#fff4c0'))
    p.rect(15,14,2,3,hx('#3aa05a'));sv(p,'flowers_1x1')
    p=Sp(1,1)
    for i,(c,y) in enumerate((('#e8504a',20),('#4a9ae8',14),('#f0c040',8))):p.block(5+i*2,y,22-i*2,6,hx(c),False,.2);p.rect(8+i*2,y+2,14,1,hx('#fff4d8'))
    sv(p,'books_1x1')
    p=Sp(1,1);p.d.polygon([(6,16),(26,16),(22,26),(10,26)],fill=hx('#d8a050'),outline=OL)
    for x,y,c in((10,12,'#e83a3a'),(16,10,'#f0902a'),(21,12,'#6ad04a'),(13,14,'#f0d040')):disc(p,x,y,4,hx(c));p.rect(x-1,y-2,1,1,hx('#ffffff'))
    sv(p,'fruit_1x1')
    p=Sp(1,1);p.rect(15,16,2,10,BRS);p.block(8,26,16,4,BRS,False,.3);p.d.arc([6,14,26,24],20,160,fill=BRS,width=2)
    for x in(8,22):p.rect(x,10,3,8,hx('#fff4d8'));p.rect(x,7,3,3,hx('#ffd060'))
    p.rect(15,6,2,10,hx('#fff4d8'));p.rect(15,3,2,3,hx('#ffd060'));sv(p,'candle_1x1')
    p=Sp(1,1);p.d.polygon([(6,26),(20,26),(22,16),(8,16)],fill=hx('#f8f0f8'),outline=hx('#6a5a7a'));p.rect(8,19,12,2,hx('#e86a9a'));p.d.polygon([(20,18),(27,14),(25,20),(21,21)],fill=hx('#f8f0f8'),outline=hx('#6a5a7a'));p.rect(8,12,12,4,hx('#f8f0f8'));p.rect(12,10,4,2,hx('#e86a9a'));sv(p,'tea_1x1')
def stairs3d():
    N=96;im=Image.new('RGBA',(N,N),(0,0,0,0));d=ImageDraw.Draw(im)
    def R(x,y,w,h,c):d.rectangle([x,y,x+w-1,y+h-1],fill=c)
    # --- 올라가는 계단 ---
    R(10,0,76,16,hx('#fff2c0'));R(10,0,76,3,hx('#ffe08a'));R(8,0,2,96,OL);R(86,0,2,96,OL)
    for k in range(7,-1,-1):
        yt=82-k*10;R(10,yt+5,76,6,hx('#a86a36'));R(10,yt+5,76,1,hx('#6a3a18'));R(10,yt,76,5,hx('#f0cc98'));R(10,yt,76,1,hx('#fff4d8'));R(30,yt,36,11,hx('#d23a52'));R(30,yt,36,1,hx('#ff7a8a'));R(30,yt+5,36,6,hx('#9a1e38'));R(28,yt,2,11,BRS);R(66,yt,2,11,BRS)
    R(10,0,76,3,OL);d.rectangle([10,0,85,15],outline=hx('#8a5430'),width=2)
    for x0,x1 in((0,10),(86,96)):
        R(x0,12,10,84,hx('#9a6034'));R(x0,12,10,2,hx('#d9a060'))
        for y in range(18,86,6):R(x0+3,y,4,4,hx('#f0d8a8'));R(x0+3,y,1,4,hx('#fff4d8'))
        R(x0+2,10,6,76,hx('#6e4222'));R(x0+3,10,2,76,hx('#c68a52'))
    for x0 in(0,86):R(x0,80,10,14,hx('#7a4a24'));R(x0,80,10,2,BRS);d.ellipse([x0+1,74,x0+9,82],fill=BRS,outline=OL)
    im=outline(im);im.save(os.path.join(OUT,'stair_up_3x3.png'))
    # --- 내려가는 계단 ---
    im=Image.new('RGBA',(N,N),(0,0,0,0));d=ImageDraw.Draw(im)
    R(10,10,76,82,hx('#1a1212'))
    for k in range(7):
        yt=82-k*10;w=76-k*6;x0=48-w//2;sh=1-k*.1
        c=tuple(int(v*max(.18,sh)) for v in(236,196,142))+(255,);R(x0,yt,w,9,c);R(x0,yt,w,1,tuple(min(255,int(v*max(.3,sh)+30)) for v in(255,230,180))+(255,));R(x0,yt+9,w,1,(20,12,8,255))
        if w>30:cw=w//2;R(48-cw//2,yt,cw,9,tuple(int(v*max(.2,sh)) for v in(200,50,72))+(255,))
    d.polygon([(10,10),(22,16),(22,86),(10,92)],fill=hx('#4a3020'));d.polygon([(86,10),(74,16),(74,86),(86,92)],fill=hx('#3a2418'))
    for x0 in(0,86):
        R(x0,6,10,90,hx('#9a6034'));R(x0,6,10,2,hx('#d9a060'));R(x0+2,6,6,86,hx('#6e4222'));R(x0+3,6,2,86,hx('#c68a52'))
        for y in range(12,86,6):R(x0+3,y,4,4,hx('#f0d8a8'))
    R(0,0,96,8,hx('#9a6034'));R(0,0,96,2,hx('#d9a060'));R(0,6,96,2,hx('#5a3418'))
    for x in range(10,86,6):R(x,2,3,5,hx('#f0d8a8'))
    for x0 in(0,86):R(x0,0,10,10,hx('#7a4a24'));d.ellipse([x0+1,-3,x0+9,5],fill=BRS,outline=OL)
    im=outline(im);im.save(os.path.join(OUT,'stair_dn_3x3.png'))

def stairs2x3():
    Wd,Hd=64,96;S0,SW=8,48
    def mk():
        im=Image.new('RGBA',(Wd,Hd),(0,0,0,0));return im,ImageDraw.Draw(im)
    def rails(d,top):
        R=lambda x,y,w,h,c:d.rectangle([x,y,x+w-1,y+h-1],fill=c)
        for x0 in(0,Wd-8):
            R(x0,top,8,Hd-top,hx('#9a6034'));R(x0,top,8,2,hx('#d9a060'));R(x0+2,top,4,Hd-top,hx('#6e4222'));R(x0+3,top,1,Hd-top,hx('#c68a52'))
            for y in range(top+6,Hd-12,6):R(x0+2,y,4,3,hx('#f0d8a8'))
            R(x0,Hd-16,8,14,hx('#7a4a24'));R(x0,Hd-16,8,2,BRS);d.ellipse([x0,Hd-22,x0+7,Hd-15],fill=BRS,outline=OL)
    im,d=mk();R=lambda x,y,w,h,c:d.rectangle([x,y,x+w-1,y+h-1],fill=c)
    R(S0,0,SW,16,hx('#fff2c0'));R(S0,0,SW,3,hx('#ffe08a'))
    for k in range(7,-1,-1):
        yt=82-k*10;R(S0,yt+5,SW,6,hx('#a86a36'));R(S0,yt+5,SW,1,hx('#6a3a18'));R(S0,yt,SW,5,hx('#f0cc98'));R(S0,yt,SW,1,hx('#fff4d8'));R(20,yt,24,11,hx('#d23a52'));R(20,yt,24,1,hx('#ff7a8a'));R(20,yt+5,24,6,hx('#9a1e38'));R(18,yt,2,11,BRS);R(44,yt,2,11,BRS)
    d.rectangle([S0,0,S0+SW-1,15],outline=hx('#8a5430'),width=2);rails(d,10)
    outline(im).save(os.path.join(OUT,'stair_up_2x3.png'))
    im,d=mk();R=lambda x,y,w,h,c:d.rectangle([x,y,x+w-1,y+h-1],fill=c)
    R(S0,10,SW,82,hx('#1a1212'))
    for k in range(7):
        yt=82-k*10;w=SW-k*5;x0=S0+SW//2-w//2;sh=max(.2,1-k*.1)
        R(x0,yt,w,9,tuple(int(v*sh) for v in(236,196,142))+(255,));R(x0,yt,w,1,tuple(min(255,int(v*max(.3,sh)+30)) for v in(255,230,180))+(255,));R(x0,yt+9,w,1,(20,12,8,255))
        if w>24:cw=w//2;R(S0+SW//2-cw//2,yt,cw,9,tuple(int(v*sh) for v in(200,50,72))+(255,))
    d.polygon([(S0,10),(S0+10,16),(S0+10,86),(S0,92)],fill=hx('#4a3020'));d.polygon([(S0+SW,10),(S0+SW-10,16),(S0+SW-10,86),(S0+SW,92)],fill=hx('#3a2418'))
    rails(d,6);R(0,0,Wd,8,hx('#9a6034'));R(0,0,Wd,2,hx('#d9a060'));R(0,6,Wd,2,hx('#5a3418'))
    for x in range(8,56,6):R(x,2,3,5,hx('#f0d8a8'))
    outline(im).save(os.path.join(OUT,'stair_dn_2x3.png'))
def window_day():
    im=Image.new('RGBA',(32,20),(0,0,0,0));d=ImageDraw.Draw(im)
    def R(x,y,w,h,c):d.rectangle([x,y,x+w-1,y+h-1],fill=c)
    R(5,0,22,20,hx('#c8903a'))
    for j in range(2,18):R(7,j,18,1,tuple(int(a+(b-a)*j/16) for a,b in zip((96,190,255),(190,230,255)))+(255,))
    R(7,13,18,5,hx('#6ac060'));d.polygon([(7,13),(13,9),(19,13)],fill=hx('#4aa850'));R(7,16,18,2,hx('#58b850'));d.ellipse([19,3,25,9],fill=hx('#ffe45a'));R(10,5,6,2,hx('#ffffff'));R(9,6,4,1,hx('#ffffff'))
    R(15,2,2,16,hx('#f0c860'));R(7,9,18,2,hx('#f0c860'))
    for x0,c in((1,'#ff6a7a'),(25,'#4ab8d8')):
        R(x0,0,6,19,hx(c));R(x0,0,6,2,hx('#ffe9a0'))
        for i in(2,4):R(x0+i,2,1,16,tuple(int(v*.72) for v in hx(c)[:3])+(255,))
    R(3,17,26,3,hx('#f0d890'));outline(im).save(os.path.join(OUT,'window.png'))
def fr(d,box,col):
    x0,y0,x1,y1=box;d.rectangle([x0-1,y0-1,x1+1,y1+1],fill=OL);d.rectangle([x0,y0,x1,y1],fill=col);d.rectangle([x0+2,y0+2,x1-2,y1-2],fill=OL)
def art(i):
    im=Image.new('RGBA',(32,20),(0,0,0,0));d=ImageDraw.Draw(im);GD=hx('#e8c050');WL=hx('#8a5a30');SV=hx('#c8d0d8');WH=hx('#f4efe6')
    def R(x,y,w,h,c):d.rectangle([x,y,x+w-1,y+h-1],fill=c)
    sk=hx('#f4c8a0')
    if i==0:fr(d,(9,0,23,19),GD);R(11,2,11,15,hx('#7aa0b8'));d.ellipse([13,4,20,12],fill=sk);R(13,3,8,3,hx('#4a3018'));R(14,9,6,1,hx('#4a3018'));R(11,13,11,4,hx('#2a4a8a'));R(14,12,5,2,WH)
    elif i==1:fr(d,(9,0,23,19),GD);R(11,2,11,15,hx('#b8d8a8'));d.ellipse([13,6,20,14],fill=sk);d.ellipse([10,3,23,8],fill=hx('#e84a6a'));R(12,5,9,2,hx('#e84a6a'));R(17,3,3,2,hx('#ffe05a'));R(11,13,11,4,hx('#ff8ab0'))
    elif i==2:fr(d,(9,0,23,19),WL);R(11,2,11,15,hx('#f4d890'));d.ellipse([13,5,20,12],fill=sk);R(13,4,8,3,hx('#e8a030'));R(12,5,2,3,hx('#ff5a8a'));R(19,5,2,3,hx('#ff5a8a'));R(11,12,11,5,hx('#5ab0e8'))
    elif i==3:fr(d,(9,0,23,19),SV);R(11,2,11,15,hx('#9a8ab0'));d.ellipse([13,4,20,12],fill=sk);R(13,3,8,3,WH);R(13,7,3,2,OL);R(18,7,3,2,OL);R(16,8,2,1,OL);R(11,13,11,4,hx('#4a9a5a'))
    elif i==4:fr(d,(4,2,28,17),GD);R(6,4,21,12,hx('#8ad0f0'));d.polygon([(6,16),(12,9),(18,16)],fill=hx('#4ab060'));d.polygon([(14,16),(21,8),(27,16)],fill=hx('#6ac870'));d.ellipse([20,5,24,9],fill=hx('#ffe45a'));R(8,6,5,2,WH)
    elif i==5:fr(d,(4,2,28,17),WL);R(6,4,21,7,hx('#cdeaf8'));R(6,11,21,5,hx('#3a86d8'));d.polygon([(13,10),(19,10),(16,3)],fill=WH);R(15,10,2,3,WL);R(16,3,3,2,hx('#ff4a5a'));R(8,13,16,1,hx('#8ac8f8'))
    elif i==6:fr(d,(4,2,28,17),GD);R(6,4,21,12,hx('#f4e4b0'));d.polygon([(9,12),(24,12),(21,16),(12,16)],fill=hx('#b87a42'));
    elif i==7:fr(d,(9,0,23,19),SV);R(11,2,11,15,hx('#f4c8d8'));R(14,12,5,5,hx('#4a8ad8'));[d.ellipse([x-2,y-2,x+2,y+2],fill=hx(c)) for x,y,c in((13,6,'#ff5a8a'),(17,5,'#ffe05a'),(20,7,'#ffffff'),(15,9,'#ff9a5a'))]
    elif i==8:fr(d,(4,2,28,17),WL);R(6,4,21,12,hx('#e8c88a'));R(10,9,10,5,hx('#8a5a2a'));d.ellipse([18,6,24,12],fill=hx('#8a5a2a'));R(22,5,2,4,hx('#5a3a18'));R(11,13,2,3,hx('#8a5a2a'));R(17,13,2,3,hx('#8a5a2a'));R(19,9,3,1,hx('#e83a3a'))
    elif i==9:fr(d,(4,2,28,17),GD);
    if i==6:
        for x,y,c in((12,9,'#e83a3a'),(16,8,'#f0902a'),(20,9,'#6ad04a')):d.ellipse([x-2,y-2,x+2,y+2],fill=hx(c))
    if i==9:
        for y in range(4,16):R(6,y,21,1,tuple(int(a+(b-a)*(y-4)/11) for a,b in zip((200,110,200),(255,190,130)))+(255,))
        R(12,8,9,8,hx('#8a8aa0'));R(10,6,3,10,hx('#7a7a90'));R(20,6,3,10,hx('#7a7a90'));d.polygon([(10,6),(12,3),(14,6)],fill=hx('#c0485a'));d.polygon([(20,6),(22,3),(24,6)],fill=hx('#c0485a'));R(15,11,3,5,hx('#4a3018'))
    if i==10:d.ellipse([9,0,23,19],fill=OL);d.ellipse([10,1,22,18],fill=GD);d.ellipse([12,3,20,16],fill=hx('#b8e0f0'));R(14,5,2,5,hx('#ffffff'))
    if i==11:d.ellipse([7,1,25,19],fill=OL);d.ellipse([8,2,24,18],fill=WL);d.ellipse([10,4,22,16],fill=WH);d.line([(16,10),(16,6)],fill=OL);d.line([(16,10),(19,11)],fill=OL);[R(16+int(5*math.sin(a/6*math.pi)),10-int(5*math.cos(a/6*math.pi)),1,1,OL) for a in range(12)]
    if i==12:
        R(4,12,24,3,WL);R(4,15,24,1,OL);R(6,8,4,4,hx('#f8f0f8'));R(12,7,4,5,hx('#6ac8e8'));R(18,8,4,4,hx('#ff8ab0'));R(22,3,5,9,hx('#4aa858'));R(23,6,3,6,hx('#6ac870'))
    if i==13:
        R(10,0,12,3,GD);R(11,3,10,13,hx('#d23a52'));d.polygon([(11,16),(21,16),(16,20)],fill=hx('#d23a52'));R(14,6,4,4,GD);R(15,5,2,6,GD);R(11,3,1,13,hx('#ff7a8a'))
    if i==14:
        fr(d,(9,0,23,19),GD);R(11,2,11,15,hx('#a8d0f0'));d.ellipse([12,6,21,15],fill=hx('#e8a050'));d.polygon([(12,8),(13,3),(16,7)],fill=hx('#e8a050'));d.polygon([(21,8),(20,3),(17,7)],fill=hx('#e8a050'));R(14,9,2,2,OL);R(18,9,2,2,OL);R(16,11,2,1,hx('#ff7a8a'))
    im.save(os.path.join(OUT,f'art_{i}.png'))
for f in(dresser,harp,globe,telescope,armchair,easel,trunk,bench,cabinet,statue,chand,deco,stairs3d,stairs2x3,window_day):f()
for i in range(15):art(i)
for n in('armchair_1x1','bench_2x1'):
    for v in('b','g'):recolor(n,v)
print('4차 완료: 밝은 팔레트 · 변형 · 신규 가구 · 계단 · 벽 장식')
