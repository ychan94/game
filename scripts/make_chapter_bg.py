"""챕터별 전장 바탕 임시 그림 (2026-12-01 "챕터마다 유닛이 달라지는 것처럼 배경도 달라져야 해").

assets/sprites/field/battlefield.png (챕터 1 마을 어귀) 의 풀·흙·돌·나뭇잎을 챕터 분위기로 다시 칠해
battlefield_ch2..ch5.png 를 만든다. 정식 그림이 오면 같은 이름으로 덮어쓰면 된다.

python3 scripts/make_chapter_bg.py [--sheet 비교.png]
"""
import argparse
import colorsys
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets/sprites/field/battlefield.png")

# 종류별 (색상 0~1, 채도 배율, 밝기 배율, 채도 더하기)
MOODS = {
    2: {"name": "여우골 숲", "grass": (0.07, 2.2, 1.05, 0.25), "leaf": (0.03, 2.4, 1.0, 0.35), "dirt": (0.06, 1.2, 1.0, 0.05), "rock": (0.08, 1.0, 1.0, 0.05)},
    3: {"name": "안개 늪", "grass": (0.30, 1.4, 0.82, 0.08), "leaf": (0.36, 1.2, 0.8, 0.05), "dirt": (0.22, 1.1, 0.72, 0.08), "rock": (0.40, 0.8, 0.85, 0.05)},
    4: {"name": "얼음 고개", "grass": (0.58, 0.25, 1.9, 0.0), "leaf": (0.58, 0.25, 1.8, 0.0), "dirt": (0.6, 0.5, 1.35, 0.03), "rock": (0.6, 0.6, 1.4, 0.04)},
    5: {"name": "도깨비 성", "grass": (0.85, 0.7, 0.7, 0.08), "leaf": (0.0, 1.4, 0.8, 0.15), "dirt": (0.99, 1.5, 0.95, 0.12), "rock": (0.95, 0.6, 0.8, 0.06)},
}


def kind(h, s, v):
    if s < 0.12:
        return "rock"
    if 0.14 < h < 0.45:
        return "leaf" if v > 0.42 else "grass"
    return "dirt"


def mood(img, m):
    out = img.copy()
    px = out.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            hh, sm, vm, sa = m[kind(h, s, v)]
            ns = min(1.0, s * sm + sa * (0.4 + v))
            nv = min(1.0, v * vm)
            r2, g2, b2 = colorsys.hsv_to_rgb(hh, ns, nv)
            px[x, y] = (round(r2 * 255), round(g2 * 255), round(b2 * 255), a)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet")
    args = ap.parse_args()
    base = Image.open(SRC).convert("RGBA")
    outs = [base]
    for ch, m in MOODS.items():
        im = mood(base, m)
        im.save(os.path.join(ROOT, "assets/sprites/field/battlefield_ch%d.png" % ch))
        outs.append(im)
        print("챕터 %d %s" % (ch, m["name"]))
    if args.sheet:
        w, h = base.size
        sheet = Image.new("RGBA", (w, h * len(outs) + 4 * (len(outs) - 1)), (20, 16, 24, 255))
        for i, im in enumerate(outs):
            sheet.alpha_composite(im, (0, i * (h + 4)))
        sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(args.sheet)


if __name__ == "__main__":
    main()
