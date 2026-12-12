# 9차: 방 성격별 조명 (욕실 유리구 / 주방 기름등 / 지하 철제 랜턴 / 서재·도서관 녹색 갓 / 아이방 종이등) — 몇 번을 돌려도 같은 결과
from PIL import Image, ImageDraw
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','sprites')
OL=(21,8,1,255);BR=(207,162,60,255);BR2=(151,118,53,255);HI=(255,240,160,255)
def new(w,h):
    im=Image.new('RGBA',(w,h),(0,0,0,0));return im,ImageDraw.Draw(im)
def outline(im):
    w,h=im.size;px=im.load();o=im.copy();op=o.load()
    for y in range(h):
        for x in range(w):
            if px[x,y][3]==0:
                for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                    nx,ny=x+dx,y+dy
                    if 0<=nx<w and 0<=ny<h and px[nx,ny][3]:op[x,y]=OL;break
    return o
def save(im,n):outline(im).save(os.path.join(D,n+'.png'))
def glow(d,cx,cy,r,col):
    for k in range(r,0,-2):d.ellipse((cx-k,cy-k,cx+k,cy+k),fill=col[:3]+(max(10,int(col[3]*k/r)),))
for f in(0,1):
    # 욕실: 놋쇠 받침 위 우윳빛 유리구
    im,d=new(32,20);d.rectangle((13,2,18,4),fill=BR);d.rectangle((15,5,16,7),fill=BR2)
    d.ellipse((10,6,21,17),fill=(238,246,240,255) if f else (226,238,232,255));d.ellipse((12,8,15,11),fill=(255,255,255,255))
    d.rectangle((12,16,19,18),fill=BR);d.line((12,16,19,16),fill=HI);d.point((20,12),fill=(150,200,196,255));save(im,f'sconce_bath_{f}')
    # 주방: 유리 굴뚝 기름등
    im,d=new(32,20);d.rectangle((11,15,20,18),fill=BR);d.rectangle((13,12,18,14),fill=BR2)
    d.rectangle((13,3,18,12),fill=(214,230,240,255));d.rectangle((14,4,14,11),fill=(255,255,255,255))
    d.rectangle((15,6 if f else 7,16,11),fill=(255,170,60,255));d.rectangle((15,8 if f else 9,16,10),fill=(255,244,140,255));d.rectangle((12,2,19,3),fill=BR2);save(im,f'sconce_kit_{f}')
    # 지하: 철제 랜턴
    IR=(74,68,76,255);im,d=new(32,20);d.rectangle((15,1,16,4),fill=IR);d.polygon([(10,7),(21,7),(18,4),(13,4)],fill=IR)
    d.rectangle((10,7,21,17),fill=IR);d.rectangle((12,9,19,15),fill=(255,150,50,255));d.rectangle((13,10,18,15),fill=(255,190,80,255))
    d.rectangle((15,10 if f else 11,16,14),fill=(255,244,140,255));d.rectangle((10,17,21,18),fill=(52,48,54,255));d.line((15,9,15,15),fill=IR);save(im,f'sconce_iron_{f}')
    # 서재·도서관: 녹색 유리 갓 브래킷 램프
    im,d=new(32,20);d.rectangle((15,1,16,4),fill=BR);d.rectangle((14,4,17,5),fill=BR2)
    d.polygon([(8,11),(23,11),(20,5),(11,5)],fill=(36,104,78,255));d.line((11,6,19,6),fill=(96,176,140,255))
    d.rectangle((13,11,18,15),fill=(255,226,140,255 if f else 220));d.rectangle((14,12,17,14),fill=(255,250,210,255));save(im,f'sconce_lib_{f}')
    # 아이방·아기방: 별무늬 종이 등
    im,d=new(32,20);d.line((16,1,16,4),fill=BR2);d.ellipse((9,4,22,16),fill=(255,226,206,255) if f else (255,214,196,255))
    d.ellipse((11,6,14,9),fill=(255,244,232,255));d.rectangle((15,8,16,12),fill=(250,196,90,255));d.rectangle((13,10,18,10),fill=(250,196,90,255))
    d.line((16,17,16,19),fill=(214,84,84,255));save(im,f'sconce_kid_{f}')
# 바닥 램프 변형
im,d=new(32,32);d.rectangle((14,16,17,28),fill=(74,68,76,255));d.rectangle((10,28,21,30),fill=(52,48,54,255))
d.polygon([(9,10),(22,10),(19,6),(12,6)],fill=(74,68,76,255));d.rectangle((9,10,22,17),fill=(74,68,76,255));d.rectangle((11,11,20,16),fill=(255,170,60,255));d.rectangle((14,12,17,16),fill=(255,240,140,255));save(im,'lamp_1x1_i')
im,d=new(32,32);d.rectangle((14,14,17,27),fill=BR2);d.rectangle((9,27,22,30),fill=BR);d.polygon([(5,14),(26,14),(22,6),(9,6)],fill=(36,104,78,255));d.line((9,7,21,7),fill=(110,190,150,255));d.rectangle((13,14,18,16),fill=(255,226,140,255));save(im,'lamp_1x1_g')
print('ok')
# 지하 출구: 1층 해치와 같은 나무 판자 계단 (2x3 칸)
im,d=new(64,96);d.rectangle((4,6,59,95),fill=(26,15,9,255))
d.rectangle((4,6,59,30),fill=(70,48,30,255))
for i in range(6):
    y=90-i*12;x0=8+i*2;x1=55-i*2
    d.rectangle((x0,y,x1,y+9),fill=(124,84,46,255) if i%2==0 else (108,72,38,255));d.line((x0,y,x1,y),fill=(176,128,76,255));d.line((x0,y+9,x1,y+9),fill=(58,34,18,255))
    for nx in(x0+6,x1-6):d.point((nx,y+4),fill=(216,206,172,255))
d.rectangle((4,6,9,95),fill=(90,58,30,255));d.rectangle((54,6,59,95),fill=(90,58,30,255));d.rectangle((4,2,59,7),fill=(120,80,40,255));d.line((4,2,59,2),fill=(206,160,96,255))
glow(d,32,16,16,(255,224,160,70));save(im,'stair_up_wood_2x3')
print('wood ok')
