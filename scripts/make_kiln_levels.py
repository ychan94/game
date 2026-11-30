"""가마 단계별 외형 만들기 (2026-12-01 "가마가 강화되면 외형도 달라보이도록").

assets/sprites/kiln/kiln_body.png (Lv1 흙가마) 를 바탕으로 색을 바꾸고 장식을 더해
kiln_body_lv2..lv5.png 를 만든다. 문 자리(가장 어두운 색)는 그대로 둔다 — 게임이 문 모양을 그 색으로 찾는다.
정식 그림이 오면 같은 이름 파일을 덮어쓰면 된다.

python3 scripts/make_kiln_levels.py [--sheet 비교시트.png]
"""
import argparse
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets/sprites/kiln/kiln_body.png")
DARK = (22, 20, 20)
# 바탕 그림의 색 (어두운 → 밝은). 문·외곽선 색 DARK 는 빼고 8개
BASE = [(40, 35, 34), (48, 44, 42), (58, 55, 51), (73, 64, 57), (77, 73, 66), (112, 98, 88), (146, 145, 135), (185, 186, 173)]
PAL = {
    2: [(54, 26, 22), (64, 30, 25), (82, 38, 30), (100, 46, 34), (112, 54, 40), (152, 72, 52), (188, 106, 80), (220, 152, 120)],   # 벽돌: 붉은 구운 벽돌
    3: [(30, 32, 38), (38, 40, 48), (50, 52, 60), (62, 62, 70), (72, 74, 82), (98, 98, 108), (134, 134, 144), (172, 172, 182)],    # 오름가마: 단단한 검은 돌 + 쇠띠
    4: [(34, 58, 54), (42, 70, 64), (56, 88, 80), (68, 104, 94), (80, 116, 104), (108, 150, 132), (150, 186, 166), (196, 222, 204)],  # 청자: 비취빛 유약
    5: [(46, 60, 66), (56, 74, 78), (72, 94, 96), (90, 116, 116), (104, 132, 130), (150, 182, 176), (196, 220, 210), (232, 242, 234)],  # 왕실: 백자에 가까운 옥빛 + 금
}
GOLD = [(150, 104, 40), (214, 168, 70), (246, 214, 120)]
IRON = [(26, 24, 26), (150, 128, 92)]
CRACKLE = (214, 236, 220)


def recolor(img, pal):
    out = img.copy()
    px = out.load()
    m = {b: p for b, p in zip(BASE, pal)}
    for y in range(img.height):
        for x in range(img.width):
            c = px[x, y]
            if c[3] and c[:3] in m:
                px[x, y] = m[c[:3]] + (255,)
    return out


def regions(img):
    """외곽선(투명과 닿은 DARK)·문(안쪽 DARK)·몸통 구분"""
    w, h = img.size
    px = img.load()
    def a(x, y):
        return 0 <= x < w and 0 <= y < h and px[x, y][3] > 0
    def dark(x, y):
        return a(x, y) and px[x, y][:3] == DARK
    # 문: 가운데서 시작해 이어진 DARK
    door = set()
    stack = [(w // 2, h // 2)]
    while stack:
        p = stack.pop()
        if p in door or not dark(*p):
            continue
        door.add(p)
        x, y = p
        stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    # 아래 불구멍도 문처럼
    for y in range(h - 1, h // 2, -1):
        if dark(w // 2, y) and (w // 2, y) not in door:
            stack = [(w // 2, y)]
            while stack:
                p = stack.pop()
                if p in door or not dark(*p):
                    continue
                door.add(p)
                x2, y2 = p
                stack += [(x2 + 1, y2), (x2 - 1, y2), (x2, y2 + 1), (x2, y2 - 1)]
            break
    body = {(x, y) for y in range(h) for x in range(w) if a(x, y) and not dark(x, y)}
    return door, body


def near(p, s, d=1):
    x, y = p
    return any((x + dx, y + dy) in s for dx in range(-d, d + 1) for dy in range(-d, d + 1) if dx or dy)


def iron_bands(img, body, rows, cols=IRON + [(96, 84, 64)]):
    # 굵은 띠 3줄 + 2x2 못
    px = img.load()
    for yb in rows:
        xs = sorted(x for (x, y) in body if y == yb)
        for x in xs:
            for dy in (0, 1, 2):
                if (x, yb + dy) in body:
                    px[x, yb + dy] = (cols[2] if dy == 0 else cols[0]) + (255,)
        for x in xs[3:-3:7]:
            for q in [(x, yb + 1), (x + 1, yb + 1)]:
                if q in body:
                    px[q] = cols[1] + (255,)


def crackle(img, body, seed=7):
    # 청자 빙렬: 짧은 밝은 금이 군데군데
    import random
    rnd = random.Random(seed)
    px = img.load()
    pts = sorted(body)
    for _ in range(14):
        x, y = rnd.choice(pts)
        dx, dy = rnd.choice([(1, 0), (1, 1), (0, 1), (1, -1)])
        for i in range(rnd.randint(2, 4)):
            q = (x + dx * i, y + dy * i)
            if q in body:
                px[q] = CRACKLE + (255,)


def glaze_rim(img, door, body, col):
    # 문 둘레 2칸에 진한 유약 띠
    px = img.load()
    for p in body:
        if near(p, door, 3) and not near(p, door, 1):
            px[p] = col + (255,)


def gold_trim(img, door, body):
    px = img.load()
    edge = {p for p in body if near(p, door, 2)}
    for p in edge:
        px[p] = GOLD[1] + (255,)
    for p in edge:
        if (p[0], p[1] - 1) in door or (p[0] - 1, p[1]) in door:
            px[p] = GOLD[2] + (255,)
    # 굴뚝 테두리 (맨 위 몸통 몇 줄)
    top = min(y for (_, y) in body)
    for p in body:
        if p[1] <= top + 2:
            px[p] = GOLD[1 if p[1] > top else 2] + (255,)


def gems(img, body, door):
    # 문 위 꼭대기에 붉은 구슬 하나, 양옆 금 점
    px = img.load()
    dtop = min(y for (_, y) in door if 40 < _ < 120) if door else 30
    cx = img.width // 2
    # 문 꼭대기 쐐기돌: 금 테 + 붉은 구슬 (5x5)
    gem = [".GGGGG.", "GGrRrGG", "GrRWRrG", "GRWWRRG", "GrRRRrG", "GGrRrGG", ".GGGGG."]
    cm = {"G": GOLD[1], "r": (150, 30, 34), "R": (204, 52, 52), "W": (250, 170, 150)}
    for j, row in enumerate(gem):
        for i, ch in enumerate(row):
            q = (cx - 4 + i, dtop - 10 + j)
            if ch != "." and q in body:
                px[q] = cm[ch] + (255,)
    # 아래 받침 금띠
    bottom = max(y for (_, y) in body)
    for p in body:
        if bottom - 3 <= p[1] <= bottom - 2:
            px[p] = GOLD[0 if p[1] == bottom - 2 else 1] + (255,)


def make(level, base):
    door, body = regions(base)
    if level == 1:
        return base.copy()
    img = recolor(base, PAL[level])
    ys = sorted({y for (_, y) in body})
    bands = [ys[len(ys) * 2 // 5], ys[len(ys) * 3 // 5]]
    if level == 3:
        iron_bands(img, body, [ys[len(ys) // 4]] + bands + [ys[len(ys) * 4 // 5]])
        top = min(y for (_, y) in body)
        iron_bands(img, body, [top + 1])
    if level == 4:
        glaze_rim(img, door, body, (28, 74, 66))
        crackle(img, body)
    if level == 5:
        gold_trim(img, door, body)
        iron_bands(img, body, bands, [GOLD[1], GOLD[2], GOLD[0]])
        gems(img, body, door)
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", help="단계별 비교 시트 저장 경로")
    args = ap.parse_args()
    base = Image.open(SRC).convert("RGBA")
    names = ["흙가마", "벽돌가마", "오름가마", "청자가마", "왕실 가마"]
    outs = []
    for lv in range(1, 6):
        img = make(lv, base)
        outs.append(img)
        if lv >= 2:
            img.save(os.path.join(ROOT, "assets/sprites/kiln/kiln_body_lv%d.png" % lv))
        print("Lv%d %s 색 %d개" % (lv, names[lv - 1], len({p for p in img.getdata() if p[3]})))
    if args.sheet:
        s = 2
        sheet = Image.new("RGBA", (5 * (160 * s + 16) + 16, 160 * s + 32), (24, 20, 28, 255))
        for i, im in enumerate(outs):
            sheet.alpha_composite(im.resize((160 * s, 160 * s), Image.NEAREST), (16 + i * (160 * s + 16), 16))
        sheet.save(args.sheet)


if __name__ == "__main__":
    main()
