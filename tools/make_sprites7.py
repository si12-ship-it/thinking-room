# 7차: 캐릭터 새로 그리기(빅토리아풍 소녀 탐정, 1P/2P) + 가구 고풍스러운 후처리(조각 장식·캐브리올 다리·스캘럽 앞치마·아치 상단·황동 징·술 장식·퀼팅)
# 실행: python tools/make_sprites6.py 이후  →  python tools/make_sprites7.py
#  - 몇 번을 돌려도 같은 결과입니다(원본을 assets/sprites/.src7 에 보관하고 항상 거기서 다시 만듭니다).
#  - 1~6차를 다시 돌려 가구가 새로 만들어졌다면, 그 뒤에 7차를 한 번 더 실행하면 됩니다.
import os, re, math, json, hashlib, shutil
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.environ.get('SPRITE_OUT') or os.path.join(ROOT, 'assets', 'sprites')
os.makedirs(OUT, exist_ok=True)


def hx(c, a=255):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (a,)


def mix(c, k):
    return tuple(int(v + (255 - v) * k) if k > 0 else int(v * (1 + k)) for v in c[:3]) + (255,)


OL = hx('#140a06')
BR = hx('#d4a64a'); BRL = hx('#f2d682'); BRD = hx('#8a6a30')
CRM = hx('#efe6d0')

# =====================================================================
#  캐릭터  (28x36 칸, 4방향 × 4프레임: 0=앞 1=뒤 2=왼쪽 3=오른쪽)
# =====================================================================
PAL1 = dict(hd='#3a2210', hm='#5a3418', hl='#7a4a26', hh='#a8703c',
            dr='#7a1f33', dl='#a02a44', dd='#4a1020', rb='#c03a4a', rl='#ee7080', rd='#7a1424',
            ac=BR, bag='#6b4424')
PAL2 = dict(hd='#1c1626', hm='#2e2438', hl='#463a58', hh='#6a5a80',
            dr='#1f3a6a', dl='#3a5c96', dd='#101e3a', rb='#2f9a8a', rl='#7fd8c6', rd='#145048',
            ac=BR, bag='#4a3a24')
SK = hx('#f4d0aa'); SKS = hx('#d8a47e'); BL = hx('#ee9a9a'); EYE = hx('#2a1810'); WH = hx('#ffffff')
LC = hx('#f6efe0'); LCS = hx('#cfc4a8'); BT = hx('#3a2418'); BTL = hx('#6a4630'); ST = hx('#2c2634')
OLC = hx('#1a0e0c')


def draw_cell(d, F, P):
    c = {k: hx(v) if isinstance(v, str) else v for k, v in P.items()}
    im = Image.new('RGBA', (28, 36), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    lf = 1 if F == 1 else -1 if F == 3 else 0

    def R(x, y, w, h, col):
        if w > 0 and h > 0: g.rectangle([x, y, x + w - 1, y + h - 1], fill=col)

    def px(x, y, col): g.point((x, y), fill=col)

    def poly(pts, col): g.polygon(pts, fill=col)

    def bow(cx, cy, big=False):  # 리본 (cx,cy = 매듭 중심)
        s = 3 if big else 2
        R(cx - s - 1, cy - 2, s + 1, 4, c['rb']); R(cx + 1, cy - 2, s + 1, 4, c['rb'])
        R(cx - s - 1, cy - 2, s + 1, 1, c['rl']); R(cx + 1, cy - 2, s + 1, 1, c['rl'])
        R(cx - s - 1, cy + 1, s + 1, 1, c['rd']); R(cx + 1, cy + 1, s + 1, 1, c['rd'])
        R(cx, cy - 1, 1, 3, c['rd']); px(cx, cy - 1, c['rb'])

    def tails(x, y, n=3):
        R(x, y, 1, n, c['rb']); R(x + 2, y, 1, n - 1, c['rd'])

    def legs(front=True):
        for x0, lift in ((9, lf > 0), (15, lf < 0)):
            y = 32 - (2 if lift else 0)
            R(x0, y, 5, 3, BT); R(x0, y, 5, 1, BTL); px(x0 + 4, y + 1, BR)
            R(x0 + 1, y - 2, 3, 2, ST)

    def skirt(back=False):
        poly([(10, 19), (17, 19), (22, 30), (5, 30)], c['dr'])
        poly([(10, 19), (13, 19), (11, 30), (5, 30)], c['dl'])
        for x in (9, 12, 15, 18):  # 주름
            g.line([(10 + (x - 12) // 4 + 2, 22), (x, 29)], fill=c['dd'])
        R(6, 27, 16, 1, c['dd']); R(6, 28, 16, 1, BR)
        for x in range(7, 22, 3): px(x, 28, BRL)
        R(5, 29, 18, 1, LC)
        for x in range(5, 23): px(x, 30, LC if x % 2 == 0 else LCS)

    def hairmass_front():
        g.ellipse([6, 2, 21, 17], fill=c['hm'])

    def satchel(x, y):
        R(x, y, 5, 5, hx(P['bag'])); R(x, y, 5, 1, mix(hx(P['bag']), .35)); R(x, y + 4, 5, 1, mix(hx(P['bag']), -.35))
        R(x + 2, y + 1, 1, 2, BR)

    if d == 0:  # ----- 앞 -----
        legs(); skirt()
        poly([(9, 16), (18, 16), (17, 22), (10, 22)], c['dr']); R(10, 17, 2, 5, c['dl'])
        R(9, 21, 10, 2, BR); R(9, 21, 10, 1, BRL); R(9, 22, 10, 1, BRD)
        R(11, 15, 6, 2, LC); px(10, 16, LC); px(17, 16, LC); R(11, 16, 6, 1, LCS)
        bow(14, 17); R(13, 18, 2, 1, c['rd'])
        R(13, 19, 2, 1, BRL); px(13, 20, BR); px(14, 20, BR)
        g.line([(10, 17), (18, 24)], fill=hx(P['bag']))  # 가방끈
        satchel(20, 23)
        a = lf  # 팔 흔들림
        for x, s in ((5, -a), (18, a)):  # 소매 + 커프스 + 손
            R(x, 16, 5, 4, c['dr']); R(x, 16, 5, 1, c['dl']); R(x + 3, 18, 2, 2, c['dd'])
            R(x + 1, 20 + s, 3, 5, c['dr']); R(x + 1, 20 + s, 1, 5, c['dl'])
            R(x, 25 + s, 5, 2, LC); px(x, 26 + s, LCS); px(x + 4, 26 + s, LCS)
            R(x + 1, 27 + s, 3, 2, SK); R(x + 1, 28 + s, 3, 1, SKS)
        R(6, 9, 3, 13, c['hm']); R(19, 9, 3, 13, c['hm'])  # 어깨 앞으로 내려온 머리
        R(6, 9, 1, 13, c['hd']); R(21, 9, 1, 13, c['hd']); R(7, 10, 1, 8, c['hl']); R(19, 10, 1, 8, c['hl'])
        g.ellipse([6, 2, 21, 17], fill=c['hm'])
        g.ellipse([8, 5, 19, 16], fill=SK)
        g.pieslice([8, 5, 19, 16], 30, 150, fill=SK)
        # 앞머리 (옆으로 쓸어넘김)
        poly([(7, 11), (7, 5), (9, 2), (18, 2), (21, 5), (20, 11), (18, 8), (14, 6), (11, 8)], c['hm'])
        poly([(9, 9), (9, 6), (11, 4), (14, 5), (11, 7)], c['hl'])
        R(12, 3, 3, 1, c['hh']); px(16, 4, c['hh']); px(10, 5, c['hh'])
        px(8, 12, c['hm']); px(19, 12, c['hm'])
        R(10, 9, 2, 1, c['hd']); R(16, 9, 2, 1, c['hd'])  # 눈썹
        R(10, 10, 2, 3, EYE); R(16, 10, 2, 3, EYE); px(10, 10, WH); px(16, 10, WH); px(11, 12, hx('#6a4a60')); px(17, 12, hx('#6a4a60'))
        R(9, 13, 2, 1, BL); R(17, 13, 2, 1, BL); px(14, 12, SKS); R(13, 14, 2, 1, hx('#b4584e'))
        bow(21, 4, True); tails(20, 7); px(22, 8, c['rb'])
    elif d == 1:  # ----- 뒤 -----
        legs(); skirt(True)
        poly([(9, 16), (18, 16), (17, 22), (10, 22)], c['dr']); R(9, 21, 10, 2, BR); R(9, 21, 10, 1, BRL)
        bow(14, 23, True); tails(11, 25, 4); tails(15, 25, 3)
        g.line([(18, 17), (10, 24)], fill=hx(P['bag'])); satchel(3, 23)
        a = lf
        for x, s in ((5, a), (18, -a)):
            R(x, 16, 5, 4, c['dr']); R(x, 16, 5, 1, c['dl'])
            R(x + 1, 20 + s, 3, 5, c['dr']); R(x, 25 + s, 5, 2, LC); R(x + 1, 27 + s, 3, 2, SK)
        g.ellipse([6, 2, 21, 18], fill=c['hm'])
        g.rounded_rectangle([7, 9, 20, 25], radius=4, fill=c['hm'])
        R(7, 9, 1, 15, c['hd']); R(20, 9, 1, 15, c['hd']); R(10, 24, 8, 1, c['hd'])
        R(11, 4, 2, 17, c['hl']); R(16, 7, 1, 14, c['hl']); R(9, 8, 1, 12, c['hd']); R(14, 6, 1, 16, c['hd'])
        R(12, 4, 1, 4, c['hh']); px(11, 12, c['hh']); px(16, 9, c['hh'])
        bow(21, 4, True); tails(20, 7); px(22, 8, c['rb'])
    else:  # ----- 오른쪽 옆모습 (왼쪽은 좌우반전) -----
        # 다리
        for k, (x0, lift) in enumerate(((11 + 3 * lf, lf < 0), (11 - 3 * lf, lf > 0))):
            y = 32 - (1 if lift else 0)
            R(x0, y, 6, 3, BT); R(x0, y, 5, 1, BTL); px(x0 + 5, y + 1, BT); px(x0 + 3, y + 1, BR)
            R(x0 + 1, y - 2, 3, 2, ST)
        poly([(11, 19), (16, 19), (21, 30), (6, 30)], c['dr']); poly([(11, 19), (13, 19), (9, 30), (6, 30)], c['dl'])
        for x in (10, 13, 16): g.line([(12, 22), (x, 29)], fill=c['dd'])
        R(6, 27, 15, 1, c['dd']); R(6, 28, 15, 1, BR); R(5, 29, 17, 1, LC)
        for x in range(5, 22): px(x, 30, LC if x % 2 == 0 else LCS)
        satchel(6, 23); g.line([(12, 17), (10, 24)], fill=hx(P['bag']))
        poly([(10, 16), (16, 16), (16, 22), (11, 22)], c['dr']); R(10, 21, 7, 2, BR); R(10, 21, 7, 1, BRL)
        R(15, 15, 3, 2, LC); bow(17, 18); px(16, 19, BRL)
        # 팔 (앞뒤로 흔들림)
        sw = lf * 2
        R(11, 16, 4, 4, c['dr']); R(11, 16, 4, 1, c['dl'])
        R(12 + sw, 20, 3, 5, c['dr']); R(11 + sw, 25, 4, 2, LC); R(12 + sw, 27, 3, 2, SK); px(14 + sw, 28, SKS)
        # 머리
        g.ellipse([5, 2, 19, 17], fill=c['hm'])
        R(5, 8, 8, 17, c['hm']); R(5, 8, 1, 14, c['hd']); R(7, 9, 1, 14, c['hl']); R(9, 12, 1, 11, c['hd'])
        g.ellipse([10, 5, 20, 16], fill=SK)
        px(20, 11, SK); px(21, 11, SK); px(21, 12, SKS)  # 코
        poly([(9, 11), (9, 5), (11, 2), (18, 2), (20, 5), (20, 8), (17, 7), (13, 6), (11, 9)], c['hm'])
        poly([(10, 8), (11, 4), (14, 4), (12, 7)], c['hl']); R(13, 3, 3, 1, c['hh'])
        px(12, 11, SKS); R(16, 8, 3, 1, c['hd'])
        R(16, 10, 2, 3, EYE); px(16, 10, WH); px(17, 12, hx('#6a4a60'))
        R(14, 13, 2, 1, BL); R(19, 14, 2, 1, hx('#b4584e'))
        bow(8, 4, True); tails(7, 7); px(9, 8, c['rb'])
    # 외곽선
    src = im.load(); out = im.copy(); o = out.load()
    for y in range(36):
        for x in range(28):
            if src[x, y][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < 28 and 0 <= yy < 36 and src[xx, yy][3] > 200:
                        o[x, y] = OLC; break
    return out


def make_player(P, name):
    sheet = Image.new('RGBA', (112, 144), (0, 0, 0, 0))
    for d in range(4):
        for F in range(4):
            if d == 2:
                cell = draw_cell(3, F, P).transpose(Image.FLIP_LEFT_RIGHT)
            else:
                cell = draw_cell(d, F, P)
            sheet.paste(cell, (F * 28, d * 36))
    sheet.save(os.path.join(OUT, name))


# =====================================================================
#  가구 (원본 스프라이트 위에 고풍스러운 디테일을 덧그림)
# =====================================================================
class Pen:
    def __init__(s, im):
        s.im = im; s.p = im.load(); s.W, s.H = im.size

    def op(s, x, y): return 0 <= x < s.W and 0 <= y < s.H and s.p[x, y][3] > 0

    def put(s, x, y, c, over=False):
        if 0 <= x < s.W and 0 <= y < s.H and (over or s.p[x, y][3] > 0): s.p[x, y] = c

    def rect(s, x, y, w, h, c, over=False):
        for j in range(h):
            for i in range(w): s.put(x + i, y + j, c, over)

    def clear(s, x, y): 
        if 0 <= x < s.W and 0 <= y < s.H: s.p[x, y] = (0, 0, 0, 0)

    def outline_new(s, region):  # region 주변의 새 가장자리에 외곽선
        x0, y0, x1, y1 = region
        for y in range(max(0, y0), min(s.H, y1 + 1)):
            for x in range(max(0, x0), min(s.W, x1 + 1)):
                if s.p[x, y][3] == 0 and any(s.op(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    s.p[x, y] = OL


def bbox(p):
    xs = [x for y in range(p.H) for x in range(p.W) if p.p[x, y][3] > 0]
    ys = [y for y in range(p.H) for x in range(p.W) if p.p[x, y][3] > 0]
    return min(xs), min(ys), max(xs), max(ys)


def is_blue(c):
    r, g, b, a = c
    return a > 0 and b > r + 18 and b >= g and r < 90


def nails(p, x0, x1, y, step=3):
    for x in range(x0, x1 + 1, step): p.put(x, y, BRL); p.put(x, y + 1, BRD)


def fringe(p, x0, x1, y):
    for x in range(x0, x1 + 1):
        p.put(x, y, BR if x % 2 == 0 else BRD, True); p.put(x, y + 1, BRD if x % 2 == 0 else mix(BRD, -.3), True)
        if x % 2 == 0: p.put(x, y + 2, OL, True)
    for x in range(x0, x1 + 1, 2): p.put(x, y + 2, BRD, True)


def bead(p, x0, x1, y, step=2):
    for x in range(x0, x1 + 1):
        p.put(x, y, BRL if (x - x0) % step == 0 else BRD)


def dentil(p, x0, x1, y, h=2, col=None):
    col = col or hx('#2a1608')
    for x in range(x0, x1 + 1, 4): p.rect(x, y, 2, h, col)


def rosette(p, cx, cy):
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)): p.put(cx + dx, cy + dy, BR)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): p.put(cx + dx, cy + dy, BRD)
    p.put(cx, cy, BRL)


def shell(p, cx, y, half=4):
    for k in range(half):
        w = half - k
        p.rect(cx - w, y + k, 2 * w + 1, 1, BR if k % 2 == 0 else BRD)
    for k in range(half): p.put(cx, y + k, BRL)
    p.put(cx, y, BRL)


def ball_foot(p, cx, y):
    p.rect(cx - 1, y, 3, 3, hx('#4a2812'), True); p.put(cx, y, BRL, True); p.put(cx - 1, y + 2, OL, True); p.put(cx, y + 2, OL, True); p.put(cx + 1, y + 2, OL, True)
    p.put(cx - 2, y + 1, OL, True); p.put(cx + 2, y + 1, OL, True)


def tuft(p, step=6, mask=None):  # 단추 누빔 : 파란 천 위에 황동 단추 + 마름모 주름선
    pts = []
    for y in range(2, p.H - 2, step):
        for x in range(2 + ((y // step) % 2) * (step // 2), p.W - 2, step):
            if all(is_blue(p.p[x + dx, y + dy]) if 0 <= x + dx < p.W and 0 <= y + dy < p.H else False for dx in (-2, -1, 0, 1, 2) for dy in (-1, 0, 1)):
                pts.append((x, y))
    for x, y in pts:
        c = p.p[x, y]; dk = mix(c, -.35)
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): p.put(x + dx, y + dy, dk)
        p.put(x, y, BRL)


def quilt(p, step=8):  # 퀼팅 마름모 + 황동 점
    for y in range(p.H):
        for x in range(p.W):
            if is_blue(p.p[x, y]) and ((x + y) % step == 0 or (x - y) % step == 0):
                c = p.p[x, y]; p.p[x, y] = mix(c, .22) if (x + y) % step == 0 and (x - y) % step == 0 else mix(c, .12)
    for y in range(0, p.H, step):
        for x in range(0, p.W, step):
            if x < p.W and y < p.H and is_blue(p.p[x, y]) and (x // step + y // step) % 2 == 0: p.put(x, y, BRL)


def leg_runs(p):
    """바닥 쪽 다리: (x0,x1,윗y) 목록"""
    y = p.H - 1
    while y > 0 and not any(p.op(x, y) for x in range(p.W)): y -= 1
    runs = []; x = 0
    while x < p.W:
        if p.op(x, y):
            x0 = x
            while x < p.W and p.op(x, y): x += 1
            runs.append([x0, x - 1])
        else: x += 1
    if len(runs) < 2 or len(runs) > 6: return [], y
    top = y
    while top > max(0, y - 9):
        n = 0; x = 0
        while x < p.W:
            if p.op(x, top - 1):
                n += 1
                while x < p.W and p.op(x, top - 1): x += 1
            else: x += 1
        if n != len(runs): break
        top -= 1
    return [(a, b, top) for a, b in runs], y


def cabriole(p, runs, ybot, brass=True):
    """곧은 다리 → 무릎이 부풀고 발목이 가는 캐브리올 다리 + 공/발톱 발"""
    mid = p.W / 2
    for x0, x1, top in runs:
        w = x1 - x0 + 1; L = ybot - top + 1
        if L < 6 or w > 6: continue
        col = p.p[(x0 + x1) // 2, min(ybot - 1, top + 1)]
        hi = mix(col, .3); lo = mix(col, -.3)
        for y in range(top, ybot + 1):
            for x in range(x0 - 2, x1 + 3): p.clear(x, y)
        sg = -1 if (x0 + x1) / 2 < mid else 1; cx = (x0 + x1) / 2
        for y in range(top, ybot - 2):
            t = (y - top) / max(1, (ybot - 3 - top))
            ox = sg * 1.6 * math.sin(math.pi * min(1, t * 1.15)); wd = 4 if t < .35 else 3 if t < .75 else 2
            a = int(round(cx + ox - wd / 2 + .4))
            for i in range(wd): p.put(a + i, y, col if i not in (0,) else hi, True)
            p.put(a + wd - 1, y, lo, True); p.put(a - 1, y, OL, True); p.put(a + wd, y, OL, True)
            if t < .22: p.put(a + wd // 2, y, BR if brass else hi, True)  # 무릎 장식
        fx = int(round(cx + sg * .3))
        p.rect(fx - 2, ybot - 2, 5, 3, col, True); p.rect(fx - 2, ybot - 2, 5, 1, hi, True)
        for x in range(fx - 3, fx + 3): p.put(x, ybot + 1, OL, True) if ybot + 1 < p.H else None
        p.put(fx - 3, ybot - 1, OL, True); p.put(fx + 3, ybot - 1, OL, True); p.put(fx - 3, ybot, OL, True); p.put(fx + 3, ybot, OL, True)
        p.put(fx, ybot - 2, BRL, True)


def scallop_apron(p, runs, drop=3, col=None):
    """다리 사이 앞치마(에이프런)에 조각된 스캘럽 + 황동 점"""
    if len(runs) < 2: return
    xa = runs[0][1] + 1; xb = runs[-1][0] - 1; y = runs[0][2]
    if xb - xa < 8: return
    col = col or p.p[(xa + xb) // 2, max(0, y - 1)]
    n = max(1, (xb - xa + 1) // 16); seg = (xb - xa + 1) / n
    for k in range(n):
        s0 = int(xa + k * seg); s1 = int(xa + (k + 1) * seg) - 1; cx = (s0 + s1) / 2; hw = (s1 - s0) / 2
        for x in range(s0, s1 + 1):
            dep = int(round(drop * math.sqrt(max(0, 1 - ((x - cx) / (hw + .5)) ** 2))))
            for j in range(dep + 1):
                if y + j < p.H:
                    p.put(x, y + j, OL if j == dep else (mix(col, .2) if j == 0 else col), True)
        p.put(int(cx), y + 1, BRL, True)


def short_feet(p, runs):
    for x0, x1, top in runs:
        cx = (x0 + x1) // 2; ball_foot(p, cx, p.H - 3)


# ---- 종류별 ----
def f_sofa(p):
    W, H = p.W, p.H
    shell(p, W // 2, 0, 4)
    for cx in (5, W - 6): rosette(p, cx, 13)
    nails(p, 12, W - 13, 26, 3); fringe(p, 12, W - 13, 28)
    for cx in (4, W - 5): ball_foot(p, cx, H - 4)
    tuft(p, 7)


def f_armchair(p):
    W, H = p.W, p.H
    shell(p, W // 2, 0, 3); nails(p, 9, W - 10, 26, 3); fringe(p, 9, W - 10, 28)
    for cx in (3, W - 4): ball_foot(p, cx, H - 4)
    tuft(p, 6)


def f_chair(p):
    x0, y0, x1, y1 = bbox(p)
    for x in (x0 + 1, x1 - 1): p.put(x, y0, BRL); p.put(x, y0 + 1, BR)
    bead(p, x0 + 3, x1 - 3, y0 + 2, 2); tuft(p, 6)
    r, yb = leg_runs(p)
    if r: cabriole(p, r, yb)


def f_bench(p):
    W, H = p.W, p.H
    bead(p, 4, W - 5, 2, 2); nails(p, 4, W - 5, 13, 3)
    r, yb = leg_runs(p)
    if r: cabriole(p, r, yb); scallop_apron(p, r, 2)


def f_table(p, cloth):
    W, H = p.W, p.H
    r, yb = leg_runs(p)
    if cloth:
        bead(p, 3, W - 4, 2, 2)
        for x in range(6, W - 5, 8): 
            p.put(x, 22, BR, True); p.put(x, 23, BRD, True); p.put(x, 24, BRL, True)
        if r: cabriole(p, r, yb)
        return
    if r:
        top = r[0][2]
        c = p.p[3, 5] if p.op(3, 5) else hx('#8a5430'); dk = mix(c, -.38)
        for x in range(3, W - 3): p.put(x, 3, dk); p.put(x, max(4, top - 4), dk)
        for y in range(3, max(4, top - 4)): p.put(3, y, dk); p.put(W - 4, y, dk)
        for cx, cy in ((3, 3), (W - 4, 3), (3, max(4, top - 4)), (W - 4, max(4, top - 4))): p.put(cx, cy, BRL)
        dentil(p, 2, W - 3, top - 1, 1, mix(c, -.45))
        cabriole(p, r, yb); scallop_apron(p, r, 3)


def f_desk(p):
    W, H = p.W, p.H
    r, yb = leg_runs(p)
    bead(p, 2, W - 3, 5, 3)
    if r:
        dentil(p, 3, W - 4, r[0][2] - 1, 1)
        if yb - r[0][2] >= 6: cabriole(p, r, yb)
        else: short_feet(p, r)
        scallop_apron(p, r, 2)


def f_dresser(p):
    W, H = p.W, p.H
    r, yb = leg_runs(p)
    for y in range(7, H - 6):
        pass
    bead(p, 3, W - 4, 11, 2)
    if r:
        dentil(p, 3, W - 4, r[0][2] - 1, 1)
        short_feet(p, r); scallop_apron(p, r, 2)


def arch_top(p, depth):
    W = p.W; cx = (W - 1) / 2
    for x in range(W):
        cut = int(round(depth * ((abs(x - cx) / cx) ** 2)))
        for y in range(cut):
            p.clear(x, y)
    p.outline_new((0, 0, W - 1, depth + 1))
    for x in range(W):
        for y in range(0, depth + 3):
            if p.op(x, y):
                if y == 0 or not p.op(x, y - 1) or p.p[x, y - 1] == OL: pass
                break
    p.put(int(cx), 0, BRL); p.put(int(cx) + 1, 0, BR)


def f_shelf(p):
    W, H = p.W, p.H
    bead(p, 2, W - 3, 1, 2); dentil(p, 2, W - 3, 5, 1)
    if W >= 60: arch_top(p, 4); shell(p, W // 2, 1, 3)
    for x in (3, W - 4): rosette(p, x, 3)
    dentil(p, 2, W - 3, H - 4, 1)
    nails(p, 3, W - 4, H - 2, 4)


def f_ward(p):
    W, H = p.W, p.H
    arch_top(p, 3); bead(p, 2, W - 3, 3, 2); dentil(p, 2, W - 3, 6, 1)
    shell(p, W // 2, 1, 3)
    for y in (H - 14, 24):
        pass
    rosette(p, W // 2 - 4, 30); rosette(p, W // 2 + 4, 30)
    p.put(W // 2, H // 2, BRL); p.put(W // 2, H // 2 + 1, OL)
    r, yb = leg_runs(p)
    if r: short_feet(p, r)


def f_cabinet(p):
    W, H = p.W, p.H
    bead(p, 2, W - 3, 3, 2); dentil(p, 2, W - 3, 6, 1); shell(p, W // 2, 1, 4)
    for x in range(10, W - 9, 11):  # 유리 격자(창살)
        for y in range(10, 38):
            if p.op(x, y) and p.p[x, y][2] > 150: p.put(x, y, BRL)
    for y in range(18, 38, 9):
        for x in range(8, W - 8):
            if p.op(x, y) and p.p[x, y][2] > 150: p.put(x, y, BRL)
    r, yb = leg_runs(p)
    if r: short_feet(p, r); scallop_apron(p, r, 2)


def f_clock(p):
    W, H = p.W, p.H
    x0, y0, x1, y1 = bbox(p)
    shell(p, W // 2, y0 + 1, 2); p.put(W // 2, y0, BRL); p.put(W // 2 - 1, y0, BR); p.put(W // 2 + 1, y0, BR)
    for y in range(y0 + 12, y1 - 3, 3): p.put(x0 + 1, y, BRD); p.put(x1 - 1, y, BRD)


def f_piano(p):
    W, H = p.W, p.H
    bead(p, 3, W - 4, 3, 2)
    r, yb = leg_runs(p)
    if r:
        cabriole(p, r, yb); scallop_apron(p, r, 3)
    for cx in (W // 2 - 20, W // 2 + 20): rosette(p, cx, 8)


def f_bed(p):
    W, H = p.W, p.H
    quilt(p, 8)
    for cx in (3, W - 4): ball_foot(p, cx, H - 3)
    for x in range(4, W - 4, 3): p.put(x, 5, BRL)
    nails(p, 6, W - 7, H - 7, 3)


def f_fire(p):
    W, H = p.W, p.H
    x0, y0, x1, y1 = bbox(p)
    dentil(p, x0 + 1, x1 - 1, y0 + 3, 1); bead(p, x0 + 1, x1 - 1, y0 + 2, 2)


def f_trunk(p):
    W, H = p.W, p.H
    for x in range(3, W - 3, 4): p.put(x, 3, BRL); p.put(x, H - 4, BRL)
    for y in range(4, H - 4, 3): p.put(3, y, BRL); p.put(W - 4, y, BRL)
    for cx, cy in ((3, 3), (W - 4, 3), (3, H - 4), (W - 4, H - 4)): rosette(p, cx, cy)


def f_chand(p):
    W, H = p.W, p.H
    cx = W // 2
    for k, y in enumerate(range(H - 8, H - 1)):
        w = 2 - abs(k - 2) // 2 if k < 5 else 1
        p.rect(cx - max(0, w - 1), y, max(1, 2 * w - 1), 1, hx('#cfe6f6') if k % 2 == 0 else hx('#ffffff'), True)
    p.put(cx, H - 1, hx('#8fb8d8'), True)
    for x in range(6, W - 5, 6): p.put(x, H - 6, hx('#cfe6f6'), True)


def f_lamp(p):
    W, H = p.W, p.H
    x0, y0, x1, y1 = bbox(p)
    for x in range(x0 + 1, x1, 2): p.put(x, y0 + 11, BRL, True); p.put(x, y0 + 12, BRD, True)


def f_billiard(p):
    W, H = p.W, p.H
    r, yb = leg_runs(p)
    for k in range(1, 8):
        x = W * k // 8; p.put(x, 2, BRL); p.put(x, 3, BRL); p.put(x - 1, 3, BR); p.put(x + 1, 3, BR)
    if r:
        top = r[0][2]
        for k in range(1, 8): x = W * k // 8; p.put(x, top - 3, BRL)
        scallop_apron(p, r, 3); dentil(p, 2, W - 3, top - 1, 1)
        for x0, x1, t in r:
            for y in range(t + 2, yb, 4): p.rect(x0, y, x1 - x0 + 1, 1, BR)
            ball_foot(p, (x0 + x1) // 2, yb - 2)


def f_counter(p):
    W, H = p.W, p.H
    dentil(p, 2, W - 3, 13, 1)


def f_harp(p):
    x0, y0, x1, y1 = bbox(p)
    for y in range(y0 + 4, y1 - 6, 4): p.put(x1 - 3, y, BRL)


RULES = [('armchair', f_armchair), ('sofa', f_sofa), ('chair', f_chair), ('bench', f_bench),
         ('desk', f_desk), ('dresser', f_dresser), ('shelf', f_shelf), ('ward', f_ward), ('cabinet', f_cabinet),
         ('clock', f_clock), ('piano', f_piano), ('bed', f_bed), ('fire', f_fire), ('trunk', f_trunk),
         ('chand', f_chand), ('lamp', f_lamp), ('billiard', f_billiard), ('counter', f_counter), ('harp', f_harp)]


def decorate(fn, im):
    base = fn[:-4]; p = Pen(im)
    if base.startswith('table_'):
        f_table(p, base.endswith(('_b', '_g')))
        return True
    for pre, f in RULES:
        if base.startswith(pre + '_') or base == pre:
            f(p); return True
    return False


def main():
    src = os.path.join(OUT, '.src7'); os.makedirs(src, exist_ok=True)
    meta_fp = os.path.join(src, 'meta.json')
    meta = json.load(open(meta_fp)) if os.path.exists(meta_fp) else {}
    n = 0
    for fn in sorted(os.listdir(OUT)):
        if not fn.endswith('.png') or fn.startswith(('player', 'floor_', 'rug_', 'wall', 'door_', 'window', 'art_', 'paint_', 'stair', 'hatch', 'sconce')):
            continue
        base = fn[:-4]
        if re.search(r'_[bg]?[ulr]$', base): continue   # 8차에서 만든 방향 있는 의자·소파는 건너뜀
        if not (base.startswith('table_') or any(base.startswith(pre + '_') or base == pre for pre, _ in RULES)): continue
        fp = os.path.join(OUT, fn); bk = os.path.join(src, fn)
        cur = hashlib.md5(open(fp, 'rb').read()).hexdigest()
        if not os.path.exists(bk) or meta.get(fn) != cur:  # 새로 생성된 원본이면 백업 갱신
            shutil.copy(fp, bk)
        im = Image.open(bk).convert('RGBA')
        if decorate(fn, im):
            im.save(fp); meta[fn] = hashlib.md5(open(fp, 'rb').read()).hexdigest(); n += 1
    json.dump(meta, open(meta_fp, 'w'))
    make_player(PAL1, 'player.png'); make_player(PAL2, 'player2.png')
    print('7차 완료: 캐릭터(1P·2P) 새로 그림, 가구', n, '개 고풍스럽게 다듬음')


if __name__ == '__main__':
    main()
