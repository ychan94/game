"""챕터 2~5 전장 배경·마을 집을 코드로 그린다 (2026-12-01 사용자: "배경 직접 만들어서 결과물만 업로드해.")

바탕: battlefield_ch<N>.png (챕터 1 그림을 챕터 색으로 바꾼 것, scripts/make_chapter_bg.py)
그 위에 그 장소다운 소품을 위·아래·오른쪽 가장자리에만 픽셀로 그린다. 가운데 싸움터(x 110~600, y 40~220)와
왼쪽 마을 길(x 0~110)은 비워 둔다. 집은 house.png 를 바탕으로 지붕·벽 색과 장식을 바꾼다.

python3 scripts/make_chapter_art.py [--sheet 비교.png]
"""
import argparse
import os
import random

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELD = os.path.join(ROOT, "assets/sprites/field")
W, H = 640, 260


def px(d, x, y, c):
    if 0 <= x < W and 0 <= y < H:
        d.point((x, y), fill=c)


def rect(d, x, y, w, h, c):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)


def blob(d, cx, cy, r, cols, rnd, outline=None):
    """잎 덩어리: 둥근 점 무리에 위쪽 밝게 (빛은 왼쪽 위)"""
    if outline:
        for _ in range(int(r * r * 0.9)):
            a = rnd.uniform(0, 6.283)
            k = rnd.uniform(0, 1) ** 0.5 * (r + 1)
            x, y = int(cx + k * __import__("math").cos(a)), int(cy + k * __import__("math").sin(a) * 0.8)
            px(d, x, y, outline)
    for _ in range(int(r * r * 2.2)):
        a = rnd.uniform(0, 6.283)
        k = rnd.uniform(0, 1) ** 0.5 * r
        dx, dy = k * __import__("math").cos(a), k * __import__("math").sin(a) * 0.8
        shade = 0 if dy > r * 0.2 else (1 if dy > -r * 0.3 else 2)
        if dx < -r * 0.3 and dy < 0:
            shade = min(len(cols) - 1, shade + 1)
        px(d, int(cx + dx), int(cy + dy), cols[shade])


def tree(d, x, y, rnd, leaf, trunk, size=1.0, outline=(18, 14, 12)):
    th = int(14 * size)
    rect(d, x - 1, y - th, 3, th, trunk[0])
    rect(d, x, y - th, 1, th, trunk[1])
    r = int(10 * size)
    for i in range(3):
        blob(d, x + rnd.randint(-r // 2, r // 2), y - th - rnd.randint(0, r // 2) - i * 3, r - i * 2, leaf, rnd, outline if i == 0 else None)


def pine(d, x, y, rnd, cols, snow=None, size=1.0, outline=(14, 18, 22)):
    h = int(34 * size)
    rect(d, x, y - 6, 2, 6, (52, 40, 32))
    for i in range(h):
        wv = int((i / h) * 11 * size) + 1
        yy = y - 6 - (h - i)
        for xx in range(x - wv, x + wv + 2):
            c = cols[0] if xx > x else cols[1]
            if (h - i) % 7 < 2:
                c = cols[2]
            px(d, xx, yy, c)
        px(d, x - wv - 1, yy, outline)
        px(d, x + wv + 2, yy, outline)
        if snow and (h - i) % 7 in (5, 6) and wv > 2:
            for xx in range(x - wv, x + wv // 2):
                if rnd.random() < 0.8:
                    px(d, xx, yy, snow[0] if xx < x else snow[1])


def rock(d, x, y, w, h, cols, outline=(16, 14, 14)):
    for yy in range(h):
        for xx in range(w):
            ex = (xx - w / 2) / (w / 2)
            ey = (yy - h) / h
            if ex * ex + ey * ey * 1.4 <= 1.0:
                c = cols[2] if (xx < w * 0.45 and yy < h * 0.5) else (cols[1] if yy < h * 0.75 else cols[0])
                px(d, x + xx, y - h + yy, c)
    for xx in range(w):
        px(d, x + xx, y, outline)


def pool(d, x, y, w, h, cols, rnd):
    for yy in range(h):
        for xx in range(w):
            ex = (xx - w / 2) / (w / 2)
            ey = (yy - h / 2) / (h / 2)
            v = ex * ex + ey * ey + rnd.uniform(-0.06, 0.06)
            if v <= 1.0:
                c = cols[0] if v > 0.8 else (cols[1] if v > 0.3 else cols[2])
                px(d, x + xx, y + yy, c)
    for i in range(int(w * 0.15)):
        sx = x + rnd.randint(w // 5, w * 4 // 5)
        sy = y + rnd.randint(h // 4, h * 3 // 4)
        rect(d, sx, sy, rnd.randint(2, 4), 1, cols[3])


def reeds(d, x, y, rnd, cols):
    for i in range(rnd.randint(4, 7)):
        xx = x + rnd.randint(-5, 5)
        hh = rnd.randint(8, 15)
        for k in range(hh):
            px(d, xx + (1 if k > hh * 0.6 and i % 2 else 0), y - k, cols[k % 2])
        if rnd.random() < 0.5:
            rect(d, xx, y - hh - 3, 2, 4, cols[2])


def ch2(img, rnd):
    d = ImageDraw.Draw(img)
    leaf = [(122, 38, 22), (178, 64, 30), (224, 118, 44)]
    leaf2 = [(140, 82, 20), (196, 132, 34), (236, 184, 72)]
    trunk = [(58, 38, 28), (86, 58, 40)]
    for i in range(46):   # 흩어진 낙엽 (가운데에도 조금)
        x, y = rnd.randint(110, 630), rnd.randint(10, 250)
        px(d, x, y, rnd.choice(leaf + leaf2))
    for x in range(140, 640, 34):
        tree(d, x + rnd.randint(-6, 6), 30 + rnd.randint(-3, 4), rnd, rnd.choice([leaf, leaf2]), trunk, rnd.uniform(0.9, 1.2))
    for x in range(150, 640, 40):
        tree(d, x + rnd.randint(-6, 6), 262 + rnd.randint(0, 6), rnd, rnd.choice([leaf, leaf2]), trunk, rnd.uniform(0.9, 1.2))
    for y in range(60, 220, 30):
        tree(d, 620 + rnd.randint(-4, 8), y + 20, rnd, rnd.choice([leaf, leaf2]), trunk, rnd.uniform(1.0, 1.3))
    rock(d, 380, 22, 22, 12, [(64, 58, 48), (92, 86, 70), (120, 116, 96)])
    for i, (x, y) in enumerate([(300, 248), (470, 250)]):   # 돌탑
        for k in range(4):
            rock(d, x - k, y - k * 5, 10 - k * 2, 5, [(70, 64, 56), (104, 98, 86), (140, 134, 118)])


def ch3(img, rnd):
    d = ImageDraw.Draw(img)
    water = [(18, 34, 36), (24, 48, 50), (30, 60, 62), (86, 128, 120)]
    reed = [(62, 78, 44), (84, 100, 54), (110, 86, 50)]
    for x0, y0, w, h in [(150, 4, 90, 26), (330, 0, 120, 24), (520, 8, 80, 22), (190, 232, 100, 22), (400, 236, 130, 22), (600, 90, 40, 70)]:
        pool(d, x0, y0, w, h, water, rnd)
        for k in range(rnd.randint(3, 6)):
            reeds(d, x0 + rnd.randint(0, w), y0 + h + rnd.randint(-2, 2), rnd, reed)
    for i in range(60):
        reeds(d, rnd.randint(120, 636), rnd.choice([rnd.randint(30, 40), rnd.randint(228, 258)]), rnd, reed)
    # 쓰러진 고목
    for k in range(70):
        rect(d, 470 + k, 34 - k // 12, 1, 6, (52, 42, 32) if k % 9 else (72, 58, 42))
    rect(d, 470, 33, 70, 1, (20, 16, 12))
    for i in range(30):   # 진흙 웅덩이 반점
        x, y = rnd.randint(130, 590), rnd.randint(50, 210)
        rect(d, x, y, rnd.randint(2, 5), 1, (40, 46, 34))


def ch4(img, rnd):
    d = ImageDraw.Draw(img)
    pine_c = [(30, 56, 52), (44, 76, 70), (24, 44, 42)]
    snow = [(232, 240, 250), (196, 210, 226)]
    for x in range(130, 640, 26):
        pine(d, x + rnd.randint(-5, 5), 40 + rnd.randint(-3, 3), rnd, pine_c, snow, rnd.uniform(0.8, 1.1))
    for x in range(140, 640, 30):
        pine(d, x + rnd.randint(-5, 5), 266 + rnd.randint(0, 4), rnd, pine_c, snow, rnd.uniform(0.8, 1.1))
    for y in range(70, 230, 34):
        pine(d, 622 + rnd.randint(-4, 6), y + 20, rnd, pine_c, snow, rnd.uniform(0.9, 1.2))
    ice = [(90, 112, 140), (140, 170, 200), (210, 230, 248)]
    for x in [260, 430, 560]:
        rock(d, x, 46, 26, 14, ice)
        for k in range(4):   # 고드름
            xx = x + 4 + k * 5
            for j in range(rnd.randint(3, 7)):
                px(d, xx, 47 + j, ice[2] if j < 3 else ice[1])
    # 발자국 길 (가운데 아래로 살짝)
    for i in range(40):
        x = 120 + i * 12
        y = 150 + int(10 * __import__("math").sin(i * 0.4))
        rect(d, x, y, 2, 1, (150, 164, 184))
        rect(d, x + 5, y + 3, 2, 1, (150, 164, 184))
    # 장승
    x, y = 600, 246
    rect(d, x, y - 30, 8, 30, (96, 70, 48))
    rect(d, x + 1, y - 30, 2, 30, (124, 94, 64))
    rect(d, x - 1, y - 31, 10, 3, (40, 30, 24))
    rect(d, x + 2, y - 24, 2, 2, (20, 16, 12))
    rect(d, x + 5, y - 24, 2, 2, (20, 16, 12))
    rect(d, x + 2, y - 18, 5, 1, (140, 40, 30))
    for i in range(140):   # 눈발 자국
        px(d, rnd.randint(110, 636), rnd.randint(0, 259), (220, 232, 246))


def ch5(img, rnd):
    d = ImageDraw.Draw(img)
    wall = [(40, 18, 20), (62, 28, 28), (88, 42, 38)]
    for seg in range(130, 640, 70):   # 위쪽 부서진 성벽
        hh = rnd.randint(18, 30)
        for yy in range(hh):
            for xx in range(60):
                brick = ((yy // 5) + (xx + (yy // 5) * 3) // 10) % 2
                c = wall[1] if brick else wall[0]
                if yy < 2:
                    c = wall[2]
                px(d, seg + xx, yy + (30 - hh), c)
        for k in range(rnd.randint(3, 6)):   # 무너진 틈
            rect(d, seg + rnd.randint(0, 50), 30 - hh, rnd.randint(4, 9), rnd.randint(3, 8), (20, 12, 14))
        rect(d, seg, 30, 60, 1, (16, 8, 8))
    for x in range(160, 640, 90):   # 찢긴 깃발
        rect(d, x, 0, 2, 34, (40, 28, 20))
        for yy in range(14):
            for xx in range(12 - (yy % 4)):
                px(d, x + 2 + xx, 4 + yy, (150, 28, 30) if yy % 5 else (90, 16, 20))
    for x in [220, 400, 560]:   # 불 화로
        y = 238
        rect(d, x, y, 10, 6, (40, 32, 30))
        rect(d, x + 1, y + 6, 2, 8, (30, 24, 22))
        rect(d, x + 7, y + 6, 2, 8, (30, 24, 22))
        for k in range(18):
            px(d, x + rnd.randint(1, 8), y - rnd.randint(0, 9), rnd.choice([(255, 200, 80), (250, 120, 40), (210, 60, 30)]))
    for i in range(14):   # 붉게 빛나는 땅 틈
        x, y = rnd.randint(120, 600), rnd.randint(46, 214)
        for k in range(rnd.randint(6, 14)):
            px(d, x + k, y + (k // 3) * (1 if i % 2 else -1), (180, 50, 30) if k % 3 else (240, 110, 50))
    for x in range(140, 640, 26):   # 아래 돌무더기
        rock(d, x + rnd.randint(-4, 4), 262, rnd.randint(14, 22), rnd.randint(8, 14), [(46, 26, 26), (74, 40, 36), (104, 60, 52)])
    for y in range(50, 230, 26):
        rock(d, 612 + rnd.randint(-4, 6), y, rnd.randint(18, 26), rnd.randint(14, 22), [(46, 26, 26), (74, 40, 36), (104, 60, 52)])


# ---------------- 집 ----------------
HOUSE_ROOF = [(185, 186, 173), (146, 145, 135), (112, 98, 88)]   # house.png 의 밝은 지붕·벽 색 (바꿀 대상)


def house(ch):
    base = Image.open(os.path.join(FIELD, "house.png")).convert("RGBA")
    w, h = base.size
    img = base.copy()
    p = img.load()
    roof_y = 16   # 위쪽 16줄 = 지붕
    pal = {
        2: {"roof": [(176, 96, 52), (140, 70, 40), (104, 54, 34)], "wall": [(170, 150, 120), (130, 112, 92)]},
        3: {"roof": [(98, 118, 70), (74, 92, 56), (54, 68, 44)], "wall": [(120, 112, 90), (92, 86, 70)]},
        4: {"roof": [(232, 240, 250), (196, 210, 226), (150, 166, 190)], "wall": [(150, 150, 150), (112, 112, 116)]},
        5: {"roof": [(70, 60, 66), (50, 42, 48), (34, 28, 32)], "wall": [(150, 56, 50), (112, 40, 38)]},
    }[ch]
    for y in range(h):
        for x in range(w):
            c = p[x, y]
            if c[3] == 0 or c[:3] not in HOUSE_ROOF:
                continue
            i = HOUSE_ROOF.index(c[:3])
            if y < roof_y:
                p[x, y] = pal["roof"][i] + (255,)
            else:
                p[x, y] = pal["wall"][min(i, 1)] + (255,)
    d = ImageDraw.Draw(img)
    if ch == 2:   # 지붕 위 단풍잎 · 곶감
        for (x, y) in [(10, 8), (17, 6), (22, 9), (13, 11)]:
            d.point((x, y), fill=(230, 80, 40))
        for k in range(3):
            d.point((24, 18 + k * 2), fill=(232, 120, 40))
    if ch == 4:   # 처마 고드름
        for x in range(6, 27, 4):
            d.line([(x, 16), (x, 18 + (x % 3))], fill=(210, 230, 248))
    if ch == 3:   # 기둥 위 집: 아래에 짧은 기둥
        out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        out.alpha_composite(img, (0, -3))
        d2 = ImageDraw.Draw(out)
        for x in [8, 15, 23]:
            d2.line([(x, h - 4), (x, h - 1)], fill=(70, 54, 40))
        img = out
    if ch == 5:   # 용마루 도깨비 뿔
        d.point((15, 3), fill=(220, 200, 150))
        d.point((16, 2), fill=(220, 200, 150))
        d.point((17, 3), fill=(220, 200, 150))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet")
    a = ap.parse_args()
    outs = []
    for ch, fn in [(2, ch2), (3, ch3), (4, ch4), (5, ch5)]:
        rnd = random.Random(100 + ch)
        bg = Image.open(os.path.join(FIELD, "battlefield_ch%d.png" % ch)).convert("RGB")
        fn(bg, rnd)
        bg.save(os.path.join(FIELD, "battlefield_ch%d.png" % ch))
        hs = house(ch)
        hs.save(os.path.join(FIELD, "house_ch%d.png" % ch))
        outs.append((bg, hs))
        print("챕터 %d 배경·집" % ch)
    if a.sheet:
        sh = Image.new("RGB", (W + 80, (H + 6) * len(outs)), (20, 16, 24))
        for i, (bg, hs) in enumerate(outs):
            sh.paste(bg, (0, i * (H + 6)))
            sh.paste(hs.resize((64, 64), Image.NEAREST), (W + 8, i * (H + 6) + 20), hs.resize((64, 64), Image.NEAREST))
        sh.resize((sh.width * 2, sh.height * 2), Image.NEAREST).save(a.sheet)


if __name__ == "__main__":
    main()
