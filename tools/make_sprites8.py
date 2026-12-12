# 8차: (0) 의자·안락의자·소파의 방향 변형(위·왼·오른쪽을 보는 모습) (1) 새 방용 가구 13종(아이 침대·아기 침대·장난감 상자·흔들목마·인형의 집·마네킹·전신거울·재봉틀·세탁통·석탄 더미·간이침대·작업대·바구니)
#      (2) 고급스러운 바닥 타일 새로 그리기 — 윤기 도는 월넛 쪽모이, 상아빛 대리석(황동 인레이), 깊은 카펫 문양, 슬레이트 석재
# 실행: python tools/make_sprites7.py 다음에  python tools/make_sprites8.py   (몇 번을 돌려도 같은 결과)
import os, json, hashlib, shutil, math
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.environ.get('SPRITE_OUT') or os.path.join(ROOT, 'assets', 'sprites')
os.makedirs(OUT, exist_ok=True)
hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
def mx(c, k): return tuple(int(v + (255 - v) * k) if k > 0 else int(v * (1 + k)) for v in c[:3]) + (255,)
OL = hx('#140a06'); GLD = hx('#d4a64a'); GLL = hx('#f2d682'); GLD2 = hx('#8a6a30')
WD = hx('#5a3218'); WD2 = hx('#3a2010'); WD3 = hx('#8a5430'); CR = hx('#efe6d0'); NV = hx('#1f2f52'); WH = hx('#ffffff')

class Sp:
    def __init__(s, w, h):
        s.im = Image.new('RGBA', (w * 32, h * 32), (0, 0, 0, 0)); s.d = ImageDraw.Draw(s.im); s.W, s.H = w * 32, h * 32
    def r(s, x, y, w, h, c): s.d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)
    def p(s, x, y, c): s.d.point((x, y), fill=c)
    def box(s, x, y, w, h, c, ol=True):  # 윤곽선 + 상단 하이라이트 + 하단 그림자
        if ol: s.r(x, y, w, h, OL); x, y, w, h = x + 1, y + 1, w - 2, h - 2
        s.r(x, y, w, h, c); s.r(x, y, w, 1, mx(c, .3)); s.r(x, y + h - 1, w, 1, mx(c, -.3)); s.r(x, y, 1, h, mx(c, .12))
    def ell(s, b, c, ol=True):
        if ol: s.d.ellipse([b[0] - 1, b[1] - 1, b[2] + 1, b[3] + 1], fill=OL)
        s.d.ellipse(b, fill=c)
    def save(s, n): s.im.save(os.path.join(OUT, n + '.png'))

def kidbed():
    p = Sp(1, 2); p.box(3, 6, 26, 56, WD3); p.box(3, 4, 26, 8, WD)          # 헤드보드
    p.ell([11, 2, 21, 8], GLD); p.box(5, 13, 22, 10, CR)                      # 베개
    p.box(5, 22, 22, 32, hx('#5a8aa8')); p.r(6, 22, 20, 5, CR)                # 이불
    for y in range(30, 52, 7):
        for x in range(9, 26, 7): p.r(x, y, 3, 3, hx('#e8c870')); p.p(x + 1, y + 1, hx('#d06060'))
    p.box(3, 54, 26, 6, WD); p.box(3, 58, 3, 5, WD2); p.box(26, 58, 3, 5, WD2); p.save('kidbed_1x2')
def crib():
    p = Sp(1, 2); p.box(2, 6, 28, 54, hx('#d8cdb0')); p.r(5, 10, 22, 46, hx('#f2ead8'))
    for x in range(5, 28, 3): p.r(x, 10, 1, 46, hx('#b8a888'))
    p.r(5, 10, 22, 2, hx('#b8a888')); p.r(5, 54, 22, 2, hx('#b8a888'))
    p.box(7, 18, 18, 30, hx('#a8c8d8')); p.ell([11, 22, 21, 31], hx('#f4d0aa')); p.r(7, 36, 18, 4, CR)
    for x in (2, 27): p.box(x, 3, 4, 7, GLD); p.box(x, 56, 4, 6, WD)
    p.save('crib_1x2')
def toybox():
    p = Sp(1, 1); p.box(3, 12, 26, 17, hx('#a8483a')); p.box(3, 9, 26, 6, hx('#c8a050'))
    p.r(5, 17, 22, 2, GLD); p.r(14, 14, 4, 6, GLD2); p.r(9, 5, 5, 5, hx('#e0b030')); p.r(17, 3, 5, 7, hx('#4a7ab0')); p.r(11, 6, 3, 1, OL)
    p.p(19, 5, WH); p.save('toybox_1x1')
def rockhorse():
    p = Sp(1, 1); p.d.arc([2, 20, 30, 34], 190, 350, fill=OL, width=3); p.d.arc([3, 21, 29, 33], 195, 345, fill=WD3, width=1)
    p.box(9, 12, 15, 9, hx('#b8864a')); p.box(19, 5, 8, 10, hx('#b8864a')); p.box(24, 6, 5, 5, hx('#cfa060'))
    p.r(26, 8, 1, 1, OL); p.r(18, 4, 4, 3, WD2); p.r(8, 12, 3, 8, WD2); p.r(11, 20, 2, 5, WD2); p.r(20, 20, 2, 5, WD2); p.r(13, 11, 6, 3, hx('#a02a44')); p.save('rockhorse_1x1')
def dollhouse():
    p = Sp(2, 1); p.box(4, 6, 56, 24, hx('#d8c8a0')); p.d.polygon([(2, 8), (32, 0), (62, 8)], fill=OL); p.d.polygon([(5, 8), (32, 2), (59, 8)], fill=hx('#a03a40'))
    for x in (10, 30, 44): p.box(x, 12, 10, 9, hx('#2a4a62')); p.r(x + 4, 12, 1, 9, GLD)
    p.box(22, 18, 9, 12, WD3); p.r(28, 24, 1, 1, GLD); p.r(4, 28, 56, 2, WD); p.save('dollhouse_2x1')
def mannequin():
    p = Sp(1, 1); p.r(15, 18, 2, 9, WD2); p.box(9, 27, 14, 3, WD); p.ell([12, 2, 20, 9], hx('#d8c8a8'))
    p.d.polygon([(9, 9), (23, 9), (21, 24), (11, 24)], fill=OL); p.d.polygon([(10, 10), (22, 10), (20, 23), (12, 23)], fill=hx('#7a1f33'))
    p.r(11, 10, 3, 13, hx('#a02a44')); p.r(11, 17, 10, 1, GLD); p.r(14, 13, 4, 1, CR); p.save('mannequin_1x1')
def mirror():
    p = Sp(1, 2); p.box(5, 3, 22, 56, GLD); p.r(8, 6, 16, 50, hx('#a8c0cc')); p.r(8, 6, 16, 50, hx('#b8d0dc'))
    for k in range(8): p.d.line([(9 + k * 2, 8), (9 + k * 2 - 6, 30)], fill=hx('#e6f2f8'))
    p.r(8, 6, 16, 1, GLD2); p.box(12, 0, 8, 5, GLD); p.box(5, 59, 4, 4, WD); p.box(23, 59, 4, 4, WD); p.save('mirror_1x2')
def sewing():
    p = Sp(1, 1); p.box(3, 12, 26, 8, WD3); p.box(5, 20, 3, 10, hx('#2a2a30')); p.box(24, 20, 3, 10, hx('#2a2a30')); p.r(8, 28, 16, 2, hx('#3a3a44'))
    p.box(8, 5, 14, 8, hx('#1a1a22')); p.r(10, 6, 5, 1, GLL); p.r(20, 5, 2, 9, hx('#6a6a78')); p.ell([20, 13, 26, 19], hx('#b8944f')); p.r(11, 10, 6, 2, hx('#a02a44')); p.save('sewing_1x1')
def washtub():
    p = Sp(1, 1); p.box(3, 10, 26, 18, hx('#8a6a3a')); p.r(4, 12, 24, 5, hx('#a8c8d8')); p.r(4, 12, 24, 1, WH)
    for x in (4, 14, 22): p.r(x, 10, 2, 18, GLD2)
    p.r(11, 8, 10, 2, hx('#6a6a78')); p.save('washtub_1x1')
def coal():
    p = Sp(1, 1); p.d.polygon([(2, 28), (6, 14), (13, 8), (21, 10), (27, 17), (30, 28)], fill=OL); p.d.polygon([(4, 27), (8, 15), (14, 10), (20, 12), (25, 18), (28, 27)], fill=hx('#2a2a30'))
    for x, y in ((9, 18), (15, 13), (19, 20), (13, 24), (23, 23), (7, 25)): p.r(x, y, 3, 2, hx('#4a4a56')); p.p(x, y, hx('#7a7a8a'))
    p.save('coal_1x1')
def cot():
    p = Sp(1, 2); p.box(4, 5, 24, 8, hx('#4a4a54')); p.r(7, 14, 18, 8, CR); p.box(5, 22, 22, 34, hx('#6a5a4a')); p.r(6, 22, 20, 4, hx('#cfc4a8'))
    p.box(4, 55, 24, 6, hx('#4a4a54')); p.r(5, 3, 2, 8, hx('#4a4a54')); p.r(25, 3, 2, 8, hx('#4a4a54')); p.r(5, 58, 2, 5, hx('#2a2a30')); p.r(25, 58, 2, 5, hx('#2a2a30')); p.save('cot_1x2')
def workbench():
    p = Sp(2, 1); p.box(2, 10, 60, 8, WD3); p.box(4, 18, 5, 12, WD2); p.box(55, 18, 5, 12, WD2); p.r(9, 24, 46, 2, WD)
    p.r(8, 6, 8, 4, hx('#9a9aa8')); p.r(12, 3, 2, 4, WD2); p.r(24, 7, 14, 3, hx('#b8b8c8')); p.r(44, 5, 8, 5, hx('#8a5a2a')); p.r(18, 24, 8, 4, hx('#6a6a78')); p.save('workbench_2x1')
def basket():
    p = Sp(1, 1); p.box(5, 12, 22, 16, hx('#b8944f'))
    for y in range(14, 27, 3): p.r(6, y, 20, 1, hx('#8a6a30'))
    for x in range(8, 25, 4): p.r(x, 12, 1, 16, hx('#8a6a30'))
    p.r(6, 8, 20, 5, CR); p.r(9, 6, 14, 3, hx('#a8c8d8')); p.save('basket_1x1')
for f in (kidbed, crib, toybox, rockhorse, dollhouse, mannequin, mirror, sewing, washtub, coal, cot, workbench, basket): f()

# ---------------- 방향 있는 의자 / 안락의자 / 소파 ----------------
# 변형 이름: 'b'(네이비) 뒤에 방향 글자  u=위쪽을 봄(뒷모습) l=왼쪽을 봄 r=오른쪽을 봄.  예) chair_1x1_bu.png
FAB = {'': hx('#9a7658'), 'b': hx('#26385b'), 'g': hx('#4c6250')}
def wood_box(p, x, y, w, h, c=WD3): p.box(x, y, w, h, c)
def chair_up(fab, arm=False):
    p = Sp(1, 1); L = mx(fab, .22); D = mx(fab, -.3)
    if arm: p.box(2, 11, 6, 15, fab); p.box(24, 11, 6, 15, fab); p.r(3, 11, 4, 2, L); p.r(25, 11, 4, 2, L)
    xs = (7, 24) if not arm else (8, 23)
    p.box(9, 2, 14, 8, L)                                  # 앉는 면(뒤쪽에서 보이는 방석)
    p.r(11, 3, 10, 1, mx(L, .3))
    p.box(7, 8, 18, 17, WD)                                # 등받이 뒷면: 목재 틀
    p.box(9, 10, 14, 13, D); p.r(10, 11, 12, 1, mx(D, .25))
    for x in range(11, 22, 3): p.p(x, 21, GLL)             # 징
    p.r(7, 8, 18, 2, WD3); p.r(14, 8, 4, 2, GLD)           # 상단 가로대 + 황동 조각
    p.r(7, 6, 2, 3, GLD); p.r(23, 6, 2, 3, GLD)            # 기둥 꼭대기 장식
    for x in (8, 22): p.box(x, 25, 3, 6, WD2); p.r(x, 29, 3, 2, GLD2)
    return p
def chair_side(fab, arm=False):                            # 오른쪽을 보는 모습(왼쪽은 좌우반전)
    p = Sp(1, 1); L = mx(fab, .22); D = mx(fab, -.3)
    p.box(6, 24, 3, 7, WD2); p.box(22, 24, 3, 7, WD2); p.r(6, 29, 3, 2, GLD2); p.r(22, 29, 3, 2, GLD2)
    p.box(5, 17, 21, 8, WD)                                # 앞치마
    p.box(5, 12, 20, 7, L); p.r(7, 13, 16, 1, mx(L, .3))   # 방석
    p.box(3, 4, 6, 22, WD3); p.box(4, 5, 4, 18, D); p.r(3, 4, 6, 2, GLD)  # 등받이(뒤쪽=왼쪽)
    p.r(5, 2, 2, 3, GLD)
    if arm: p.box(8, 7, 15, 5, WD3); p.box(20, 8, 5, 13, WD3); p.r(21, 9, 3, 2, GLD)  # 팔걸이
    p.im = p.im.transpose(Image.FLIP_LEFT_RIGHT) if False else p.im
    return p
def sofa_up(fab):
    p = Sp(3, 1); L = mx(fab, .2); D = mx(fab, -.3)
    p.box(10, 1, 76, 9, L)
    for x in (10, 36, 62): p.box(x, 1, 24, 9, L); p.r(x + 2, 2, 20, 1, mx(L, .3))
    p.box(4, 9, 88, 19, WD); p.box(7, 11, 82, 14, D); p.r(8, 12, 80, 1, mx(D, .25))
    for x in range(10, 86, 4): p.p(x, 23, GLL)
    p.r(4, 9, 88, 2, WD3); p.box(44, 8, 8, 4, GLD)
    p.box(0, 6, 11, 22, fab); p.box(85, 6, 11, 22, fab); p.r(1, 6, 9, 3, L); p.r(86, 6, 9, 3, L)
    p.r(2, 9, 7, 1, GLD); p.r(87, 9, 7, 1, GLD)
    for x in (3, 88): p.box(x, 27, 5, 4, WD2); p.r(x, 28, 5, 1, GLD2)
    return p
for v, fab in FAB.items():
    for kind, arm in (('chair', False), ('armchair', True)):
        sfx = v
        chair_up(fab, arm).save(f'{kind}_1x1_{sfx}u')
        s_ = chair_side(fab, arm); s_.save(f'{kind}_1x1_{sfx}r')
        im = s_.im.transpose(Image.FLIP_LEFT_RIGHT); im.save(os.path.join(OUT, f'{kind}_1x1_{sfx}l.png'))
    if v: sofa_up(fab).save(f'sofa_3x1_{v}u')

# ---------------- 고급스러운 바닥 타일 ----------------
import random, re
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def lerp(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
def clampc(c): return tuple(max(0, min(255, int(v))) for v in c) + (255,)
GOLD = (196, 160, 92)

def tile_wood(col, v):
    r = random.Random(('w', col, v).__str__()); base = rgb(col)
    rich = lerp(base, (92, 52, 30), .35)                                     # 마호가니 쪽으로 풍부하게
    im = Image.new('RGBA', (32, 32)); px = im.load()
    for row in range(4):                                                     # 폭 8px 널판 4줄, 이음매는 엇갈림
        y0 = row * 8; off = (row * 11 + v * 7) % 32; tone = r.uniform(.84, 1.12)
        joints = [off % 32, (off + 16) % 32]
        for y in range(y0, y0 + 8):
            for x in range(32):
                seg = 0 if ((x - off) % 32) < 16 else 1
                t = tone * (1 if seg == 0 else r.uniform(.9, 1.1) if x == joints[1] else 1) * (1 if seg == 0 else .93)
                c = [rich[i] * t for i in range(3)]
                g = math.sin((x * .5 + row * 3 + seg * 5) * .9) * .035 + r.uniform(-.018, .018)     # 나뭇결
                c = [v_ * (1 + g) for v_ in c]
                if y == y0: c = [v_ * 1.13 for v_ in c]                                           # 윤기(윗선)
                if y == y0 + 7: c = [v_ * .62 for v_ in c]                                        # 이음 그림자
                if x in joints: c = [v_ * .6 for v_ in c]
                px[x, y] = clampc(c)
    return im
def tile_marble(col, v, hall=False):
    r = random.Random(('m', col, v, hall).__str__()); base = rgb(col)
    light = v % 2 == 0
    if hall: c0 = lerp(base, (250, 244, 228), .35) if light else lerp((38, 40, 44), base, .15)
    else: c0 = lerp(base, (252, 247, 236), .30) if light else lerp(base, (112, 92, 78), .42)
    im = Image.new('RGBA', (32, 32)); px = im.load()
    for y in range(32):
        for x in range(32):
            n = (math.sin(x * .21 + y * .13) + math.sin(x * .09 - y * .27 + v * 2)) * .012
            px[x, y] = clampc([c * (1 + n + r.uniform(-.012, .012)) for c in c0])
    vein = lerp(c0, (130, 122, 112) if light else (190, 176, 150), .30)
    for k in range(2):                                                       # 은은한 결 무늬
        x, y = r.uniform(0, 32), r.uniform(0, 32); a = r.uniform(0, 6.28)
        for _ in range(40):
            a += r.uniform(-.5, .5); x += math.cos(a) * .9; y += math.sin(a) * .9
            xi, yi = int(x) % 32, int(y) % 32; px[xi, yi] = clampc(lerp(px[xi, yi][:3], vein, .26))
    edge = lerp(c0, (40, 34, 30), .55)
    for i in range(32):                                                      # 얇은 줄눈 + 안쪽 하이라이트
        for (x, y) in ((i, 0), (0, i), (i, 31), (31, i)): px[x, y] = clampc(edge)
        for (x, y) in ((i, 1), (1, i)):
            if 1 <= i <= 30: px[x, y] = clampc(lerp(px[x, y][:3], (255, 250, 240), .22))
    for (cx, cy) in ((0, 0), (31, 0), (0, 31), (31, 31)):                    # 모서리 황동 마름모 인레이
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                if abs(dx) + abs(dy) <= 2:
                    x, y = (cx + dx) % 32, (cy + dy) % 32
                    px[x, y] = clampc(GOLD if abs(dx) + abs(dy) < 2 else lerp(GOLD, (60, 44, 24), .5))
    return im
def tile_carpet(col, v):
    r = random.Random(('c', col, v).__str__()); base = rgb(col)
    im = Image.new('RGBA', (32, 32)); px = im.load(); lat = lerp(base, (215, 182, 120), .20); dk = lerp(base, (0, 0, 0), .30)
    for y in range(32):
        for x in range(32):
            c = [b * (1 + r.uniform(-.045, .045)) for b in base]                                       # 보풀 질감
            dx, dy = (x % 16) - 8, (y % 16) - 8
            d = abs(dx) + abs(dy)
            if d == 8: c = lerp(c, lat, .55)                                                         # 마름모 격자선
            elif d == 0: c = lerp(c, lat, .85)                                                       # 중심 점
            elif d == 3 and (dx == 0 or dy == 0): c = lerp(c, lat, .40)
            elif d < 8 and d % 2 == 0: c = [v_ * .94 for v_ in c]
            px[x, y] = clampc(c)
    for i in range(0, 32, 16):                                                                       # 가는 수직·수평 골
        for j in range(32): px[(i + 0) % 32, j] = clampc(lerp(px[(i + 0) % 32, j][:3], dk, .25))
    return im
def tile_stone(col, v):
    r = random.Random(('s', col, v).__str__()); base = rgb(col)
    im = Image.new('RGBA', (32, 32)); px = im.load(); grout = lerp(base, (0, 0, 0), .55)
    for row in range(2):
        y0 = row * 16; off = 16 if (row + v) % 2 else 0; tone = r.uniform(.9, 1.1)
        for y in range(y0, y0 + 16):
            for x in range(32):
                bx = (x - off) % 32; blk = 0 if bx < 16 else 1; t = tone * (1 if blk == 0 else r.uniform(.88, 1.1))
                c = [b * t * (1 + r.uniform(-.05, .05)) for b in base]
                if y == y0 or bx % 16 == 0: c = [x_ * .55 for x_ in grout]
                elif y == y0 + 1 or bx % 16 == 1: c = [x_ * 1.12 for x_ in c]
                elif y == y0 + 15: c = [x_ * .75 for x_ in c]
                px[x, y] = clampc(c)
    for _ in range(6):
        x, y = r.randrange(32), r.randrange(32); px[x, y] = clampc(lerp(px[x, y][:3], (20, 20, 24), .45))
    return im
FN = {'0': tile_wood, '1': tile_marble, '2': tile_carpet, '3': tile_stone, '4': lambda c, v: tile_marble(c, v, True)}
n = 0
for fn in sorted(os.listdir(OUT)):
    m = re.match(r'floor_(\d)_([0-9a-f]{6})_(\d)\.png$', fn)
    if not m: continue
    FN[m.group(1)](m.group(2), int(m.group(3))).save(os.path.join(OUT, fn)); n += 1
print('8차 완료: 방향 의자 변형, 새 가구 13종, 고급 바닥 타일', n, '장 새로 그림')
