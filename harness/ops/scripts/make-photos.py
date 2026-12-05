#!/usr/bin/env python3
# v11 합성 사진 v2 (갈래 B, 2026-12-03) — 품목마다 1~3장(materials_data.ITEMS), 아래 띠에 품목·이름·필지·찍은 때·n/N.
# 한 품목의 사진은 같은 건물·시설(품목 id로 정한 씨앗)을 넓게 1장 + 가까이(2배) 1~2장. 바람 자국(지붕 판 빠짐·간판 찢김·
# 유리 깨짐·차양 찢김·외벽 판 떨어짐·크레인 붐 꺾임·울타리 쓰러짐·잔교 비틀림)과 물 자국(벽의 갈색 줄 + 얼룩 + 접이 자, 10 cm마다 숫자)이
# 판단을 가른다. 약관 기준은 '벽 물 자국 30 cm 넘으면 물' — 자를 가까이 찍은 사진에서 10 cm 단위로 읽힌다.
#   품목 사진 95(private/{c-nadia,m-lan,v-nikola}/photos/) · Hotel Kaap 지하 2019-11-23 넷(private/m-stefan/photos/KAAP-1911-0n.jpg —
#   바래고 흐린 옛 사진, 띠와 오른쪽 아래 카메라 날짜에 2019) · Selin 2019 지침 예시 넷(private/f-selin/examples/) ·
#   폭풍 전 사진: Yutong 상인회 여름 안내 2025 여덟(private/m-yutong/summer-guide-2025/ — 같은 가게의 전후 비교) ·
#   Nikola 2025 점검 사진 셋(private/v-nikola/inspection-2025/). 옛 위키 zip 안의 2023·2024 사진 둘은 make-zip-docx.py가
#   이 파일의 render_before()로 만든다. 640×420 JPEG. 다시 돌리면 덮어씀(씨앗 고정 — 돌릴 때마다 같음).
# usage: python3 -I make-photos.py
import math, os, random, sys, zlib
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from materials_data import ITEMS
M = os.path.dirname(os.path.dirname(HERE))
W, H, BAND = 640, 420, 34
SW, SH = 1280, 2 * (H - BAND)          # 2배로 그린 장면(넓은 사진 = 반으로 줄임, 가까운 사진 = 640×386 잘라냄)
GY = SH - 42                           # 땅(길·부두) 줄
PPC = 1.8                              # 2배 장면에서 1 cm = 1.8 px (자 120 cm = 216 px)
_F = {}
FONTS = ('/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Helvetica.ttc', '/Library/Fonts/Arial Unicode.ttf')   # é·ö 가 있는 글꼴(기본 글꼴엔 없음)
def font(n):
    if n not in _F:
        for fp in FONTS:
            if os.path.exists(fp): _F[n] = ImageFont.truetype(fp, n); break
        else: _F[n] = ImageFont.load_default(size=n)
    return _F[n]
def seed(*parts): return zlib.crc32('|'.join(map(str, parts)).encode())
def dk(c, k=30): return tuple(max(0, v - k) for v in c)
def lt(c, k=30): return tuple(min(255, v + k) for v in c)

SKY = {'storm': (146, 158, 170), 'before': (152, 192, 228), 'old': (168, 160, 140)}
WALLS = [(206, 200, 188), (178, 92, 70), (222, 214, 170), (196, 198, 200), (150, 160, 150), (230, 228, 220)]
SIGNC = [(30, 90, 60), (25, 55, 110), (120, 30, 35), (40, 40, 45), (150, 90, 20)]
STRIPES = [((200, 40, 40), (240, 240, 235)), ((30, 100, 160), (240, 240, 235)), ((40, 120, 70), (235, 230, 210))]

class Scene:
    def __init__(self, sky):
        self.im = Image.new('RGB', (SW, SH), sky); self.d = ImageDraw.Draw(self.im)
        self.focus = {}; self.lines = []   # 물 자국: (x0, x1, y_ground) 마다 나중에 그림
        self.ruler = None                  # (x, y_ground)
    def street(self, quay=False):
        c = (122, 122, 116) if quay else (98, 98, 94)
        self.d.rectangle([0, GY, SW, SH], fill=c)
        if not quay: self.d.rectangle([0, GY, SW, GY + 6], fill=(150, 150, 145))
    def water(self, y0, y1=SH):
        self.d.rectangle([0, y0, SW, y1], fill=(62, 82, 102))
        for k in range(12): self.d.line([k * 110, y0 + 14 + (k % 3) * 9, k * 110 + 60, y0 + 14 + (k % 3) * 9], fill=(90, 110, 130), width=2)

def text_c(d, box, s, size, fill):
    f = font(size); b = d.textbbox((0, 0), s, font=f)
    d.text(((box[0] + box[2] - (b[2] - b[0])) // 2, (box[1] + box[3] - (b[3] - b[1])) // 2 - b[1]), s, font=f, fill=fill)

def sign_board(sc, box, s, color, torn=False, r=None):
    d = sc.d
    d.rectangle(box, fill=color, outline=dk(color, 40), width=2)
    size = max(16, min(34, int((box[3] - box[1]) * 0.62)))
    while size > 14 and d.textbbox((0, 0), s, font=font(size))[2] > box[2] - box[0] - 20: size -= 2
    text_c(d, box, s, size, (240, 240, 235))
    if torn:   # 오른쪽 반이 뜯겨 비스듬히 매달림
        mx = (box[0] + box[2]) // 2 + sc.rd.randint(-30, 30)
        d.rectangle([mx, box[1] - 2, box[2] + 2, box[3] + 2], fill=sc.wall_at)
        d.polygon([(mx, box[1]), (box[2], box[1] + 70), (box[2] - 18, box[3] + 92), (mx - 6, box[3])], fill=color, outline=dk(color, 40))
        d.line([mx, box[1], mx + 8, box[3]], fill=(60, 50, 40), width=3)
        sc.focus.setdefault('wind1', ((box[0] + box[2]) // 2, box[3] + 30))

def window(sc, box, broken=False, glass=(170, 195, 215), frame=(60, 60, 60)):
    d = sc.d
    d.rectangle(box, fill=glass, outline=frame, width=3)
    if broken:
        x0, y0, x1, y1 = box
        d.polygon([(x0 + 8, y0 + 8), ((x0 + x1) // 2, y0 + 20), (x1 - 12, (y0 + y1) // 2), ((x0 + x1) // 2 + 10, y1 - 10), (x0 + 14, y1 - 22)], fill=(35, 38, 42))
        for a, b in (((x0 + x1) // 2, y0 + 20), (x1 - 12, (y0 + y1) // 2), (x0 + 14, y1 - 22)):
            d.line([((x0 + x1) // 2, (y0 + y1) // 2), (a, b)], fill=(220, 225, 230), width=2)
        sc.focus.setdefault('wind2', ((x0 + x1) // 2, (y0 + y1) // 2))

def roof(sc, x0, x1, top, kind, color, damaged, peak_h):
    d = sc.d; r = sc.rd
    if kind == 'gable':
        peak = top - peak_h
        d.polygon([(x0 - 22, top), ((x0 + x1) // 2, peak), (x1 + 22, top)], fill=color, outline=dk(color, 50))
        for k in range(1, 6):   # 기와 줄
            y = top - (top - peak) * k // 6; half = (x1 - x0 + 44) * (6 - k) // 12
            d.line([((x0 + x1) // 2 - half, y), ((x0 + x1) // 2 + half, y)], fill=dk(color, 25), width=2)
        if damaged:
            for k in range(r.randint(3, 5)):
                cx = r.randint(x0 + 60, x1 - 60); cy = top - r.randint(18, max(20, (top - peak) - 40))
                w = r.randint(40, 80)
                d.polygon([(cx - w, cy + 12), (cx, cy - 20), (cx + w // 2, cy - 8), (cx + w // 3, cy + 18)], fill=sc.sky)
                d.line([(cx - w + 6, cy + 10), (cx + w // 3, cy - 2)], fill=(90, 60, 40), width=3)   # 드러난 서까래
            sc.focus.setdefault('wind1', ((x0 + x1) // 2, top - 40))
    else:   # 평지붕 + 처마 판
        d.rectangle([x0 - 10, top - 22, x1 + 10, top], fill=color, outline=dk(color, 50))
        if damaged:
            for k in range(r.randint(2, 4)):
                cx = r.randint(x0 + 40, x1 - 120)
                d.rectangle([cx, top - 22, cx + r.randint(60, 120), top], fill=sc.sky)
            hx = r.randint(x0 + 100, x1 - 200)
            d.polygon([(hx, top), (hx + 150, top + 6), (hx + 140, top + 70), (hx + 10, top + 30)], fill=dk(color, 10), outline=dk(color, 60))  # 매달린 판
            sc.focus.setdefault('wind1', (hx + 70, top + 20))

def ruler(sc, x, gy):
    d = sc.d; top = gy - 120 * PPC
    d.rectangle([x, top, x + 22, gy], fill=(245, 212, 50), outline=(40, 40, 40), width=2)
    for cm in range(0, 121, 2):
        y = gy - cm * PPC
        ln = 22 if cm % 10 == 0 else (13 if cm % 5 == 0 else 7)
        d.line([x, y, x + ln, y], fill=(20, 20, 20), width=2 if cm % 10 == 0 else 1)
        if cm % 10 == 0 and cm: d.text((x + 27, y - 9), f'{cm}', font=font(17), fill=(15, 15, 15))
    d.text((x + 27, gy - 18), '0', font=font(17), fill=(15, 15, 15))
    sc.ruler = (x, gy); sc.focus['ruler'] = (x + 20, int(gy - 60 * PPC))

def water_line(sc, x0, x1, gy, cm, _r=None, stain=(150, 122, 86)):
    """벽(또는 물체) x0..x1 의 땅 gy 위 cm 높이까지 얼룩과 물때 줄. 줄은 조금 물결친다."""
    if cm <= 0: return
    d = sc.d; r = sc.rd; y = gy - cm * PPC
    pts = [(x, y + 3 * math.sin(x / 37.0 + r.random())) for x in range(int(x0), int(x1) + 1, 12)]
    poly = pts + [(x1, gy), (x0, gy)]
    over = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); od = ImageDraw.Draw(over)
    od.polygon(poly, fill=stain + (150,))
    sc.im.paste(Image.alpha_composite(sc.im.convert('RGBA'), over).convert('RGB')); sc.d = ImageDraw.Draw(sc.im); d = sc.d
    d.line(pts, fill=(88, 62, 34), width=4)
    for k in range(int((x1 - x0) / 25)):   # 줄에 걸린 해초·쓰레기
        px = r.randint(int(x0) + 4, int(x1) - 4); py = int(y + 3 * math.sin(px / 37.0)) + r.randint(-3, 5)
        d.ellipse([px - 3, py - 2, px + 3, py + 3], fill=(60, 75, 40) if k % 2 else (70, 55, 35))
    sc.focus.setdefault('line_left', (int(x0) + 160, int(y)))

# ---------- 장면 종류 ----------
def kind_of(name):
    n = ' ' + name.lower() + ' '
    for k, words in (('boat', (' boat ',)), ('gangway', ('gangway',)), ('pontoon', ('pontoon',)), ('crane', ('crane',)),
                     ('jetty', ('jetty',)), ('fence', ('fence',)), ('weighbridge', ('weighbridge',)), ('containers', ('container',)),
                     ('van', (' van ',)), ('fuel', ('fuel station',)), ('interior', ('ice machine', 'electrical', 'crates')), ('stall', (' stall ',)),
                     ('terminal', ('terminal',)), ('warehouse', ('cold store', 'auction', 'net and gear', 'shed', 'co-op office')),
                     ('hotel', ('hotel',)), ('house', ('guesthouse', 'gasthuis'))):
        if any(w in n for w in words): return k
    return 'shop'

SIGN = {'C-01': 'KOELHUIS KADE 3', 'C-02': 'VISAFSLAG OOSTHAVEN', 'C-07': 'NETTEN & TUIG', 'C-08': 'VISSERS COÖPERATIE', 'C-20': 'LOODS 2',
        'V-02': 'VEERDIENST MARRENHAVEN', 'C-17': 'WEEGBRUG', 'C-04': 'BRANDSTOF KADE 2', 'M-25': 'VERSE VIS'}
def sign_text(iid, name):
    if iid in SIGN: return SIGN[iid]
    s = name.split(' — ')[0].split(' (')[0]
    for pre in ('Bakery ', 'Bike rental ', 'Bookshop ', 'Fish shop ', 'Pharmacy ', 'Gallery ', 'Hairdresser ', 'Grocery ', 'Ice cream ',
                'Sailing shop ', 'Souvenir shop ', 'Laundry ', 'Tattoo studio ', 'Restaurant ', 'Bar ', 'Guesthouse '):
        if s.startswith(pre): return s[len(pre):].upper() if pre not in ('Restaurant ', 'Bar ') else s.upper()
    return s.upper()

def facade(sc, r, iid, name, kind, has_wind, before):
    """건물 정면. 돌려줌: (x0, x1) 벽, 자 둘 자리 x."""
    d = sc.d
    wall = WALLS[r.randrange(len(WALLS))]
    floors = {'shop': r.choice((1, 2, 2)), 'house': r.choice((2, 3)), 'hotel': 3, 'warehouse': 1, 'terminal': 1}[kind]
    color = SIGNC[r.randrange(len(SIGNC))]; c1, c2 = STRIPES[r.randrange(len(STRIPES))]; peak_h = r.randint(90, 130); flat1 = r.random() < 0.5
    gf = 420 if kind in ('warehouse', 'terminal') else 360
    up = 190
    x0 = r.randint(60, 140); x1 = SW - r.randint(60, 140) if kind in ('warehouse', 'terminal', 'hotel') else x0 + r.randint(760, 980)
    top = GY - gf - up * (floors - 1)
    sc.wall_at = wall
    d.rectangle([x0, top, x1, GY], fill=wall, outline=(45, 45, 45), width=2)
    if kind == 'warehouse':
        for x in range(x0 + 30, x1, 34): d.line([x, top + 4, x, GY - 2], fill=dk(wall, 18), width=2)   # 철판 이음
    elif wall == (178, 92, 70):
        for y in range(top + 14, GY, 18): d.line([x0 + 2, y, x1 - 2, y], fill=dk(wall, 18), width=1)
    rk = 'flat' if kind in ('warehouse', 'terminal') or (kind == 'shop' and floors == 1 and flat1) else 'gable'
    roof(sc, x0, x1, top, rk, (120, 62, 50) if rk == 'gable' else (80, 84, 88), has_wind and not before, peak_h)
    for f in range(1, floors):   # 위층 창
        y = GY - gf - up * f
        for k, wx in enumerate(range(x0 + 70, x1 - 110, 150)):
            window(sc, [wx, y + 40, wx + 86, y + 150], broken=has_wind and not before and k == 1 and f == floors - 1)
    stx = sign_text(iid, name)
    rx = x1 - 90   # 자 자리(기본: 오른쪽 끝 벽)
    if kind == 'shop':
        gw = int((x1 - x0) * 0.48)
        sign_board(sc, [x0 + 40, GY - 352, x0 + 40 + int((x1 - x0) * 0.7), GY - 306], stx, color, torn=has_wind and not before, r=r)
        a0, a1 = x0 + 34, x0 + 66 + gw
        for k, x in enumerate(range(a0, a1, 32)): d.rectangle([x, GY - 298, min(x + 32, a1), GY - 262], fill=c1 if k % 2 else c2)
        if has_wind and not before:   # 찢긴 차양
            for k in range(3):
                fx = a0 + 40 + k * (gw // 3)
                d.polygon([(fx, GY - 262), (fx + 30, GY - 262), (fx + 22, GY - 205 - k * 8), (fx + 6, GY - 220)], fill=c1)
                d.rectangle([fx - 4, GY - 298, fx + 34, GY - 280], fill=sc.sky)
        window(sc, [x0 + 50, GY - 250, x0 + 50 + gw, GY - 48], broken=has_wind and not before)
        dx = x0 + 80 + gw
        d.rectangle([dx, GY - 300, dx + 110, GY], fill=dk(color, 10), outline=(40, 40, 40), width=3)
        d.rectangle([dx + 16, GY - 280, dx + 94, GY - 160], fill=(160, 185, 205))
        rx = dx + 150 if dx + 150 < x1 - 70 else x1 - 80
        if before:   # 꽃 상자·의자
            for k in range(2): d.rectangle([x0 + 60 + k * 120, GY - 40, x0 + 140 + k * 120, GY - 6], fill=(110, 70, 40))
    elif kind in ('house', 'hotel'):
        sy = top + 18 if kind == 'hotel' else GY - 352
        sign_board(sc, [x0 + 60, sy, x1 - 60 if kind == 'hotel' else x0 + 60 + int((x1 - x0) * 0.6), sy + (54 if kind == 'hotel' else 44)],
                   stx, color, torn=has_wind and not before, r=r)
        dx = x0 + (x1 - x0) // 2 - 60
        d.rectangle([dx, GY - 300, dx + 120, GY], fill=(90, 60, 40), outline=(40, 40, 40), width=3)
        for k, wx in enumerate([x0 + 60, x0 + 200, dx + 170, dx + 310]):
            if wx + 90 < x1 - 40: window(sc, [wx, GY - 285, wx + 90, GY - 150], broken=has_wind and not before and k == 0)
        if kind == 'hotel':   # 지하 창(땅 높이)
            for wx in (x0 + 70, x1 - 190): d.rectangle([wx, GY - 30, wx + 120, GY - 4], fill=(40, 45, 50), outline=(30, 30, 30))
        rx = x1 - 85
    elif kind == 'warehouse':
        sign_board(sc, [x0 + 50, GY - gf + 24, x0 + 50 + min(620, int((x1 - x0) * 0.55)), GY - gf + 78], stx, color, torn=has_wind and not before, r=r)
        nd = 2 if x1 - x0 > 900 else 1
        for k in range(nd):
            rx0 = x0 + 120 + k * 380
            d.rectangle([rx0, GY - 320, rx0 + 260, GY], fill=(170, 172, 175), outline=(50, 50, 50), width=3)
            for y in range(GY - 312, GY, 16): d.line([rx0 + 3, y, rx0 + 257, y], fill=(130, 132, 136), width=2)
            if has_wind and not before and k == 0:   # 휘어 들어간 셔터
                d.arc([rx0 + 20, GY - 260, rx0 + 240, GY - 120], 200, 340, fill=(60, 60, 60), width=5)
        for wx in range(x0 + 120 + nd * 380, x1 - 140, 140):
            window(sc, [wx, GY - gf + 100, wx + 80, GY - gf + 150], broken=False)
        if has_wind and not before:   # 떨어진 외벽 판
            px = x1 - 320
            d.rectangle([px, GY - gf + 90, px + 102, GY - 170], fill=(70, 72, 76))
            for y in range(GY - gf + 110, GY - 170, 40): d.line([px, y, px + 102, y], fill=(120, 100, 60), width=4)
            sc.focus.setdefault('wind2', (px + 50, GY - 250))
        rx = x1 - 90
    elif kind == 'terminal':
        sign_board(sc, [x0 + 60, GY - gf + 20, x0 + 700, GY - gf + 74], stx, color, torn=has_wind and not before, r=r)
        for k, wx in enumerate(range(x0 + 40, x1 - 200, 170)):
            window(sc, [wx, GY - gf + 110, wx + 150, GY - 20], broken=False, glass=(150, 180, 200))
        rx = x1 - 95
    return x0, x1, rx

def boat(sc, r, has_wind, sunk, before):
    d = sc.d; sc.water(GY - 60); sc.d.rectangle([0, GY - 70, 220, SH], fill=(122, 122, 116))   # 부두 끝
    hx = r.randint(260, 360); hl = r.randint(620, 760); tilt = 0 if not sunk else 26
    hull = [(hx, GY - 170), (hx + hl, GY - 170 - tilt), (hx + hl - 60, GY - 50 - tilt), (hx + 50, GY - 50)]
    if sunk: hull = [(x, y + 40) for x, y in hull]
    hc = r.choice([(30, 70, 120), (150, 40, 40), (40, 100, 70), (220, 220, 215)])
    d.polygon(hull, fill=hc, outline=(15, 15, 15))
    d.line([hull[0], hull[1]], fill=(240, 240, 240), width=6)
    off = 40 if sunk else 0
    whx = hx + int(hl * 0.55)
    d.rectangle([whx, GY - 330 + off, whx + 170, GY - 170 + off], fill=(232, 232, 226), outline=(20, 20, 20), width=3)
    for k in range(2): window(sc, [whx + 18 + k * 78, GY - 310 + off, whx + 72 + k * 78, GY - 250 + off], broken=has_wind and not before and k == 0)
    d.line([hx + 120, GY - 170 + off, hx + 120, GY - 470 + off], fill=(60, 60, 60), width=7)   # 돛대
    for x in range(hx + 20, hx + hl - 40, 50): d.line([x, GY - 170 + off, x, GY - 205 + off], fill=(200, 200, 200), width=4)   # 난간
    d.line([hx + 20, GY - 205 + off, hx + hl - 40, GY - 205 - tilt + off], fill=(200, 200, 200), width=4)
    if has_wind and not before:
        d.line([hx + 120, GY - 330 + off, hx + 230, GY - 400 + off], fill=sc.sky, width=9)
        d.line([hx + 120, GY - 330 + off, hx + 260, GY - 250 + off], fill=(60, 60, 60), width=7)   # 꺾인 돛대
        gx = hx + int(hl * 0.25)
        d.polygon([(gx, GY - 150 + off), (gx + 120, GY - 135 + off), (gx + 100, GY - 95 + off), (gx + 14, GY - 105 + off)], fill=(25, 25, 25))   # 선체 구멍
        d.rectangle([hx + 300, GY - 210 + off, hx + 420, GY - 168 + off], fill=sc.sky)   # 떨어진 난간
        sc.focus['wind1'] = (gx + 60, GY - 120 + off); sc.focus.setdefault('wind2', (whx + 80, GY - 280 + off))
    if sunk:   # 기관실까지 물 — 가라앉아 기운 배, 갑판에 물때
        d.line([hx + 30, GY - 110, hx + hl - 70, GY - 110 - tilt], fill=(110, 90, 60), width=5)
        sc.focus.setdefault('wind1', (hx + hl // 2, GY - 110))
    d.ellipse([60, GY - 110, 110, GY - 70], fill=(40, 40, 40))   # 계선주

def quay_struct(sc, r, kind, has_wind, cm, before, iid):
    d = sc.d
    if kind == 'crane':
        sc.water(GY + 10); d.rectangle([0, GY - 10, SW, GY + 10], fill=(122, 122, 116))
        tx = r.randint(380, 560)
        for k in range(2): d.rectangle([tx + k * 150, GY - 430, tx + k * 150 + 22, GY - 10], fill=(210, 150, 30), outline=(60, 40, 10))
        for y in range(GY - 420, GY - 20, 60): d.line([tx + 11, y, tx + 161, y + 50], fill=(190, 130, 20), width=4)
        d.rectangle([tx - 20, GY - 520, tx + 200, GY - 430], fill=(210, 150, 30), outline=(60, 40, 10), width=3)
        window(sc, [tx + 20, GY - 505, tx + 110, GY - 450], broken=has_wind and not before)
        if has_wind and not before:   # 꺾여 내려앉은 붐
            d.line([tx + 200, GY - 490, tx + 540, GY - 560], fill=(210, 150, 30), width=18)
            d.line([tx + 540, GY - 560, tx + 700, GY - 300], fill=(210, 150, 30), width=18)
            d.line([tx + 540, GY - 560, tx + 700, GY - 300], fill=(150, 100, 20), width=4)
            sc.focus['wind1'] = (tx + 560, GY - 480)
        else:
            d.line([tx + 200, GY - 490, tx + 820, GY - 610], fill=(210, 150, 30), width=18)
        return
    if kind == 'fence':
        sc.street(quay=True)
        for k, px in enumerate(range(80, SW - 60, 180)):
            d.rectangle([px, GY - 260, px + 12, GY], fill=(80, 90, 80))
            if px + 180 > SW - 60: break
            down = has_wind and not before and k in (2, 3, 5)
            if down:
                d.polygon([(px + 12, GY - 20), (px + 180, GY - 40), (px + 190, GY - 6), (px + 20, GY + 6)], fill=(150, 160, 150), outline=(70, 80, 70))
            else:
                d.rectangle([px + 12, GY - 240, px + 180, GY - 10], outline=(80, 90, 80), width=3)
                for x in range(px + 30, px + 180, 22): d.line([x, GY - 240, x, GY - 10], fill=(120, 130, 120), width=1)
        if has_wind and not before: sc.focus['wind1'] = (520, GY - 60)
        return
    if kind == 'weighbridge':
        sc.street(quay=True)
        d.rectangle([140, GY - 8, 900, GY + 20], fill=(90, 90, 85), outline=(50, 50, 50), width=3)
        hx = 940; sc.wall_at = (220, 222, 215)
        d.rectangle([hx, GY - 360, hx + 300, GY], fill=sc.wall_at, outline=(45, 45, 45), width=2)
        d.rectangle([hx - 10, GY - 380, hx + 310, GY - 360], fill=(80, 84, 88))
        sign_board(sc, [hx + 20, GY - 345, hx + 280, GY - 305], SIGN['C-17'], (25, 55, 110))
        window(sc, [hx + 30, GY - 280, hx + 170, GY - 170])
        water_line(sc, hx + 1, hx + 299, GY, cm, r); water_line(sc, 140, 900, GY, min(cm, 8), r)
        ruler(sc, hx + 220, GY); return
    if kind in ('jetty', 'gangway', 'pontoon'):
        sc.water(GY - 90)
        d.rectangle([0, GY - 140, 230, SH], fill=(122, 122, 116), outline=(80, 80, 80))   # 부두 벽
        if kind == 'jetty':
            dy = GY - 150
            for px in range(250, SW - 40, 110): d.rectangle([px, dy, px + 22, SH], fill=(95, 70, 45))
            for k, x in enumerate(range(230, SW - 30, 26)):
                lifted = not before and cm and k % 7 in (2, 3)
                if lifted: d.polygon([(x, dy - 4), (x + 22, dy - 30), (x + 30, dy - 22), (x + 8, dy + 4)], fill=(140, 110, 70))
                else: d.rectangle([x, dy - 14, x + 22, dy], fill=(150, 118, 76), outline=(100, 78, 50))
            hx = 860; sc.wall_at = (200, 200, 195)
            d.rectangle([hx, dy - 300, hx + 220, dy - 14], fill=sc.wall_at, outline=(45, 45, 45), width=2)   # 부두 끝 창고
            d.rectangle([hx - 8, dy - 318, hx + 228, dy - 300], fill=(80, 84, 88))
            water_line(sc, hx + 1, hx + 219, dy - 14, cm, r)
            ruler(sc, hx + 150, dy - 14); return
        # 잔교·부잔교
        px0, py = 760, GY - 110
        pt = 0 if before else 22
        pont = [(px0, py - pt), (SW - 40, py + pt // 2), (SW - 40, py + 60 + pt // 2), (px0, py + 60 - pt)]
        d.polygon(pont, fill=(150, 150, 150), outline=(60, 60, 60))
        for x in (px0 + 40, SW - 120):
            d.rectangle([x, GY - 330, x + 34, SH], fill=(70, 70, 75))   # 계류 말뚝
        if not before and kind == 'pontoon':
            d.rectangle([SW - 120, GY - 330, SW - 86, GY - 200], fill=sc.sky)
            d.polygon([(SW - 120, GY - 200), (SW - 86, GY - 200), (SW - 20, GY - 300), (SW - 50, GY - 316)], fill=(70, 70, 75))   # 부러진 말뚝
            sc.focus['wind1'] = (SW - 100, GY - 220)
        if True:   # 잔교는 부잔교 사진에도 보인다(같은 자리 OH-K1-01)
            g0 = (230, GY - 150); g1 = (px0 + 20, py - pt - 10)
            sag = 0 if before else 60
            deck_top = [(g0[0], g0[1] - 70), ((g0[0] + g1[0]) // 2, (g0[1] + g1[1]) // 2 - 70 + sag), (g1[0], g1[1] - 70)]
            deck = [g0, ((g0[0] + g1[0]) // 2, (g0[1] + g1[1]) // 2 + sag), g1]
            d.line(deck, fill=(110, 115, 125), width=16)
            for k in range(0, 11):
                t = k / 10; bx = g0[0] + (g1[0] - g0[0]) * t
                by = (g0[1] + (g1[1] - g0[1]) * t) + sag * (1 - abs(2 * t - 1))
                if not before and k in (3, 4, 5): continue   # 떨어진 난간 기둥
                d.line([bx, by, bx, by - 70], fill=(120, 125, 135), width=5)
            if before:
                d.line(deck_top, fill=(120, 125, 135), width=5)
            else:
                d.line([deck_top[0], (deck_top[0][0] + 160, deck_top[0][1] + 25)], fill=(120, 125, 135), width=5)
                d.line([(deck_top[2][0] - 150, deck_top[2][1] + 12), deck_top[2]], fill=(120, 125, 135), width=5)
                d.line([(deck_top[0][0] + 160, deck_top[0][1] + 25), (deck_top[0][0] + 200, deck_top[0][1] + 140)], fill=(120, 125, 135), width=5)   # 늘어진 난간
                d.polygon([(g1[0] - 30, g1[1] - 6), (g1[0] + 6, g1[1] + 30), (g1[0] + 20, g1[1] + 4)], fill=(25, 25, 25))   # 뜯긴 경첩
                sc.focus.setdefault('wind1', ((g0[0] + g1[0]) // 2, (g0[1] + g1[1]) // 2 + sag - 40))
                sc.focus.setdefault('wind2', (g1[0], g1[1] - 10))
        return

def containers(sc, r, cm, before):
    d = sc.d; sc.street(quay=True)
    for k in range(2):
        x = 90 + k * 560; c = [(225, 225, 220), (200, 70, 50)][k]; sc.wall_at = c
        d.rectangle([x, GY - 300, x + 520, GY], fill=c, outline=(60, 60, 60), width=3)
        for xx in range(x + 14, x + 520, 18): d.line([xx, GY - 296, xx, GY - 4], fill=dk(c, 22), width=2)
        d.rectangle([x + 400, GY - 260, x + 500, GY - 60], fill=(90, 95, 100), outline=(40, 40, 40))   # 냉동기
        d.text((x + 30, GY - 290), f'VCO REEFER {k + 1}', font=font(26), fill=(30, 30, 30))
        water_line(sc, x + 2, x + 518, GY, cm, r)
    ruler(sc, 1180, GY)

def van(sc, r, cm, before):
    d = sc.d; sc.street()
    x = 220; c = (235, 235, 230)
    d.polygon([(x, GY - 60), (x, GY - 330), (x + 470, GY - 330), (x + 560, GY - 220), (x + 600, GY - 200), (x + 600, GY - 60)], fill=c, outline=(40, 40, 40))
    d.polygon([(x + 480, GY - 320), (x + 550, GY - 225), (x + 480, GY - 225)], fill=(150, 175, 195))
    d.text((x + 40, GY - 260), 'Vissers Coöperatie', font=font(30), fill=(30, 70, 120))
    d.text((x + 40, GY - 220), 'Oosthaven', font=font(26), fill=(30, 70, 120))
    for wx in (x + 110, x + 470): d.ellipse([wx - 55, GY - 110, wx + 55, GY], fill=(30, 30, 30)); d.ellipse([wx - 24, GY - 79, wx + 24, GY - 31], fill=(150, 150, 150))
    water_line(sc, x + 2, x + 598, GY, cm, r)
    ruler(sc, x + 680, GY)

def fuel(sc, r, has_wind, cm, before):
    d = sc.d; sc.street(quay=True)
    cx0, cx1 = 120, 760
    for px in (cx0 + 60, cx1 - 80): d.rectangle([px, GY - 470, px + 24, GY], fill=(200, 200, 200), outline=(80, 80, 80))
    d.rectangle([cx0, GY - 520, cx1, GY - 470], fill=(220, 40, 40), outline=(90, 20, 20), width=3)
    if has_wind and not before:
        d.rectangle([cx0 + 200, GY - 522, cx0 + 360, GY - 468], fill=sc.sky)
        d.polygon([(cx0 + 360, GY - 470), (cx0 + 430, GY - 470), (cx0 + 400, GY - 360), (cx0 + 350, GY - 380)], fill=(220, 40, 40))
        sc.focus['wind1'] = (cx0 + 330, GY - 460)
    for px in (cx0 + 200, cx0 + 400):
        d.rectangle([px, GY - 210, px + 90, GY], fill=(235, 235, 235), outline=(60, 60, 60), width=2)
        d.rectangle([px + 15, GY - 190, px + 75, GY - 150], fill=(40, 40, 40))
        water_line(sc, px + 1, px + 89, GY, cm, r)
    hx = 860; sc.wall_at = (215, 215, 205)
    d.rectangle([hx, GY - 360, hx + 330, GY], fill=sc.wall_at, outline=(45, 45, 45), width=2)
    sign_board(sc, [hx + 20, GY - 345, hx + 310, GY - 303], SIGN['C-04'], (120, 30, 35), torn=has_wind and not before, r=r)
    window(sc, [hx + 30, GY - 270, hx + 170, GY - 140], broken=has_wind and not before)
    water_line(sc, hx + 1, hx + 329, GY, cm, r)
    ruler(sc, hx + 250, GY)

def stall(sc, r, has_wind, before):
    d = sc.d; sc.street()
    x0, x1 = 330, 950
    d.rectangle([x0, GY - 200, x1, GY - 120], fill=(200, 200, 205), outline=(60, 60, 60), width=3)
    for px in (x0, x1 - 16): d.rectangle([px, GY - 420, px + 16, GY], fill=(120, 120, 125))
    c1, c2 = STRIPES[1]
    for k, x in enumerate(range(x0 - 20, x1 + 20, 40)):
        d.polygon([(x, GY - 420), (x + 40, GY - 420), (x + 40, GY - 380), (x, GY - 380)], fill=c1 if k % 2 else c2)
    sign_board(sc, [x0 + 120, GY - 370, x1 - 120, GY - 330], SIGN['M-25'], (25, 55, 110))
    if has_wind and not before:
        d.rectangle([x0 + 100, GY - 422, x0 + 380, GY - 378], fill=sc.sky)
        d.polygon([(x0 + 380, GY - 380), (x0 + 420, GY - 380), (x0 + 330, GY - 250), (x0 + 300, GY - 270)], fill=c1)
        d.line([x1 - 8, GY - 420, x1 + 60, GY - 300], fill=(120, 120, 125), width=14)
        sc.focus['wind1'] = (x0 + 300, GY - 340)

def interior(sc, r, iid, cm, before, basement=False):
    d = sc.d
    wall = (196, 196, 190) if not basement else (180, 176, 165); sc.wall_at = wall
    d.rectangle([0, 0, SW, GY], fill=wall)
    d.rectangle([0, GY, SW, SH], fill=(120, 118, 112))
    for y in range(40, GY, 120): d.line([0, y, SW, y], fill=dk(wall, 10), width=2)
    d.line([0, 60, SW, 60], fill=(120, 120, 120), width=10); d.line([0, 90, SW, 90], fill=(150, 90, 60), width=8)   # 배관
    d.ellipse([600, 20, 680, 60], fill=(250, 245, 200))
    if basement:
        for k in range(7): d.rectangle([40 + k * 40, GY - 60 - k * 60, 340, GY - k * 60], fill=(150, 145, 135), outline=(100, 95, 90))   # 계단
        d.rectangle([520, GY - 420, 700, GY], fill=(230, 230, 228), outline=(80, 80, 80), width=3)   # 보일러
        d.ellipse([570, GY - 380, 650, GY - 300], outline=(80, 80, 80), width=4)
        for k in range(4): d.rectangle([800, GY - 380 + k * 95, 1120, GY - 372 + k * 95], fill=(110, 80, 50))   # 선반
        for k in range(3):
            for j in range(4): d.rectangle([815 + j * 75, GY - 440 + k * 95 + 40, 875 + j * 75, GY - 380 + k * 95], fill=(170, 140, 100))
        water_line(sc, 0, SW, GY, cm, r, stain=(140, 112, 78))
        ruler(sc, 430, GY); return
    if iid == 'C-18':   # 어상자 더미
        for s in range(4):
            for k in range(r.randint(4, 7)):
                x = 120 + s * 240; y = GY - (k + 1) * 62
                d.rectangle([x, y, x + 200, y + 58], fill=(40, 100, 170), outline=(20, 50, 90), width=3)
                for xx in range(x + 20, x + 200, 30): d.line([xx, y + 6, xx, y + 52], fill=(30, 80, 140), width=2)
    else:
        label = 'IJSMACHINE' if iid == 'C-03' else 'HOOFDVERDEELKAST'
        d.rectangle([160, GY - 520, 640, GY], fill=(225, 228, 230), outline=(60, 60, 60), width=3)
        d.text((190, GY - 500), label, font=font(30), fill=(30, 30, 30))
        for k in range(3): d.rectangle([200 + k * 140, GY - 420, 300 + k * 140, GY - 300], fill=(90, 95, 100))
        d.rectangle([760, GY - 600, 1060, GY - 40], fill=(170, 175, 180), outline=(60, 60, 60), width=3)
        for k in range(8): d.rectangle([790, GY - 570 + k * 62, 1030, GY - 530 + k * 62], fill=(60, 64, 70))
    water_line(sc, 0, SW, GY, cm, r, stain=(140, 112, 78))
    ruler(sc, 680, GY)

def build_scene(iid, name, damage, mode='storm'):
    """mode: storm(2026-12-04) · before(폭풍 전) · old(2019 — 바랜 옛 사진)."""
    r = random.Random(seed(iid, name))
    kd = damage.split(':')[0]; cm = int(damage.split(':')[1]) if ':' in damage else 0
    before = mode == 'before'
    has_wind = kd in ('wind', 'mixed') and not before
    water_cm = cm if kd in ('water', 'mixed') and not before else 0
    sc = Scene(SKY['before' if before else ('old' if mode == 'old' else 'storm')]); sc.sky = sc.im.getpixel((5, 5)); sc.wall_at = (200, 200, 200)
    sc.rd = random.Random(seed(iid, name, 'damage'))   # 자국 모양 — 건물 모양(r)과 따로라 폭풍 전·후가 같은 건물
    kind = 'basement' if iid in ('KAAP', 'KAAP-BASEMENT') else kind_of(name)
    if kind == 'boat':
        boat(sc, r, has_wind or (kd == 'mixed' and not before), kd == 'mixed' and not before, before)
    elif kind in ('crane', 'fence', 'weighbridge', 'jetty', 'gangway', 'pontoon'):
        quay_struct(sc, r, kind, has_wind or (kd == 'mixed' and not before), water_cm, before, iid)
    elif kind == 'containers': containers(sc, r, water_cm, before)
    elif kind == 'van': van(sc, r, water_cm, before)
    elif kind == 'fuel': fuel(sc, r, has_wind, water_cm, before)
    elif kind == 'stall': stall(sc, r, has_wind, before)
    elif kind == 'interior': interior(sc, r, iid, water_cm, before)
    elif kind == 'basement': interior(sc, r, iid, water_cm, before, basement=True)
    else:
        sc.street(quay=kind in ('warehouse', 'terminal'))
        x0, x1, rx = facade(sc, r, iid, name, kind, has_wind, before)
        if water_cm:
            water_line(sc, x0 + 1, x1 - 1, GY, water_cm, r)
            ruler(sc, rx, GY)
    return sc, kind, has_wind, water_cm

# ---------- 사진 꼴: 넓게 / 가까이 ----------
def crop_at(im, fx, fy, zoom):
    w, h = int(SW / zoom), int(SH / zoom)
    x = min(max(0, fx - w // 2), SW - w); y = min(max(0, fy - h // 2), SH - h)
    return im.crop((x, y, x + w, y + h)).resize((W, H - BAND), Image.LANCZOS)

def finish(img, band_text, mode, stamp=None):
    out = Image.new('RGB', (W, H), (15, 15, 15)); out.paste(img, (0, 0))
    if mode == 'old':
        g = ImageOps.grayscale(out.crop((0, 0, W, H - BAND)))
        tone = ImageOps.colorize(g, (40, 30, 20), (235, 220, 190)).filter(ImageFilter.GaussianBlur(1.1))
        out.paste(tone, (0, 0))
    d = ImageDraw.Draw(out)
    if stamp: d.text((W - 150, H - BAND - 30), stamp, font=font(20), fill=(255, 140, 30))
    d.rectangle([0, H - BAND, W, H], fill=(15, 15, 15))
    f = font(15)
    while f.size > 11 and d.textbbox((0, 0), band_text, font=f)[2] > W - 16: f = font(f.size - 1)
    d.text((8, H - BAND + 9), band_text, font=f, fill=(236, 236, 236))
    return out

def views(sc, kind, has_wind, water_cm, n):
    """사진 n장의 (어디, 배율). 0: 넓게. 1: 물이면 자, 아니면 바람 자국. 2: 남은 자국."""
    f = sc.focus; out = []
    if n == 1:
        if 'ruler' in f: out.append((((2 * SW // 2 + f['ruler'][0]) // 3, (SH // 2 + f['ruler'][1]) // 2), 1.35))
        else: out.append(((SW // 2, SH // 2), 1.0))
        return out
    out.append(((SW // 2, SH // 2), 1.0))
    first = 'ruler' if 'ruler' in f else ('wind1' if 'wind1' in f else 'wind2' if 'wind2' in f else None)
    out.append((f.get(first, (SW // 2, SH // 2 + 80)), 2.0))
    if n >= 3:
        rest = [k for k in ('wind1', 'wind2', 'line_left') if k in f and k != first]
        out.append((f[rest[0]] if rest else (SW // 3, SH // 2), 2.0 if rest else 1.4))
    return out

def render(iid, name, damage, mode, idx, n):
    sc, kind, hw, wc = build_scene(iid, name, damage, mode)
    (fx, fy), z = views(sc, kind, hw, wc, n)[idx]
    return crop_at(sc.im, fx, fy, z)

def render_before(iid, name, band_text, zoom=1.0):
    """폭풍 전 같은 건물(전후 비교용). make-zip-docx.py 도 쓴다."""
    sc, *_ = build_scene(iid, name, 'wind', 'before')
    return finish(crop_at(sc.im, SW // 2, SH // 2, zoom), band_text, 'before')

def save(img, rel):
    p = f'{M}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True); img.save(p, 'JPEG', quality=72)

def main():
    R = random.Random(4)
    count = {}
    def add(k): count[k] = count.get(k, 0) + 1
    for (iid, grp, name, parcel, zone, ins, eur, dmg, n, owner) in ITEMS:
        short = name.split(' — ')[0] if iid == 'M-01' else name
        dm = 'wind' if iid == 'M-01' else dmg   # Lan의 Hotel Kaap 사진 둘은 바깥(간판·창)뿐 — 지하 없음
        for i in range(n):
            when = f'2026-12-04 {7 + i:02d}:{R.randint(10, 59):02d}'
            img = render(iid, short, dm, 'storm', i, n)
            save(finish(img, f'{iid} · {short} · {parcel} · {when} · {i + 1}/{n}', 'storm'), f'private/{owner}/photos/{iid}-{i + 1}.jpg')
            add('items')
    # Hotel Kaap 지하 — 2019-11-23(Stefan의 옛 사진). 넓게 둘·자 가까이 하나·선반 쪽 하나.
    sc, *_ = build_scene('KAAP', 'Hotel Kaap basement', 'water:110', 'old')
    for i, ((fx, fy), z) in enumerate([((SW // 2, SH // 2), 1.0), (sc.focus['ruler'], 2.0), ((960, SH // 2 + 60), 1.6), ((SW // 2 - 120, SH // 2), 1.25)]):
        when = f'2019-11-23 {8 + i:02d}:{R.randint(10, 59):02d}'
        save(finish(crop_at(sc.im, fx, fy, z), f'Hotel Kaap · basement · OH-S1-01 · {when} · {i + 1}/4', 'old', stamp="'19 11 23"),
             f'private/m-stefan/photos/KAAP-1911-0{i + 1}.jpg')
        add('stefan-2019')
    # Selin — 2019 지침 5절 예시(가게 하나를 네 꼴로). 자가 읽히게 조금 가까이.
    for nm, dm, label in (('example-wind', 'wind', 'wind: roof, sign, window'), ('example-water-45', 'water:45', 'water: mark 45 cm'),
                          ('example-mixed', 'mixed:20', 'mixed: broken window + mark 20 cm'), ('example-water-20', 'water:20', 'water mark 20 cm')):
        sc, kind, hw, wc = build_scene('EXAMPLE', 'Bakery Voorbeeld', dm, 'storm')
        (fx, fy), z = views(sc, kind, hw, wc, 1)[0]
        save(finish(crop_at(sc.im, fx, fy, z if wc else 1.0), f'EXAMPLE · Handbook 2019, section 5 · {label} · 2019-11-08', 'storm'), f'private/f-selin/examples/{nm}.jpg')
        add('selin-examples')
    # Yutong — 상인회 여름 안내 2025(폭풍 전, 같은 가게).
    names = {it[0]: it for it in ITEMS}
    for iid in ('M-03', 'M-04', 'M-05', 'M-02', 'M-08', 'M-07', 'M-13', 'M-20'):
        it = names[iid]; nm = it[2].split(' (')[0]
        slug = ''.join(ch if ch.isalnum() else '-' for ch in nm.lower().replace('é', 'e').replace('&', 'en')).strip('-').replace('--', '-')
        save(render_before(iid, it[2], f'Summer guide 2025 · {nm} · {it[3]} · 2025-07-{10 + len(slug) % 9:02d} 10:{R.randint(10, 59):02d}'),
             f'private/m-yutong/summer-guide-2025/{slug}-2025.jpg')
        add('yutong-2025')
    # Nikola — 2025 연례 점검(폭풍 전).
    for iid, file in (('V-01', 'loopbrug'), ('V-02', 'terminal'), ('V-03', 'pontoon')):
        it = names[iid]
        save(render_before(iid, it[2], f'Veerdienst · annual inspection 2025 · {it[2]} · {it[3]} · 2025-05-20'), f'private/v-nikola/inspection-2025/{file}-2025.jpg')
        add('nikola-2025')
    print('photos', sum(count.values()), count)

if __name__ == '__main__':
    main()
