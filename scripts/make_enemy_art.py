"""챕터별 새 적 그림 (2026-12-01 "적 유닛 새롭게 디자인해서 각 챕터마다 추가해줘").

움직임 시트 12칸(서기 2 · 걷기 6 · 공격 3 · 맞음 1)을 코드로 그려 assets/sprites/enemy/<이름>_sheet.png 와
아이콘 <이름>.png 로 저장한다. 모두 왼쪽(마을 쪽)을 본다. 정식 그림이 오면 같은 이름으로 덮어쓰면 된다.

python3 scripts/make_enemy_art.py [--sheet 비교.png] [--only 이름,이름]
"""
import argparse
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enemy_art_lib import Canvas, ramp, hexc, swing, make_sheet  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets/sprites/enemy")

E = Canvas.ellipse
P = Canvas.poly
S = Canvas.seg
L = Canvas.limb


def eye(c, x, y, col="#ffd84a", big=False):
    c.dots({(x, y)} | ({(x + 1, y)} if big else set()), col)


def legs(c, p, hipx, hipy, foot, col, w=4, spread=3, amp=4.0, boot=None):
    """두 다리 (뒤 다리 먼저). 걷기면 앞뒤로 흔든다"""
    s = swing(p, amp)
    for k, side in ((1, -1), (0, 1)):
        off = s * (1 if side > 0 else -1)
        fx = hipx + side * spread * 0.5 + off
        lift = max(0.0, -off) * 0.5 if p["walk"] is not None else 0
        c.fill(S(hipx + side * spread * 0.5, hipy, fx, foot - 2 - lift, w, w - 1), ramp(col) if k == 0 else ramp(col, dark=tuple(int(v * 0.5) for v in hexc(col))))
        if boot:
            c.fill(E(fx - 1, foot - 1.5 - lift, w * 0.75, 1.8), boot)


# ======================= 챕터 1 =======================
def drum_goblin(c, p):
    """북 도깨비: 배에 붉은 북, 북채를 든 작은 도깨비"""
    b = p["bob"]
    legs(c, p, 32, 46, 60, "#3d4a52", w=4, spread=5, boot="#2a2420")
    c.fill(E(33, 38 + b, 8, 9), "#4f6b70")                       # 몸
    # 북 (등 쪽 끈 + 배 앞 북통)
    c.fill(S(38, 30 + b, 30, 44 + b, 2), "#6a3a2a")
    c.fill(E(27, 41 + b, 7, 8), ramp("#b8432e"))
    c.fill(E(25, 41 + b, 4, 6.5), ramp("#e6d2a8"))                # 북 가죽
    c.dots({(25, 38 + b), (25, 44 + b)}, "#c9a55a")
    # 머리
    c.fill(E(33, 25 + b, 7, 7), "#5d7d80")
    c.fill(P([(36, 19 + b), (40, 11 + b), (38, 20 + b)]), "#d9cfb4")   # 뿔
    c.fill(P([(29, 19 + b), (27, 12 + b), (31, 19 + b)]), "#d9cfb4")
    c.fill(E(34, 19 + b, 6, 2.5), "#2a2a3a")                    # 머리털
    eye(c, 29, 24 + b)
    eye(c, 32, 24 + b)
    c.dots({(28, 28 + b), (29, 28 + b), (30, 28 + b)}, "#e8e0c8")
    # 북채 팔: 공격 때 크게 내려친다
    a = {None: -60, 0: -120, 1: 10, 2: -30}[p["atk"]] if p["atk"] is not None else -60 + swing(p, 10)
    arm, (hx, hy) = L(37, 33 + b, a - 180 if False else a, 9, 3.5, 3)
    c.fill(arm, "#4f6b70")
    stick, (sx, sy) = L(hx, hy, a - 50, 9, 2, 2)
    c.fill(stick, "#c99a5a")
    c.fill(E(sx, sy, 2.2, 2.2), "#e6d2a8")
    if p["atk"] == 1:
        for k in range(3):
            c.light({(20 - k * 2, 34 + k * 3 + b)}, "#ff8a5a")
    if p["hit"]:
        c.px = {(x + 2, y): v for (x, y), v in c.px.items()}


# ======================= 챕터 2 여우골 숲 =======================
def wolf(c, p):
    """늑대 요괴: 네 발, 붉은 눈, 갈기"""
    b = p["bob"]
    s = swing(p, 5)
    lunge = {None: 0, 0: 3, 1: -7, 2: -2}[p["atk"]] if p["atk"] is not None else 0
    if p["hit"]:
        lunge = 3
    x0 = 32 + lunge
    fur = "#5b5a66"
    # 뒷다리·앞다리 (먼 쪽 먼저, 어둡게)
    for k, (lx, ph) in enumerate(((x0 + 12, 1), (x0 - 7, -1), (x0 + 9, -1), (x0 - 10, 1))):
        o = s * ph
        col = ramp("#3e3d48") if k < 2 else ramp(fur)
        c.fill(S(lx, 47 + b, lx + o * 0.6, 54, 4, 3) | S(lx + o * 0.6, 54, lx + o, 59, 3, 2.5), col)
    c.fill(S(x0 + 16, 43 + b, x0 + 24, 36 + b - s * 0.5, 4, 2), ramp("#4a4954"))   # 꼬리
    c.fill(E(x0 + 3, 45 + b, 13, 6.5, -0.08), fur)                                # 몸
    c.fill(P([(x0 - 9, 37 + b), (x0 + 4, 36 + b), (x0 + 1, 44 + b), (x0 - 10, 47 + b)]), "#45444f")   # 갈기
    c.fill(E(x0 - 4, 41 + b, 4, 3), "#7a7884")                                    # 가슴 털
    # 머리
    hy = 39 + b + (2 if p["atk"] == 1 else 0)
    c.fill(E(x0 - 11, hy, 6, 5), fur)
    c.fill(P([(x0 - 15, hy - 1), (x0 - 23, hy + 2), (x0 - 22, hy + 4), (x0 - 14, hy + 4)]), "#6c6a76")   # 주둥이
    if p["atk"] == 1:
        c.fill(P([(x0 - 15, hy + 3), (x0 - 22, hy + 7), (x0 - 14, hy + 6)]), "#4a3a40")   # 벌린 턱
        c.dots({(x0 - 20, hy + 4), (x0 - 18, hy + 5)}, "#f0ecdc")
    c.fill(P([(x0 - 11, hy - 4), (x0 - 9, hy - 11), (x0 - 7, hy - 4)]), "#45444f")   # 귀
    c.fill(P([(x0 - 14, hy - 4), (x0 - 14, hy - 10), (x0 - 11, hy - 4)]), "#3e3d48")
    c.dots({(x0 - 23, hy + 2)}, "#141018")
    eye(c, x0 - 14, hy - 1, "#ff4a3a", big=True)


def fox_fire(c, p):
    """여우불 무녀: 여우 얼굴, 흰 저고리·붉은 치마, 손에 여우불"""
    b = p["bob"]
    lean = -1 if p["atk"] == 1 else (2 if p["hit"] else 0)
    x = 32 + lean
    # 꼬리 (뒤)
    c.fill(S(x + 6, 46 + b, x + 15, 38 + b + swing(p, 2), 5, 7) | E(x + 16, 34 + b + swing(p, 2), 4.5, 5.5), ramp("#d9772f"))
    c.dots({(x + 17, 31 + b + int(swing(p, 2))), (x + 18, 32 + b + int(swing(p, 2)))}, "#f8ead0")
    # 치마 (다리 대신 걷기 때 자락이 흔들린다)
    sw = swing(p, 2)
    c.fill(P([(x - 3, 40 + b), (x + 5, 40 + b), (x + 9 + sw, 59), (x - 8 - sw, 59)]), ramp("#a83a3a"))
    c.dots({(x - 6 - int(sw), 59), (x + 6 + int(sw), 59)}, "#2a1a1e")
    # 저고리
    c.fill(E(x + 1, 36 + b, 6, 6), ramp("#e8e2d4"))
    c.dots({(x - 2, 38 + b), (x - 1, 39 + b), (x - 3, 39 + b)}, "#a83a3a")   # 고름
    # 머리 (여우)
    hy = 24 + b
    c.fill(E(x, hy, 6, 5.5), "#e08a3e")
    c.fill(P([(x - 4, hy + 1), (x - 11, hy + 3), (x - 4, hy + 5)]), "#f2ead8")   # 주둥이
    c.dots({(x - 11, hy + 3)}, "#141018")
    c.fill(P([(x - 1, hy - 4), (x, hy - 12), (x + 3, hy - 4)]), "#c9692a")       # 귀
    c.fill(P([(x + 3, hy - 4), (x + 6, hy - 11), (x + 6, hy - 3)]), "#b55a24")
    eye(c, x - 4, hy - 1, "#ffe066")
    c.dots({(x - 3, hy - 3), (x - 5, hy - 2)}, "#7a2a2a")
    # 팔 + 여우불: 공격 때 앞으로 던진다
    a = {None: 160, 0: 110, 1: 185, 2: 170}[p["atk"]] if p["atk"] is not None else 150 + swing(p, 6)
    arm, (hx, hy2) = L(x - 3, 33 + b, a, 9, 3, 2.5)
    c.fill(arm, ramp("#e8e2d4"))
    fy = hy2 - 4
    c.light(E(hx - 1, fy, 3.5, 4.5), "#ff8a2a")
    c.light(E(hx - 1, fy + 1, 2, 2.5), "#ffe08a")
    c.light({(int(hx) - 1, int(fy) - 5), (int(hx), int(fy) - 6)}, "#ff6a1a")


def boar(c, p):
    """멧돼지 요괴 (큰 칸): 굽은 엄니, 곤두선 갈기, 새끼줄"""
    b = p["bob"]
    s = swing(p, 6)
    lunge = {None: 0, 0: 5, 1: -10, 2: -3}[p["atk"]] if p["atk"] is not None else 0
    if p["hit"]:
        lunge = 4
    x0 = 48 + lunge
    for k, (lx, ph) in enumerate(((x0 + 17, 1), (x0 - 9, -1), (x0 + 13, -1), (x0 - 13, 1))):
        o = s * ph
        col = ramp("#3a2a24") if k < 2 else ramp("#5a4234")
        c.fill(S(lx, 72 + b, lx + o, 90, 7, 5), col)
        c.fill(E(lx + o, 90, 4, 2), "#241a18")
    c.fill(E(x0 + 3, 67 + b, 22, 13), ramp("#5e4436"))                 # 몸
    for i in range(7):                                                  # 갈기
        bx = x0 - 10 + i * 4
        c.fill(P([(bx - 2, 57 + b), (bx + 1, 47 + b - (i % 2) * 3), (bx + 3, 57 + b)]), ramp("#3a2a24"))
    c.fill(S(x0 - 2, 56 + b, x0 + 3, 79 + b, 3), "#c9b27a")             # 새끼줄
    c.dots({(x0, 62 + b), (x0 + 1, 68 + b), (x0 + 2, 74 + b)}, "#8a7448")
    c.fill(S(x0 + 25, 64 + b, x0 + 31, 60 + b - s * 0.4, 3, 2), "#3a2a24")   # 꼬리
    hy = 66 + b + (4 if p["atk"] in (0, 1) else 0)
    c.fill(E(x0 - 17, hy, 10, 9), ramp("#5e4436"))                      # 머리
    c.fill(E(x0 - 27, hy + 3, 5, 4.5), ramp("#8a6a5a"))                 # 코
    c.dots({(x0 - 30, hy + 2), (x0 - 30, hy + 4)}, "#2a1a18")
    c.fill(S(x0 - 24, hy + 6, x0 - 31, hy - 2, 3, 2), ramp("#efe6cc"))  # 엄니
    c.fill(P([(x0 - 15, hy - 8), (x0 - 12, hy - 16), (x0 - 10, hy - 7)]), "#4a3428")   # 귀
    eye(c, x0 - 20, hy - 2, "#ff4a2a", big=True)
    if p["atk"] == 1:
        for k in range(4):
            c.light({(x0 + 30 + k * 3, 86 - k * 2)}, "#b8a890")


def tree_spirit(c, p):
    """나무 정령: 걸어 다니는 그루터기, 단풍 머리, 초록 눈빛"""
    b = p["bob"]
    s = swing(p, 3)
    x = 32
    for k, side in ((0, 1), (1, -1)):                                  # 뿌리 다리
        o = s * side
        c.fill(S(x + side * 3, 50, x + side * 6 + o, 59, 4, 3) | S(x + side * 6 + o, 59, x + side * 9 + o, 60, 3, 2), ramp("#4a3a2c") if k == 0 else ramp("#6a5240"))
    c.fill(P([(x - 7, 52 + b), (x - 6, 32 + b), (x + 7, 32 + b), (x + 8, 52 + b)]), ramp("#7a5e46"))   # 줄기
    for yy in (38, 44, 49):
        c.dots({(x - 2, yy + b), (x + 3, yy + 1 + b)}, "#5a4434")
    c.fill(E(x - 2, 42 + b, 3, 3.5), "#2a1e18")                         # 입 구멍
    # 팔 가지: 공격 때 들어 올린다
    a = {None: 200, 0: 240, 1: 170, 2: 190}[p["atk"]] if p["atk"] is not None else 200 + s * 3
    arm, (hx, hy) = L(x - 5, 37 + b, a, 10, 3, 2)
    c.fill(arm, ramp("#6a5240"))
    c.fill(L(hx, hy, a - 40, 4, 2, 1)[0] | L(hx, hy, a + 30, 4, 2, 1)[0], ramp("#6a5240"))
    c.fill(L(x + 6, 36 + b, -30, 8, 3, 2)[0], ramp("#5a4434"))
    # 단풍 머리
    for (dx, dy, r, col) in ((-6, 24, 7, "#a8452a"), (5, 23, 7, "#c46a2a"), (0, 18, 8, "#d8892e"), (-3, 26, 5, "#8a3a24"), (7, 28, 5, "#b0572a")):
        c.fill(E(x + dx, dy + b, r, r * 0.85), ramp(col))
    for (dx, dy) in ((-8, 20), (2, 14), (8, 22), (-2, 22)):
        c.dots({(x + dx, dy + b)}, "#f2c25a")
    c.dots({(x - 5, 36 + b), (x - 4, 36 + b), (x + 1, 36 + b), (x + 2, 36 + b)}, "#9aff7a")   # 눈
    if p["atk"] == 1:
        for k in range(5):
            c.light({(x - 14 + k * 2, 26 - k * 2 + b)}, "#8aff6a")


# ======================= 챕터 3 안개 늪 =======================
def water_ghost(c, p):
    """물귀신: 웅크린 푸르스름한 몸, 젖은 머리칼·물풀, 길게 뻗는 팔"""
    b = p["bob"]
    x = 33
    lean = {None: 0, 0: 2, 1: -4, 2: -1}[p["atk"]] if p["atk"] is not None else 0
    if p["hit"]:
        lean = 3
    legs(c, p, x + 1, 47, 60, "#4a6a66", w=4, spread=5, amp=3)
    c.fill(E(x + 2 + lean * 0.5, 41 + b, 7, 8), ramp("#5f8a80"))                # 몸
    c.fill(P([(x - 2, 36 + b), (x + 9, 36 + b), (x + 10, 52 + b), (x - 4, 50 + b)]), ramp("#3e5a52"))   # 젖은 누더기
    for yy in (44, 48, 51):
        c.dots({(x + 1, yy + b), (x + 6, yy + 1 + b)}, "#2c403c")
    # 팔: 앞으로 길게
    a = {None: 165, 0: 150, 1: 180, 2: 170}[p["atk"]] if p["atk"] is not None else 160 + swing(p, 6)
    for k, (sy, aa) in enumerate(((36, a + 12), (38, a))):
        arm, (hx, hy) = L(x - 1 + lean, sy + b, aa, 12 if p["atk"] != 1 else 15, 3, 2)
        c.fill(arm, ramp("#7aa69a") if k else ramp("#5a8478"))
        c.dots({(int(hx) - 1, int(hy)), (int(hx) - 1, int(hy) + 1)}, "#cfe8df")
    # 머리 + 머리칼이 얼굴을 덮는다
    hx0 = x - 2 + lean
    c.fill(E(hx0, 28 + b, 6, 6), ramp("#8ab8ac"))
    c.fill(P([(hx0 - 6, 26 + b), (hx0 + 7, 21 + b), (hx0 + 10, 44 + b), (hx0 + 4, 46 + b), (hx0 + 1, 34 + b), (hx0 - 4, 38 + b)]), ramp("#1e2a2e"))
    for k in range(4):
        c.dots({(hx0 + 2 + k * 2, 36 + k * 3 + b)}, "#3a6a4a")       # 물풀
    eye(c, hx0 - 4, 28 + b, "#d8fff2")
    c.dots({(hx0 - 4, 31 + b)}, "#2a3a3a")
    for k in range(3):
        c.light({(x - 3 + k * 5, 55 + (p["i"] + k) % 4)}, "#7ac8e8")     # 물방울


def toad(c, p):
    """독두꺼비: 납작 엎드린 큰 두꺼비, 노란 사마귀, 보랏빛 독주머니"""
    b = p["bob"]
    s = swing(p, 2)
    hop = 3 if p["walk"] is not None and p["i"] % 3 == 0 else 0
    x = 33
    y = 50 - hop
    c.fill(S(x + 8, y + 4, x + 14 + s, 59, 6, 4) | E(x + 13 + s, 59, 5, 1.8), ramp("#3a5a2a"))   # 뒷다리
    c.fill(E(x + 2, y, 13, 9), ramp("#5e8a3a"))                     # 몸
    c.fill(E(x - 3, y + 5, 8, 4), ramp("#c9c27a"))                  # 배
    for (dx, dy) in ((4, -6), (9, -3), (0, -4), (11, 2), (6, 1)):
        c.fill(E(x + dx, y + dy, 1.5, 1.2), ramp("#c9b23a"))        # 사마귀
    c.fill(S(x - 6, y + 4, x - 9 - s, 59, 4, 3), ramp("#4a7032"))   # 앞다리
    # 머리 + 입
    mo = {None: 0, 0: 1, 1: 4, 2: 1}[p["atk"]] if p["atk"] is not None else 0
    c.fill(E(x - 8, y - 4, 7, 5), ramp("#6a9a44"))
    if mo:
        c.fill(P([(x - 15, y - 2), (x - 6, y - 1), (x - 14, y + mo)]), "#7a2a4a")
    c.fill(E(x - 7, y - 9, 2.5, 2.5), ramp("#6a9a44"))              # 눈 볼록
    eye(c, x - 8, y - 9, "#ffd23a", big=True)
    c.dots({(x - 8, y - 10)}, "#141018")
    c.fill(E(x - 9, y + 2 + (1 if mo else 0), 4, 3 + (1 if mo else 0)), ramp("#9a5ac0"))   # 독주머니
    if p["atk"] == 1:
        c.light(E(x - 19, y - 2, 2.5, 2), "#9aff4a")


def turtle(c, p):
    """자라 요괴 (큰 칸): 두 발로 선 자라, 큰 등껍질, 둥근 방패"""
    b = p["bob"]
    x = 46
    lean = {None: 0, 0: 3, 1: -5, 2: -1}[p["atk"]] if p["atk"] is not None else 0
    if p["hit"]:
        lean = 4
    legs(c, p, x + 2, 76, 92, "#5a7a4a", w=7, spread=9, amp=4, boot="#3a4a30")
    c.fill(E(x + 9, 62 + b, 16, 18), ramp("#4a5a34", "#6a7a48", "#2c3620"))   # 등껍질
    for (dx, dy) in ((0, -8), (8, 0), (-2, 8), (12, 10), (10, -10)):
        c.fill(Canvas.poly([(x + 9 + dx - 4, 62 + b + dy), (x + 9 + dx, 62 + b + dy - 4), (x + 9 + dx + 4, 62 + b + dy), (x + 9 + dx, 62 + b + dy + 4)]), ramp("#5a6a3c"))
    c.fill(E(x - 1 + lean * 0.5, 66 + b, 9, 13), ramp("#c9b57a"))  # 배딱지
    for yy in (58, 64, 70, 76):
        c.dots({(x - 5 + lean // 2 + k, yy + b) for k in range(8)}, "#a8945a")
    # 목·머리 (뱀처럼 길다)
    hx = x - 9 + lean
    c.fill(S(x - 2 + lean * 0.5, 54 + b, hx, 44 + b, 6, 5), ramp("#6a8a52"))
    c.fill(E(hx - 3, 42 + b, 7, 5.5), ramp("#6a8a52"))
    c.fill(P([(hx - 10, 42 + b), (hx - 4, 45 + b), (hx - 10, 45 + b)]), "#3a4a2c")
    eye(c, hx - 6, 40 + b, "#ff9a2a", big=True)
    # 앞팔 + 둥근 방패
    a = {None: 120, 0: 90, 1: 175, 2: 150}[p["atk"]] if p["atk"] is not None else 120 + swing(p, 6)
    arm, (ax, ay) = L(x - 3 + lean, 57 + b, a, 12, 5, 4)
    c.fill(arm, ramp("#6a8a52"))
    c.fill(E(ax - 2, ay, 7, 9), ramp("#7a6a4a"))
    c.fill(E(ax - 2, ay, 3, 4), ramp("#b89a5a"))


def marsh_shaman(c, p):
    """늪 무당: 갈대 삿갓, 이끼 도롱이, 보랏불 호리병 지팡이"""
    b = p["bob"]
    x = 33
    legs(c, p, x, 49, 60, "#4a4438", w=3.5, spread=4, amp=3)
    c.fill(P([(x - 7, 34 + b), (x + 8, 34 + b), (x + 11, 53 + b), (x - 10, 53 + b)]), ramp("#4f6a3a"))   # 도롱이
    for k in range(6):
        c.dots({(x - 8 + k * 3, 53 + b), (x - 8 + k * 3, 52 + b)}, "#2e4024")
    c.fill(E(x - 1, 29 + b, 5, 5), ramp("#b89a7a"))                    # 얼굴
    eye(c, x - 4, 29 + b, "#d6a8ff")
    c.fill(P([(x - 12, 27 + b), (x + 1, 15 + b), (x + 13, 27 + b)]), ramp("#b8a46a"))   # 삿갓
    for k in range(5):
        c.dots({(x - 9 + k * 5, 26 + b)}, "#8a7848")
    # 지팡이 + 호리병 등
    a = {None: 0, 0: -20, 1: 25, 2: 8}[p["atk"]] if p["atk"] is not None else swing(p, 4)
    sx, sy = x - 10 + a * 0.15, 30 + b
    c.fill(S(sx + 2, 60, sx - a * 0.1, sy - 6, 2), ramp("#6a5240"))
    gx, gy = sx - a * 0.1, sy - 9
    c.fill(E(gx, gy, 3, 3.5), ramp("#c9a86a"))
    c.light(E(gx, gy - 4, 2.5, 3), "#c07aff")
    c.light({(int(gx), int(gy) - 8)}, "#e8c8ff")
    c.fill(S(x - 5, 37 + b, sx, sy + 3, 3), ramp("#b89a7a"))


# ======================= 챕터 4 얼음 고개 =======================
def snow_imp(c, p):
    """눈 도깨비: 동그란 흰 털, 외뿔, 푸른 얼굴, 빠르다"""
    b = p["bob"]
    x = 32
    legs(c, p, x, 50, 60, "#cfd8e4", w=4, spread=5, amp=5, boot="#6a7a90")
    c.fill(E(x + 1, 42 + b, 10, 9), ramp("#e8eef6", "#ffffff", "#a8b4c8"))   # 털 몸
    for (dx, dy) in ((-8, 46), (9, 45), (-2, 50), (5, 50)):
        c.fill(E(x + dx, dy + b, 2.5, 2.5), ramp("#dfe6f0"))
    c.fill(E(x - 3, 33 + b, 6.5, 6), ramp("#7aa0c8"))                       # 얼굴
    c.fill(P([(x - 2, 28 + b), (x + 1, 17 + b), (x + 3, 28 + b)]), ramp("#bfe4ff"))   # 외뿔(얼음)
    eye(c, x - 7, 32 + b, "#ffe04a")
    eye(c, x - 4, 32 + b, "#ffe04a")
    c.dots({(x - 7, 36 + b), (x - 6, 36 + b), (x - 5, 37 + b)}, "#1a2a3a")
    a = {None: 170, 0: 120, 1: 190, 2: 180}[p["atk"]] if p["atk"] is not None else 160 + swing(p, 25)
    arm, (hx, hy) = L(x - 6, 41 + b, a, 8, 3.5, 3)
    c.fill(arm, ramp("#e8eef6", "#ffffff", "#a8b4c8"))
    c.fill(E(hx, hy, 2.5, 2.5), ramp("#7aa0c8"))   # 손톱 쥔 주먹
    if p["walk"] is not None:
        c.light({(x + 14, 58), (x + 17, 57)}, "#e8f4ff")


def ice_archer(c, p):
    """고드름 궁귀: 해진 갑옷의 푸른 원혼 궁수, 얼음 활"""
    b = p["bob"]
    x = 33
    lean = 2 if p["hit"] else 0
    legs(c, p, x + lean, 47, 60, "#4a5a72", w=3.5, spread=5, amp=3.5, boot="#2a3446")
    c.fill(P([(x - 5, 33 + b), (x + 6, 33 + b), (x + 8, 49 + b), (x - 6, 49 + b)]), ramp("#5a6e8c"))   # 갑옷
    for yy in (37, 41, 45):
        c.dots({(x - 4 + k, yy + b) for k in range(0, 12, 2)}, "#3a4a62")
    c.fill(P([(x + 4, 35 + b), (x + 13, 52 + b), (x + 7, 52 + b)]), ramp("#7a8aa8"))   # 찢긴 망토
    c.fill(S(x + 8, 32 + b, x + 10, 42 + b, 3), ramp("#6a5a4a"))                    # 화살통
    c.dots({(x + 8, 30 + b), (x + 10, 30 + b)}, "#bfe4ff")
    c.fill(E(x - 1, 27 + b, 5.5, 5.5), ramp("#a8c8e8"))                             # 창백한 얼굴
    c.fill(P([(x - 3, 21 + b), (x + 10, 22 + b), (x + 12, 34 + b), (x + 4, 30 + b)]), ramp("#dfeeff"))   # 흰 머리칼
    eye(c, x - 4, 27 + b, "#7af0ff")
    # 활: 당기면 화살이 걸린다
    pull = {None: 0, 0: 3, 1: 0, 2: 1}[p["atk"]] if p["atk"] is not None else 0
    bx = x - 9
    by = 36 + b
    bow = set()
    for k in range(-9, 10):
        bow |= {(int(bx - 3 + (k * k) / 14.0), by + k)}
    c.fill(bow | {(q[0] + 1, q[1]) for q in bow}, ramp("#bfe4ff", "#8ac8f0", "#4a7aa8"))
    c.dots({(bx + pull, by + k) for k in range(-8, 9) if abs(k) > 0}, "#e8f4ff")
    c.fill(S(x - 3, 34 + b, bx + pull + 1, by, 3), ramp("#a8c8e8"))
    if p["atk"] in (0, 1):
        c.dots({(bx - 6 + k, by) for k in range(0, 10 + pull)}, "#dfeeff")
        c.light({(bx - 8, by), (bx - 7, by - 1), (bx - 7, by + 1)}, "#ffffff")


def yeti(c, p):
    """설인 (큰 칸): 흰 텁수룩한 거구, 푸른 얼굴, 큰 주먹"""
    b = p["bob"]
    x = 48
    lean = {None: 0, 0: 4, 1: -4, 2: 0}[p["atk"]] if p["atk"] is not None else 0
    if p["hit"]:
        lean = 5
    fur = ramp("#e4eaf2", "#ffffff", "#9aa6bc")
    legs(c, p, x + 3, 76, 92, "#c8d2e0", w=9, spread=11, amp=4, boot="#5a6a80")
    c.fill(E(x + 3 + lean * 0.4, 60 + b, 19, 20), fur)                       # 몸
    for k in range(9):
        c.dots({(x - 10 + k * 3, 74 + b + (k % 2)), (x - 10 + k * 3, 75 + b + (k % 2))}, "#b8c2d4")
    # 뒤팔
    c.fill(S(x + 16, 52 + b, x + 20, 76 + b - swing(p, 3), 8, 7), ramp("#d0d8e6", "#e8eef6", "#8a96ac"))
    # 머리
    hx = x - 8 + lean
    c.fill(E(hx, 44 + b, 9, 8), fur)
    c.fill(E(hx - 3, 47 + b, 6, 5), ramp("#6a8ab4"))                         # 얼굴
    eye(c, hx - 6, 45 + b, "#ff5a3a", big=True)
    eye(c, hx - 2, 45 + b, "#ff5a3a", big=True)
    c.dots({(hx - 7 + k, 50 + b) for k in range(6)}, "#1e2a3e")
    c.dots({(hx - 6, 51 + b), (hx - 2, 51 + b)}, "#f0f4ff")
    # 앞팔: 공격 때 머리 위로 들었다가 내려찍는다
    a = {None: 110, 0: -100, 1: 100, 2: 120}[p["atk"]] if p["atk"] is not None else 110 + swing(p, 8)
    arm, (ax, ay) = L(x - 8 + lean, 54 + b, a, 20, 9, 8)
    c.fill(arm, fur)
    c.fill(E(ax, ay, 6.5, 6), ramp("#6a8ab4"))
    if p["atk"] == 1:
        for k in range(6):
            c.light({(int(ax) - 12 + k * 4, 91 - (k % 2) * 2)}, "#e8f4ff")


def mourner(c, p):
    """곡하는 상여꾼: 삼베 굴건·상복, 요령(손종)을 흔든다"""
    b = p["bob"]
    x = 33
    hemp = ramp("#cfc2a0", "#e6dcc0", "#8f8468")
    legs(c, p, x, 49, 60, "#a89c7c", w=3.5, spread=4, amp=3, boot="#6a6048")
    c.fill(P([(x - 7, 32 + b), (x + 7, 32 + b), (x + 10, 54 + b), (x - 10, 54 + b)]), hemp)   # 상복
    c.dots({(x - 1, 34 + y + b) for y in range(0, 18, 2)}, "#a89c7c")
    c.fill(S(x - 8, 42 + b, x + 9, 41 + b, 2), ramp("#8a7a58"))                           # 새끼 띠
    c.fill(E(x - 1, 27 + b, 5, 5), ramp("#c8c0b0"))                                       # 창백한 얼굴
    c.fill(P([(x - 6, 24 + b), (x - 5, 13 + b), (x + 5, 13 + b), (x + 6, 24 + b)]), hemp)  # 굴건
    for k in range(3):
        c.dots({(x - 4 + k * 4, 14 + b + j) for j in range(0, 10, 3)}, "#a89c7c")
    c.dots({(x - 4, 27 + b), (x - 3, 27 + b)}, "#3a3a4a")
    c.light({(x - 4, 28 + b), (x - 4, 29 + b + p["i"] % 2)}, "#9ac8ff")                   # 눈물
    # 요령 흔드는 팔
    a = {None: 200, 0: 240, 1: 170, 2: 200}[p["atk"]] if p["atk"] is not None else 200 + swing(p, 15)
    arm, (hx, hy) = L(x - 4, 34 + b, a, 9, 3, 2.5)
    c.fill(arm, hemp)
    c.fill(S(hx, hy, hx - 1, hy - 5, 1.5), ramp("#8a7448"))
    c.fill(P([(hx - 4, hy - 4), (hx + 2, hy - 4), (hx + 1, hy - 10), (hx - 3, hy - 10)]), ramp("#d8b048"))
    if p["atk"] == 1 or p["i"] in (0, 4):
        for k in range(3):
            c.light({(int(hx) - 7 - k * 2, int(hy) - 9 + k * 2)}, "#ff7a5a")


# ======================= 챕터 5 도깨비 성 =======================
def spear_goblin(c, p):
    """도깨비 창병: 붉은 살갗, 검은 비늘 갑옷, 붉은 술 단 긴 창"""
    b = p["bob"]
    x = 34
    thrust = {None: 0, 0: 4, 1: -9, 2: -3}[p["atk"]] if p["atk"] is not None else 0
    lean = 2 if p["hit"] else 0
    legs(c, p, x + lean, 46, 60, "#3a2a2e", w=4, spread=6, amp=4, boot="#1e1a1e")
    c.fill(E(x + 1 + lean, 38 + b, 8, 9), ramp("#3a3440"))                   # 갑옷
    for yy in (33, 37, 41, 45):
        c.dots({(x - 6 + k + lean, yy + b) for k in range(0, 14, 3)}, "#5a5466")
    c.fill(E(x + 6, 33 + b, 3.5, 3), ramp("#8a2a2a"))                         # 어깨
    c.fill(E(x - 1 + lean, 25 + b, 6.5, 6.5), ramp("#b84a3a"))                # 얼굴
    c.fill(P([(x - 7 + lean, 22 + b), (x + 6 + lean, 19 + b), (x + 7 + lean, 24 + b), (x - 7 + lean, 25 + b)]), ramp("#2a2630"))   # 투구
    c.fill(P([(x + 2 + lean, 19 + b), (x + 4 + lean, 9 + b), (x + 5 + lean, 19 + b)]), ramp("#e6dcc0"))   # 뿔
    eye(c, x - 5 + lean, 25 + b, "#ffe04a", big=True)
    c.dots({(x - 6 + lean, 29 + b), (x - 4 + lean, 29 + b)}, "#f0ecdc")
    # 창 (수평, 왼쪽으로)
    sy = 37 + b
    sx0 = x + 10 + thrust
    sx1 = x - 22 + thrust
    c.fill(S(sx0, sy + 1, sx1, sy - 1, 2), ramp("#7a5a3a"))
    c.fill(P([(sx1, sy - 4), (sx1 - 7, sy - 1), (sx1, sy + 2)]), ramp("#c8ccd4"))
    c.fill(E(sx1 + 3, sy + 2, 2, 3), ramp("#d83a2a"))
    c.fill(E(x - 3 + thrust * 0.5, 37 + b, 2.5, 2.5), ramp("#b84a3a"))     # 쥔 손


def fire_archer(c, p):
    """불화살 도깨비: 붉은 두건, 짐승 가죽, 불붙은 화살"""
    b = p["bob"]
    x = 33
    lean = 2 if p["hit"] else 0
    legs(c, p, x + lean, 47, 60, "#4a3028", w=3.5, spread=5, amp=3.5, boot="#241a18")
    c.fill(E(x + 1 + lean, 39 + b, 7, 8), ramp("#7a5a3a"))                    # 가죽옷
    c.dots({(x - 3 + k + lean, 43 + b) for k in range(0, 10, 2)}, "#5a4028")
    c.fill(S(x + 8, 30 + b, x + 10, 44 + b, 4), ramp("#4a3428"))              # 화살통
    for k in range(3):
        c.light({(x + 7 + k * 2, 28 + b - (p["i"] + k) % 2)}, "#ff9a3a")
    c.fill(E(x - 1 + lean, 27 + b, 6, 6), ramp("#5a8a7a"))                    # 얼굴 (푸른 도깨비)
    c.fill(P([(x - 7 + lean, 26 + b), (x - 4 + lean, 19 + b), (x + 6 + lean, 19 + b), (x + 9 + lean, 30 + b), (x + 4 + lean, 25 + b)]), ramp("#b8302a"))   # 두건
    eye(c, x - 5 + lean, 27 + b, "#ffe04a", big=True)
    pull = {None: 0, 0: 3, 1: 0, 2: 1}[p["atk"]] if p["atk"] is not None else 0
    bx, by = x - 9, 37 + b
    bow = set()
    for k in range(-8, 9):
        bow |= {(int(bx - 3 + (k * k) / 13.0), by + k)}
    c.fill(bow | {(q[0] + 1, q[1]) for q in bow}, ramp("#8a5a3a"))
    c.dots({(bx + pull, by + k) for k in range(-7, 8)}, "#d8ccb0")
    c.fill(S(x - 3, 35 + b, bx + pull + 1, by, 3), ramp("#5a8a7a"))
    if p["atk"] in (0, 1):
        c.dots({(bx - 6 + k, by) for k in range(0, 10 + pull)}, "#8a6a4a")
        c.light(E(bx - 8, by - 1, 2.5, 2), "#ff8a2a")
        c.light({(bx - 9, by - 3)}, "#ffe08a")


def rock_thrower(c, p):
    """투석 도깨비 (큰 칸): 바위를 머리 위로 든 회색 거구"""
    b = p["bob"]
    x = 50
    skin = ramp("#6a7078")
    legs(c, p, x + 2, 74, 92, "#5a6068", w=8, spread=10, amp=4, boot="#2a2a30")
    c.fill(E(x + 2, 60 + b, 15, 15), skin)                                  # 몸
    c.fill(P([(x - 12, 66 + b), (x + 16, 66 + b), (x + 14, 78 + b), (x - 10, 78 + b)]), ramp("#7a5a3a"))   # 가죽 치마
    c.dots({(x - 8 + k, 72 + b) for k in range(0, 22, 3)}, "#5a4028")
    hx = x - 6
    c.fill(E(hx, 44 + b, 8, 7.5), skin)
    c.fill(P([(hx + 1, 37 + b), (hx + 4, 28 + b), (hx + 6, 38 + b)]), ramp("#e6dcc0"))   # 뿔
    eye(c, hx - 5, 43 + b, "#ffe04a", big=True)
    c.dots({(hx - 6 + k, 48 + b) for k in range(5)}, "#2a2a30")
    c.dots({(hx - 5, 49 + b), (hx - 2, 49 + b)}, "#f0ecdc")
    # 바위: 들고 있다가(서기·걷기) 뒤로 젖혔다(준비) 던진 뒤(때림) 빈손
    if p["atk"] == 0:
        rx, ry = x + 12, 22 + b
    elif p["atk"] in (1, 2):
        rx, ry = None, None
    else:
        rx, ry = x, 20 + b
    arm = ramp("#7a828c", "#8a929c", "#4a5058")
    for side in (1, -1):
        tx = (rx if rx is not None else x - 18) + side * 10
        ty = (ry + 4) if ry is not None else 54 + b
        c.fill(S(x + side * 12, 52 + b, tx, ty, 6, 5), arm)
        c.fill(E(tx, ty, 3.5, 3.5), arm)
    if rx is not None:
        c.fill(E(rx, ry, 11, 9), ramp("#8a8078", "#a89c90", "#5a524c"))
        c.dots({(rx - 3, ry - 2), (rx + 4, ry + 3), (rx - 6, ry + 3)}, "#6a625a")


def shaman(c, p):
    """방망이 주술사: 늙은 도깨비, 염주, 금빛 도깨비방망이"""
    b = p["bob"]
    x = 33
    legs(c, p, x, 49, 60, "#3a2a3a", w=3.5, spread=4, amp=3, boot="#1e1a1e")
    c.fill(P([(x - 7, 33 + b), (x + 8, 33 + b), (x + 11, 54 + b), (x - 10, 54 + b)]), ramp("#5a3a6a"))   # 도포
    c.fill(P([(x - 2, 33 + b), (x + 3, 33 + b), (x + 4, 54 + b), (x - 3, 54 + b)]), ramp("#7a2a3a"))   # 앞섶
    for k in range(7):
        c.dots({(x - 6 + k * 2, 34 + b + abs(3 - k))}, "#e6d27a")               # 염주
    c.fill(E(x - 1, 26 + b, 6, 6), ramp("#7a8a9a"))                            # 얼굴
    c.fill(P([(x - 6, 30 + b), (x + 3, 30 + b), (x - 1, 40 + b)]), ramp("#e8e4dc"))   # 흰 수염
    c.fill(P([(x + 1, 21 + b), (x + 6, 12 + b), (x + 5, 22 + b)]), ramp("#e6dcc0"))
    c.fill(P([(x - 4, 21 + b), (x - 6, 14 + b), (x - 2, 21 + b)]), ramp("#e6dcc0"))
    eye(c, x - 5, 25 + b, "#ffcf3a")
    # 방망이: 머리 위로 들어 빛낸다
    a = {None: 230, 0: 260, 1: 200, 2: 220}[p["atk"]] if p["atk"] is not None else 230 + swing(p, 6)
    arm, (hx, hy) = L(x - 4, 35 + b, a, 9, 3, 2.5)
    c.fill(arm, ramp("#5a3a6a"))
    club, (cx, cy) = L(hx, hy, a - 20, 10, 3, 6)
    c.fill(club, ramp("#e8c050", "#d0a030", "#8a6418"))
    for k in range(3):
        c.dots({(int(hx + (cx - hx) * (0.4 + k * 0.2)), int(hy + (cy - hy) * (0.4 + k * 0.2)))}, "#6a4a10")
    if p["atk"] in (0, 1) or p["i"] % 2 == 0:
        c.light({(int(cx) - 1, int(cy) - 4), (int(cx) + 3, int(cy) - 2), (int(cx) - 4, int(cy))}, "#fff0a0")


def bomber(c, p):
    """불폭탄 도깨비: 등에 불붙은 화약 단지를 진 작은 도깨비"""
    b = p["bob"]
    x = 32
    legs(c, p, x, 49, 60, "#3a4a3a", w=3.5, spread=5, amp=5, boot="#1e1a1e")
    c.fill(E(x + 9, 38 + b, 9, 9), ramp("#3a3030", "#4a3c38", "#221a1a"))   # 화약 단지
    c.fill(S(x + 2, 32 + b, x + 15, 43 + b, 2), ramp("#a89060"))              # 끈
    c.fill(E(x + 9, 29 + b, 3, 1.5), ramp("#7a6a5a"))
    c.fill(S(x + 9, 28 + b, x + 13, 22 + b, 1), ramp("#a89060"))             # 심지
    f = p["i"] % 3
    c.light({(x + 13, 21 + b - f), (x + 14, 20 + b - f), (x + 12, 20 + b)}, "#ffd04a")
    c.light({(x + 13, 19 + b - f)}, "#ff6a1a")
    c.fill(E(x - 1, 41 + b, 6, 7), ramp("#7a9a5a"))                          # 몸
    c.fill(E(x - 3, 30 + b, 6, 6), ramp("#8aaa6a"))                          # 머리
    c.fill(P([(x - 1, 25 + b), (x + 1, 18 + b), (x + 2, 25 + b)]), ramp("#e6dcc0"))
    eye(c, x - 7, 29 + b, "#ff6a3a", big=True)
    c.dots({(x - 7, 33 + b), (x - 6, 34 + b), (x - 5, 33 + b), (x - 4, 34 + b)}, "#f0ecdc")   # 히죽
    a = {None: 160, 0: 130, 1: 200, 2: 180}[p["atk"]] if p["atk"] is not None else 150 + swing(p, 25)
    arm, (hx, hy) = L(x - 4, 38 + b, a, 7, 3, 2.5)
    c.fill(arm, ramp("#7a9a5a"))
    if p["atk"] == 1:
        c.light(E(x - 4, 40, 10, 8), "#ffb04a")
        c.light(E(x - 4, 40, 5, 4), "#fff0b0")


ENEMIES = {
    "drum_goblin": (drum_goblin, 64), "wolf": (wolf, 64), "fox_fire": (fox_fire, 64), "boar": (boar, 96),
    "tree_spirit": (tree_spirit, 64), "water_ghost": (water_ghost, 64), "toad": (toad, 64), "turtle": (turtle, 96),
    "marsh_shaman": (marsh_shaman, 64), "snow_imp": (snow_imp, 64), "ice_archer": (ice_archer, 64), "yeti": (yeti, 96),
    "mourner": (mourner, 64), "spear_goblin": (spear_goblin, 64), "fire_archer": (fire_archer, 64),
    "rock_thrower": (rock_thrower, 96), "shaman": (shaman, 64), "bomber": (bomber, 64),
}


def night_grade(img):
    """기존 적 그림(밤 색감)에 맞게: 채도 낮추고 조금 어둡게. 밝은 빛 픽셀(불꽃 등)은 그대로"""
    import colorsys
    px = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = px[x, y]
            if not a:
                continue
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if v > 0.95 and s > 0.4:
                continue
            r2, g2, b2 = colorsys.hsv_to_rgb(h, s * 0.72, v * 0.9)
            px[x, y] = (round(r2 * 255), round(g2 * 255), round(b2 * 255), a)
    return img


def crisp(img, colors):
    """픽셀 아트 규칙: 투명 아니면 불투명 · 색 수 제한 (scripts/check_sprites.py)"""
    a = img.getchannel("A").point(lambda v: 255 if v >= 110 else 0)
    rgb = img.convert("RGB").quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    out = rgb.convert("RGBA")
    out.putalpha(a)
    return out


def hit_flash(sheet, size):
    """맞음 칸(11): 몸을 살짝 뒤로 젖히고 밝게"""
    fr = sheet.crop((11 * size, 0, 12 * size, size))
    px = fr.load()
    for y in range(size):
        for x in range(size):
            r, g, b, a = px[x, y]
            if a:
                px[x, y] = (min(255, r + 50), min(255, g + 40), min(255, b + 40), a)
    sheet.paste(fr.rotate(-6, resample=Image.NEAREST, center=(size // 2, size - 4)), (11 * size, 0))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet")
    ap.add_argument("--only")
    args = ap.parse_args()
    names = args.only.split(",") if args.only else list(ENEMIES)
    rows = []
    for n in names:
        fn, size = ENEMIES[n]
        sheet = night_grade(make_sheet(fn, size))
        hit_flash(sheet, size)
        sheet = crisp(sheet, 32)
        sheet.save(os.path.join(OUT, "%s_sheet.png" % n))
        # 아이콘: 서기 첫 칸을 반으로 (32 / 48) — 기존 아이콘과 같은 크기, 반투명 없이 색 24개 이하
        icon = crisp(sheet.crop((0, 0, size, size)).resize((size // 2, size // 2), Image.BOX), 20)
        icon.save(os.path.join(OUT, "%s.png" % n))
        rows.append((n, sheet, size))
        print(n)
    if args.sheet:
        W = 64 * 12
        hts = [64 for _ in rows]
        out = Image.new("RGBA", (W, sum(hts) + 4 * len(rows)), (34, 34, 44, 255))
        y = 0
        for (n, sh, size) in rows:
            if size != 64:
                sh = sh.resize((sh.width * 64 // size, 64), Image.NEAREST)
            out.alpha_composite(sh, (0, y))
            y += 68
        out.resize((out.width * 2, out.height * 2), Image.NEAREST).save(args.sheet)


if __name__ == "__main__":
    main()
