"""적 그림을 코드로 그리는 작은 도구 (make_enemy_art.py 가 쓴다).

부품(타원·다각형·팔다리)을 뒤에서 앞으로 쌓는다. 부품마다 위왼쪽 가장자리는 밝게, 아래오른쪽은 어둡게(빛은 왼쪽 위),
앞 부품이 뒤 부품을 덮는 경계에는 어두운 선, 맨 바깥에는 외곽선을 둘러 기존 도트 그림체(외곽선·3단 명암)에 맞춘다.
"""
import math
from PIL import Image


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def ramp(base, light=None, dark=None):
    """색 3단: (밝음, 보통, 어두움)"""
    b = hexc(base) if isinstance(base, str) else base
    lt = hexc(light) if isinstance(light, str) else (light or tuple(min(255, int(c * 1.28 + 14)) for c in b))
    dk = hexc(dark) if isinstance(dark, str) else (dark or tuple(int(c * 0.62) for c in b))
    return (lt, b, dk)


class Canvas:
    def __init__(self, size, outline=(18, 14, 22)):
        self.w = self.h = size
        self.px = {}          # (x,y) -> rgb
        self.owner = {}       # (x,y) -> part id
        self.n = 0
        self.outline = outline
        self.glow = {}        # 외곽선을 두르지 않는 빛 (불꽃 등)

    # ---- 모양 → 픽셀 집합 ----
    @staticmethod
    def ellipse(cx, cy, rx, ry, rot=0.0):
        pts = set()
        r = int(max(rx, ry)) + 2
        ca, sa = math.cos(rot), math.sin(rot)
        for y in range(int(cy) - r, int(cy) + r + 1):
            for x in range(int(cx) - r, int(cx) + r + 1):
                dx, dy = x + 0.5 - cx, y + 0.5 - cy
                u = dx * ca + dy * sa
                v = -dx * sa + dy * ca
                if (u / max(rx, 0.5)) ** 2 + (v / max(ry, 0.5)) ** 2 <= 1.0:
                    pts.add((x, y))
        return pts

    @staticmethod
    def poly(points):
        pts = set()
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        for y in range(int(min(ys)) - 1, int(max(ys)) + 2):
            for x in range(int(min(xs)) - 1, int(max(xs)) + 2):
                px, py = x + 0.5, y + 0.5
                inside = False
                j = len(points) - 1
                for i in range(len(points)):
                    xi, yi = points[i]
                    xj, yj = points[j]
                    if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi + 1e-9) + xi:
                        inside = not inside
                    j = i
                if inside:
                    pts.add((x, y))
        return pts

    @staticmethod
    def seg(x0, y0, x1, y1, w0, w1=None):
        """굵기가 변하는 막대 (팔다리)"""
        w1 = w0 if w1 is None else w1
        pts = set()
        L = math.hypot(x1 - x0, y1 - y0)
        steps = max(1, int(L * 2))
        for i in range(steps + 1):
            k = i / steps
            x = x0 + (x1 - x0) * k
            y = y0 + (y1 - y0) * k
            r = (w0 + (w1 - w0) * k) / 2.0
            pts |= Canvas.ellipse(x, y, max(r, 0.5), max(r, 0.5))
        return pts

    @staticmethod
    def limb(x, y, ang, length, w0, w1=None):
        """(x,y) 에서 ang(도, 0=오른쪽, 90=아래) 방향으로 length — 끝점도 돌려준다"""
        a = math.radians(ang)
        x1, y1 = x + math.cos(a) * length, y + math.sin(a) * length
        return Canvas.seg(x, y, x1, y1, w0, w1), (x1, y1)

    # ---- 칠하기 ----
    def fill(self, pts, col, shade=True, line=True, flat=False):
        """col: ramp (밝음, 보통, 어두움) 또는 rgb 하나"""
        if isinstance(col, str):
            col = ramp(col)
        if len(col) == 3 and isinstance(col[0], int):
            col = (col, col, col)
        self.n += 1
        pid = self.n
        for (x, y) in pts:
            if not (0 <= x < self.w and 0 <= y < self.h):
                continue
            c = col[1]
            if shade and not flat:
                if (x - 1, y - 1) not in pts or (x, y - 1) not in pts:
                    c = col[0]
                if (x + 1, y + 1) not in pts or (x, y + 1) not in pts or ((x + 1, y + 2) not in pts and (x + 2, y + 1) not in pts):
                    c = col[2]
            edge = any((x + dx, y + dy) not in pts for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if line and edge and (x, y) in self.px and self.owner.get((x, y), 0) != pid:
                # 앞 부품이 뒤 부품을 덮는 경계: 어둡게 (부품이 또렷이 갈라 보이게)
                c = tuple(int(v * 0.55) for v in col[2])
            self.px[(x, y)] = c
            self.owner[(x, y)] = pid
            self.glow.pop((x, y), None)

    def dots(self, pts, rgb):
        """명암 없이 한 색 (눈·무늬)"""
        rgb = hexc(rgb) if isinstance(rgb, str) else rgb
        for p in pts:
            if 0 <= p[0] < self.w and 0 <= p[1] < self.h:
                self.px[p] = rgb
                self.owner[p] = -1

    def light(self, pts, rgb):
        """외곽선 없는 빛 (불꽃·도깨비불): 다른 픽셀 위에 그리고, 바깥에 있으면 외곽선을 안 두른다"""
        rgb = hexc(rgb) if isinstance(rgb, str) else rgb
        for p in pts:
            if 0 <= p[0] < self.w and 0 <= p[1] < self.h:
                self.glow[p] = rgb

    def image(self, flash=False):
        img = Image.new("RGBA", (self.w, self.h), (0, 0, 0, 0))
        pix = img.load()
        body = set(self.px)
        for (x, y) in body:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (x + dx, y + dy)
                if q not in body and 0 <= q[0] < self.w and 0 <= q[1] < self.h and q not in self.glow:
                    pix[q] = self.outline + (255,)
        for (x, y), c in self.px.items():
            if flash:
                c = tuple(min(255, int(v * 0.4 + 160)) for v in c)
            pix[x, y] = c + (255,)
        for (x, y), c in self.glow.items():
            pix[x, y] = c + (255,)
        return img


# ---- 움직임 (칸 0–1 서기 · 2–7 걷기 · 8–10 공격 준비·때림·돌아옴 · 11 맞음) ----
def pose(i):
    p = {"bob": 0, "walk": None, "atk": None, "hit": False, "i": i}
    if i <= 1:
        p["bob"] = i
    elif i <= 7:
        ph = (i - 2) / 6.0
        p["walk"] = ph
        p["bob"] = 1 if (i - 2) % 3 == 1 else 0
    elif i <= 10:
        p["atk"] = i - 8
    else:
        p["hit"] = True
    return p


def swing(p, amp=1.0):
    """걷기 다리 흔들림 −1…1"""
    if p["walk"] is None:
        return 0.0
    return math.sin(p["walk"] * math.tau) * amp


def make_sheet(draw, size, frames=12, outline=(18, 14, 22)):
    sheet = Image.new("RGBA", (size * frames, size), (0, 0, 0, 0))
    for i in range(frames):
        c = Canvas(size, outline)
        p = pose(i)
        draw(c, p)
        sheet.alpha_composite(c.image(flash=False), (i * size, 0))
    return sheet
