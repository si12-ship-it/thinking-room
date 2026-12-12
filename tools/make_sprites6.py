# 6차: 유럽풍 정리 — 페르시안 러그(차분한 색·뾰족 메달리온·술장식) / 가구 색 깊게(벨벳·린넨) + 황동 파이핑 / 고사리 화분
# 실행: python tools/make_sprites5.py  →  python tools/make_sprites6.py   (6차는 5차 직후에 한 번만. 이미 적용되었으면 건너뜀)
import os,re,colorsys,math
from PIL import Image,ImageDraw
import make_sprites5 as m5
from make_sprites5 import hx,mixc,Cv,OUT,html

# ======================== 러그 ========================
# (바탕, 짙은색, 황동, 포인트, 아이보리)
RUGP=[('#5a1a26','#220a10','#b89a5c','#8a4a52','#b9ad8c'),   # 옥스블러드
      ('#1c2c4a','#0a1220','#b89a5c','#4a6490','#b9ad8c'),   # 딥 네이비
      ('#1f3a2c','#0a1810','#b09a5c','#4a7a5a','#b9ad8c'),   # 포레스트
      ('#3a2440','#140c18','#b89a5c','#7a5a86','#b9ad8c')]   # 오베르진
def rug(w,h,pi):
    W,H=w*32,h*32;F,Bd,G,A,I=[hx(x) for x in RUGP[pi]]
    qw,qh=W//2,H//2
    Q=Image.new('RGBA',(qw,qh),(0,0,0,0));q=ImageDraw.Draw(Q)
    def R(x,y,ww,hh,col):q.rectangle([x,y,x+ww-1,y+hh-1],fill=col)
    FD=mixc(F,-.22)                                   # 필드(바탕보다 한 톤 어둡게)
    R(0,0,qw,qh,Bd);R(2,2,qw-2,qh-2,I);R(3,3,qw-3,qh-3,Bd)          # 바깥 테두리 + 아이보리 실선
    bw=12;b0=4
    R(b0,b0,qw-b0,qh-b0,mixc(F,-.10))                                # 주 테두리 띠
    for x in range(b0+6,qw,12):                                      # 위/아래 띠: 마름모 로제트
        q.polygon([(x-3,b0+5),(x,b0+2),(x+3,b0+5),(x,b0+8)],fill=G);q.point((x,b0+5),fill=A)
        q.point((x+6,b0+5),fill=I)
    for y in range(b0+6,qh,12):                                      # 좌/우 띠
        q.polygon([(b0+5,y-3),(b0+2,y),(b0+5,y+3),(b0+8,y)],fill=G);q.point((b0+5,y),fill=A)
        q.point((b0+5,y+6),fill=I)
    e=b0+bw
    R(e,e,qw-e,qh-e,Bd);R(e+1,e+1,qw-e-1,qh-e-1,I);R(e+2,e+2,qw-e-2,qh-e-2,Bd)   # 안쪽 가이드 선
    fx=e+4
    R(fx,fx,qw-fx,qh-fx,FD)
    # 필드: 작은 십자 + 점 격자 (대칭이 되도록 중심 기준)
    for x in range(qw-6,fx+2,-10):
        for y in range(qh-6,fx+2,-10):
            k=((qw-x)//10+(qh-y)//10)%2
            if k==0:
                q.point((x,y),fill=A);q.point((x-1,y),fill=mixc(A,-.25));q.point((x+1,y),fill=mixc(A,-.25));q.point((x,y-1),fill=mixc(A,-.25));q.point((x,y+1),fill=mixc(A,-.25))
            else:q.point((x,y),fill=mixc(FD,.18))
    # 모서리 스팬드럴(부채꼴) : 바깥 모서리에 곡선 장식
    rr=min(qw,qh)//3+4;rr=min(rr,26)
    q.pieslice([fx-rr,fx-rr,fx+rr,fx+rr],0,90,fill=mixc(F,.02))
    q.arc([fx-rr,fx-rr,fx+rr,fx+rr],0,90,fill=G)
    q.pieslice([fx-rr+8,fx-rr+8,fx+rr-8,fx+rr-8],0,90,fill=FD)
    q.arc([fx-rr+8,fx-rr+8,fx+rr-8,fx+rr-8],0,90,fill=mixc(G,-.25))
    if w>=3 and h>=3:
        M=int(min(qh-fx-6,(qw-fx-6)/1.5,64))
        if M>10:
            for k,col in enumerate((G,Bd,A,mixc(F,-.05),G,Bd,mixc(F,-.30),A)):
                r_=M-k*(M//9+1)
                if r_>2:q.polygon([(qw-r_*1.5,qh),(qw,qh-r_),(qw,qh)],fill=col)
            # 메달리온 끝 장식 (가로 꼭짓점)
            tx=int(qw-M*1.5)
            q.polygon([(tx-4,qh),(tx,qh-3),(tx,qh)],fill=G)
            q.polygon([(qw,qh-M-1),(qw-3,qh-M-4),(qw,qh-M-4)],fill=G)
    else:                                                            # 러너: 마름모 사슬
        if w>=h:
            for x in range(qw,fx+4,-18):
                q.polygon([(x-9,qh),(x,qh-9),(x+9,qh)],fill=G);q.polygon([(x-6,qh),(x,qh-6),(x+6,qh)],fill=Bd)
                q.polygon([(x-3,qh),(x,qh-3),(x+3,qh)],fill=A)
        else:
            for y in range(qh,fx+4,-18):
                q.polygon([(qw,y-9),(qw-9,y),(qw,y+9)],fill=G);q.polygon([(qw,y-6),(qw-6,y),(qw,y+6)],fill=Bd)
                q.polygon([(qw,y-3),(qw-3,y),(qw,y+3)],fill=A)
    full=Image.new('RGBA',(W,H),(0,0,0,0))
    full.paste(Q,(0,0));full.paste(Q.transpose(Image.FLIP_LEFT_RIGHT),(qw,0))
    bot=Image.new('RGBA',(W,qh),(0,0,0,0));bot.paste(Q.transpose(Image.FLIP_TOP_BOTTOM),(0,0));bot.paste(Q.transpose(Image.ROTATE_180),(qw,0))
    full.paste(bot,(0,qh))
    # 짧은 쪽 술(프린지)
    fr=full.load();fc=(190,176,140,255);fd=(120,108,82,255)
    if w>=h:
        for y in range(H):
            for x in list(range(0,3))+list(range(W-3,W)):
                fr[x,y]=fc if y%2==0 else fd
    else:
        for x in range(W):
            for y in list(range(0,3))+list(range(H-3,H)):
                fr[x,y]=fc if x%2==0 else fd
    return full
def gen_rugs():
    sizes=sorted({(int(a),int(b)) for a,b in re.findall(r"\['rug',\d+,\d+,(\d+),(\d+)",html)})
    for fn in os.listdir(OUT):
        if fn.startswith('rug_'):os.remove(os.path.join(OUT,fn))
    for w,h in sizes:
        for pi in range(4):rug(w,h,pi).save(os.path.join(OUT,f'rug_{w}x{h}_{pi}.png'))
    return len(sizes)

# ======================== 가구 색감 + 황동 파이핑 ========================
SKIP=('kidbed','crib','toybox','rockhorse','dollhouse','mannequin','mirror','sewing','washtub','coal','cot_','workbench','basket','tub','cabinet','globe','telescope','sink','harp','plant','floor_','rug_','wall','window','player','door_','art_','paint_','sconce','stair','hatch','statue')
PIPE=('sofa','armchair','bench','chair','table_')
BRASS=hx('#b8944f')
def grade(fn):
    base=fn[:-4];im=Image.open(os.path.join(OUT,fn)).convert('RGBA');px=im.load();W,H=im.size
    mask=set();lamp=base.startswith('lamp');flow=base.startswith('flowers')
    for y in range(H):
        for x in range(W):
            r,g,b,a=px[x,y]
            if a==0:continue
            h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255)
            if flow:
                s*=.72;r,g,b=[int(c*255) for c in colorsys.hsv_to_rgb(h,s,v*.95)];px[x,y]=(r,g,b,a);continue
            if .5<=h<=.68 and s>.12:                       # 파랑 → 깊은 네이비 벨벳 (램프 갓은 크림)
                if lamp:
                    r,g,b=[int(c) for c in (min(255,v*250),min(255,v*232),min(255,v*184))]
                else:
                    r,g,b=[int(c*255) for c in colorsys.hsv_to_rgb(.61,min(1,s*1.25),v*.62)];mask.add((x,y))
                px[x,y]=(r,g,b,a)
            elif .22<=h<=.45 and s>.15:                    # 연두 → 짙은 세이지/펠트
                r,g,b=[int(c*255) for c in colorsys.hsv_to_rgb(h,s*.95,v*.70)];px[x,y]=(r,g,b,a);mask.add((x,y))
    if base.startswith(PIPE) and (base.endswith(('_b','_g')) or base.startswith(('sofa','armchair','bench','chair'))):
        edge=[(x,y) for (x,y) in mask if any(((x+dx,y+dy) not in mask) and (0<=x+dx<W and 0<=y+dy<H) and px[x+dx,y+dy][3]>0 or not(0<=x+dx<W and 0<=y+dy<H) or px[x+dx,y+dy][3]==0 for dx,dy in((1,0),(-1,0),(0,1),(0,-1)))]
        for x,y in edge:
            px[x,y]=BRASS
    im.save(os.path.join(OUT,fn))
def plant():
    c=Cv(32,32);OL=hx('#0e2016')
    # 도자기 항아리 (아이보리 + 감청 띠 + 황동 테)
    c.d.polygon([(10,18),(22,18),(24,23),(21,31),(11,31),(8,23)],fill=hx('#d8d0bc'),outline=hx('#4a4438'))
    c.r(9,19,14,1,hx('#b8944f'));c.r(9,17,14,2,hx('#cfa23c'));c.r(10,17,12,1,hx('#f0d278'))
    c.r(9,23,14,2,hx('#2a4a7a'));c.r(9,23,14,1,hx('#4a6aa0'));c.r(12,28,8,1,hx('#2a4a7a'))
    c.r(12,20,1,9,hx('#f0ebdc'));c.r(20,21,2,8,hx('#a8a08c'))
    G=[hx('#1f4a2c'),hx('#2f6a3a'),hx('#4a8a50'),hx('#6aa86c')]
    for ang,ln,col in((-100,13,0),(-78,14,1),(-120,10,1),(-58,11,2),(-140,8,2),(-38,8,0),(-90,15,3),(-160,6,0),(-20,6,1)):
        a=math.radians(ang);pts=[]
        for t in range(0,ln+1):
            x=16+math.cos(a)*t+ (math.cos(a)*0+ (t*t)*.012*(1 if math.cos(a)>=0 else -1) if True else 0)
            y=17+math.sin(a)*t+ (t*t)*.018
            pts.append((x,y))
        c.d.line(pts,fill=G[col],width=2)
        for i in range(2,len(pts),2):                      # 잎새
            x,y=pts[i];c.p(int(x)+1,int(y),G[min(3,col+1)]);c.p(int(x)-1,int(y),G[col])
    c.r(15,14,2,4,G[0])
    return c
def main():
    marker=os.path.join(OUT,'.v6')
    if os.path.exists(marker):print('6차는 이미 적용되었습니다 (.v6). 다시 하려면 5차를 먼저 실행하세요.');return
    n=gen_rugs()
    cnt=0
    for fn in sorted(os.listdir(OUT)):
        if fn.endswith('.png') and not fn.startswith(SKIP) and not re.search(r'_[bg]?[ulr]\.png$',fn):grade(fn);cnt+=1
    plant().save('plant_1x1')
    open(marker,'w').write('v6');print('6차 완료: 러그',n,'종, 가구',cnt,'개 색감 정리, 고사리 화분')
if __name__=='__main__':main()
