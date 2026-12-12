# 10차: 고급 바닥 타일(대리석 슬랩+황동 상감 / 쉐브론 마루 / 다듬은 석판) + 밀가루 저장고용 새 가구(자루, 밀가루 선반)
# 실행: python tools/make_sprites10.py   (몇 번을 돌려도 같은 결과. 바닥은 index.html의 방 색상 목록을 읽어 전부 다시 그립니다)
import os,re,random,math
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);OUT=os.path.join(ROOT,'assets','sprites')
html=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
def hx(c):
    if len(c)==4:c='#'+''.join(ch*2 for ch in c[1:])
    return tuple(int(c[i:i+2],16) for i in(1,3,5))
def mix(c,k):  # k>0 밝게, k<0 어둡게
    return tuple(max(0,min(255,int(v+(255-v)*k) if k>0 else int(v*(1+k)))) for v in c[:3])
def lerp(a,b,t):return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
class Cv:
    def __init__(s,w,h,bg=(0,0,0,0)):s.w,s.h=w,h;s.im=Image.new('RGBA',(w,h),bg);s.px=s.im.load()
    def p(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h:s.px[int(x),int(y)]=tuple(c[:3])+(255,)
    def r(s,x,y,w,h,c):
        for j in range(h):
            for i in range(w):s.p(x+i,y+j,c)
    def save(s,name):s.im.save(os.path.join(OUT,name+'.png'))
GOLD=(214,174,84);GOLDL=(250,224,140);GOLDD=(120,88,30)

# ===================== 바닥 =====================
def vein(c,rnd,x,y,dx,dy,n,col,branch=True):
    for _ in range(n):
        c.p(x,y,col)
        if rnd.random()<.3:c.p(x+1,y,col)
        r=rnd.random()
        if r<.25:x+=dx
        elif r<.5:y+=dy
        else:x+=dx;y+=dy
        if branch and rnd.random()<.07:vein(c,rnd,x,y,dx,0 if rnd.random()<.5 else dy,rnd.randrange(3,7),col,False)
def slab(base,v,kind):
    """게임 타일 1칸 = 슬랩 1장. v가 짝수면 밝은 슬랩, 홀수면 어두운 슬랩(체스판 배열과 맞아떨어짐)"""
    c=Cv(32,32);rnd=random.Random(v*131+int(base[1:],16)%9973+(7 if kind=='m4' else 0))
    B=hx(base);light=v%2==0
    if kind=='st':col=B if light else mix(B,-.07)
    else:col=B if light else lerp(B,(28,30,40),.76)
    for y in range(32):
        for x in range(32):
            sheen=.075*(1-(x+y)/31)            # 광택: 왼쪽 위가 밝고 오른쪽 아래로 어두워짐
            n=rnd.uniform(-.018,.018)
            k=sheen+n
            c.px[x,y]=mix(col,k)+(255,) if k>=0 else mix(col,k)+(255,)
    if kind in('m1','m4'):
        vc=mix(col,-.16) if light else mix(col,.20)
        for _ in range(2 if light else 3):
            sx,sy=(rnd.randrange(2,26),rnd.randrange(2,10)) if rnd.random()<.5 else (rnd.randrange(2,10),rnd.randrange(2,26))
            vein(c,rnd,sx,sy,1,1,rnd.randrange(10,22),vc)
        for _ in range(10):c.p(rnd.randrange(3,29),rnd.randrange(3,29),mix(col,.10 if light else .14))
        # 상감
        inl=GOLD if kind=='m4' else mix(col,-.20 if light else .22)
        hil=GOLDL if kind=='m4' else mix(col,.22 if light else .30)
        sh=mix(col,-.40)
        for i in range(5,27):
            for (x,y) in((i,4),(i,27),(4,i),(27,i)):c.p(x,y,inl)
        for i in range(6,26):
            for (x,y) in((i,5),(5,i)):c.p(x,y,sh if kind=='m4' else mix(col,-.08))
        for (x,y) in((4,4),(27,4),(4,27),(27,27)):
            c.p(x,y,hil);c.p(x+(1 if x<16 else -1),y,inl);c.p(x,y+(1 if y<16 else -1),inl)
        if kind=='m4':
            cx=cy=16
            for d in range(0,5):
                for (x,y) in((cx-d,cy-4+d),(cx+d,cy-4+d),(cx-d,cy+4-d),(cx+d,cy+4-d)):c.p(x,y,inl if (d%2==0 or d==4) else GOLDL)
            c.p(16,16,GOLDL);c.p(15,16,mix(inl,.0));c.p(17,16,mix(inl,.0));c.p(16,15,mix(inl,.0));c.p(16,17,mix(inl,.0))
            if light:
                for (x,y) in((10,10),(21,10),(10,21),(21,21)):c.p(x,y,GOLD)
        else:
            cx=cy=16
            for d in range(0,3):
                for (x,y) in((cx-d,cy-2+d),(cx+d,cy-2+d),(cx-d,cy+2-d),(cx+d,cy+2-d)):c.p(x,y,inl)
    else:  # 다듬은 석판: 가장자리 면취 + 속 패널 + 입자
        for _ in range(22):
            c.p(rnd.randrange(3,29),rnd.randrange(3,29),mix(col,rnd.choice((-.11,.10,.07))))
        for _ in range(3):
            x0,y0=rnd.randrange(4,26),rnd.randrange(4,26);c.r(x0,y0,2,1,mix(col,-.14));c.p(x0+1,y0+1,mix(col,.08))
        for i in range(4,28):c.p(i,3,mix(col,-.20));c.p(3,i,mix(col,-.20));c.p(i,28,mix(col,.12));c.p(28,i,mix(col,.12))
        if v==3:
            for (x,y) in((8,12),(9,13),(9,14),(10,15),(10,16),(11,17)):c.p(x,y,mix(col,-.45))
    # 슬랩 가장자리: 줄눈(어둡게) + 면취 하이라이트
    G=(20,17,14) if kind!='st' else mix(col,-.62)
    for i in range(32):
        c.p(i,0,G);c.p(0,i,G)
        c.p(i,31,mix(col,-.38));c.p(31,i,mix(col,-.38))
        if 1<=i<=30:c.p(i,1,mix(col,.32 if light else .22));c.p(1,i,mix(col,.24 if light else .16))
        if 2<=i<=29:c.p(i,30,mix(col,-.18));c.p(30,i,mix(col,-.18))
    return c
def chevron(base,v):
    """쉐브론(V자) 마루: 폭 4px 판재, 16px 주기로 꺾이는 무늬"""
    c=Cv(32,32);B=hx(base);rnd=random.Random(v*71+int(base[1:],16)%7919)
    tone=[rnd.uniform(-.10,.10) for _ in range(16)]
    for y in range(32):
        for x in range(32):
            xm=x%16;zig=abs(xm-8);d=y+zig;p=d//4;r=d%4
            col=mix(B,tone[p%8+(8 if xm>8 else 0)])
            if r==0:col=mix(col,-.52)
            elif r==1:col=mix(col,.17)
            elif r==3:col=mix(col,-.10)
            if xm==8 or xm==0:col=mix(B,-.50) if (y%4)!=0 else mix(B,-.60)
            c.px[x,y]=col+(255,)
    for _ in range(40):  # 나뭇결
        x,y=rnd.randrange(32),rnd.randrange(32);xm=x%16;d=y+abs(xm-8)
        if d%4 in(1,2) and xm not in(0,8):c.p(x,y,mix(B,-.14))
    for y in range(0,32):  # 니스 광택(왼쪽 위)
        for x in range(32):
            if x+y<14:
                px=c.px[x,y][:3];c.px[x,y]=mix(px,.05)+(255,)
    return c
def gen_floors():
    combos=sorted({(int(a),b.lower()) for a,b in re.findall(r"',(\d),'(#[0-9a-fA-F]{6})','#[0-9a-fA-F]{6}'\]",html)})
    n=0
    for st,col in combos:
        fn={0:lambda b,v:chevron(b,v),1:lambda b,v:slab(b,v,'m1'),3:lambda b,v:slab(b,v,'st'),4:lambda b,v:slab(b,v,'m4')}.get(st)
        if not fn:continue
        for v in range(4):fn(col,v).save(f'floor_{st}_{col[1:]}_{v}');n+=1
    return n

# ===================== 밀가루 저장고 가구 =====================
OL=(34,22,14)
def sack(c,x0,y0,w,h,tone=0,mark=True):
    """x0,y0 = 자루 왼쪽 위. 목이 묶인 린넨 자루"""
    body=mix((232,222,196),tone);sh=mix(body,-.20);hl=mix(body,.28);dk=mix(body,-.38)
    nw=max(3,w//3)
    for j in range(h):
        t=j/(h-1)
        if j<3:wx=nw+ (0 if j==0 else 1);ox=x0+(w-wx)//2
        else:
            grow=min(1,(j-2)/4);wx=int(nw+2+(w-nw-2)*grow);ox=x0+(w-wx)//2
            if j>h-3:wx-=2;ox+=1
        c.r(ox,y0+j,wx,1,body)
        c.p(ox,y0+j,OL);c.p(ox+wx-1,y0+j,OL)
        if j>2:c.p(ox+1,y0+j,hl);c.p(ox+wx-2,y0+j,sh);c.p(ox+wx-3,y0+j,sh)
    nx=x0+(w-nw)//2
    c.r(nx,y0,nw,1,OL);c.r(nx-1,y0+3,nw+2,1,(150,96,52));c.r(nx-1,y0+4,nw+2,1,mix((150,96,52),-.35))   # 끈
    c.r(nx,y0+1,nw,1,mix(body,-.12))
    c.r(x0+1,y0+h-1,w-2,1,OL)
    for j in range(5,h-2,3):
        for i in range(2,w-2,4):c.p(x0+i+(j//3)%2*2,y0+j,mix(body,-.07))   # 올
    if mark:
        mx=x0+w//2;my=y0+h//2+1
        c.r(mx,my-3,1,7,(150,104,52));
        for k in range(3):c.p(mx-1-k%2,my-2+k*2,(176,126,60));c.p(mx+1+k%2,my-2+k*2,(176,126,60))
        c.p(mx,my-4,(196,146,70))
def mk_sack():
    c=Cv(32,32)
    for x in range(8,24):c.p(x,28,(40,28,22));c.p(x,29,(40,28,22))
    sack(c,6,5,20,24)
    # 바닥에 흘린 밀가루
    for (x,y) in((5,28),(4,28),(26,27),(27,28),(9,29),(22,29),(13,29)):c.p(x,y,(244,238,222))
    c.save('sack_1x1')
def mk_rack():
    c=Cv(192,64)
    W=(86,54,30);Wl=(132,90,52);Wd=(52,30,16)
    c.r(0,0,192,64,OL);c.r(2,2,188,60,(46,30,22))      # 뒷판
    for x in range(2,190,6):c.r(x,2,1,60,(54,36,26))
    # 기둥 + 선반 3단
    for x in(0,190):c.r(x,0,2,64,W);c.r(x,0,1,64,Wl)
    c.r(0,0,192,3,Wl);c.r(0,0,192,1,mix(Wl,.3));c.r(0,3,192,1,Wd)
    shelves=[(18,16),(40,16),(62,0)]
    for sy in(21,41):
        c.r(0,sy,192,3,W);c.r(0,sy,192,1,Wl);c.r(0,sy+3,192,1,Wd)
    c.r(0,61,192,3,W);c.r(0,61,192,1,Wl)
    # 자루 줄세우기 (3단)
    rnd=random.Random(5)
    for row,(top,base) in enumerate(((4,21),(24,41),(44,61))):
        x=4
        while x<184:
            h=base-top-1-rnd.choice((0,0,2,3));w=rnd.choice((15,16,17))
            if x+w>188:break
            sack(c,x,base-h,w,h,tone=rnd.choice((-.04,0,0.04,.08)),mark=rnd.random()<.5)
            x+=w+rnd.choice((0,1))
    # 황동 라벨 판
    for x in(32,96,160):c.r(x,20,14,3,GOLD);c.r(x,20,14,1,GOLDL);c.r(x+1,22,12,1,GOLDD)
    c.r(0,0,192,1,OL);c.r(0,63,192,1,OL)
    c.save('flourrack_6x2')
if __name__=='__main__':
    n=gen_floors();mk_sack();mk_rack()
    print('10차 완료: 고급 바닥',n,'장 + 밀가루 자루/선반')
