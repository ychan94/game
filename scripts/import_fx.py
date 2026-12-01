"""사용자가 다른 사이트에서 만든 스킬 이펙트를 게임 규격으로 (2026-12-01).

  python3 scripts/import_fx.py --inbox                      # art/incoming/skill_fx/ 안의 그림을 모두
  python3 scripts/import_fx.py <원본 그림> <역할> [--grid 4x4] [--frames 16]

받는 곳 art/incoming/skill_fx/: 파일 이름은 역할(영문 spear 또는 한글 창병) 이 들어가게.
격자는 그림 모양으로 알아낸다 (정사각형 → 4×4, 4:3 → 4×3, 가로로 긴 띠 → 너비/높이 칸).
넣은 그림은 PROTECTED.txt 에 올리고, 원본은 work/<날짜>-사용자이펙트/ 로 옮긴다.

- 격자(기본 4×4)를 왼쪽 위부터 한 장면씩 잘라 96×96 으로 줄이고 한 줄로 잇는다 → assets/sprites/fx/skill_<역할>.png
- 반투명 가장자리는 반 이상이면 불투명, 아니면 투명 (픽셀 아트처럼 또렷하게)
- 색은 밝기 5단 무채색으로 (게임이 병사 유약 색으로 다시 칠한다)
- 배경이 투명이 아니면(검정·흰색) 가장자리 색을 배경으로 보고 지운다
"""
import argparse
import os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TONES = np.array([40, 90, 140, 195, 245])


def to_cells(img, gx, gy, inset=0.02):
    """격자 칸으로 자른다. 칸 사이 격자선이 들어오지 않게 가장자리를 조금(2%) 안쪽으로"""
    w, h = img.size
    cw, ch = w // gx, h // gy
    ix, iy = int(cw * inset), int(ch * inset)
    return [img.crop((c * cw + ix, r * ch + iy, c * cw + cw - ix, r * ch + ch - iy)) for r in range(gy) for c in range(gx)]


def _flood(cand):
    """가장자리에서 시작해 cand 를 따라 이어진 곳 (scipy 없이: 이웃으로 번지기를 반복)"""
    reach = np.zeros_like(cand)
    reach[0, :] = cand[0, :]
    reach[-1, :] = cand[-1, :]
    reach[:, 0] = cand[:, 0]
    reach[:, -1] = cand[:, -1]
    while True:
        g = reach.copy()
        g[1:, :] |= reach[:-1, :]
        g[:-1, :] |= reach[1:, :]
        g[:, 1:] |= reach[:, :-1]
        g[:, :-1] |= reach[:, 1:]
        g &= cand
        if (g == reach).all():
            return reach
        reach = g


def key_background(a):
    """배경이 투명이 아니면(흰색·회색·검정 판) 가장자리에서 이어진 배경색만 지운다 — 그림 안의 흰 빛은 남긴다"""
    if (a[..., 3] < 250).mean() > 0.2:
        return a
    rgb = a[..., :3].astype(int)
    edge = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = np.median(edge, 0)
    d = np.abs(rgb - bg).sum(-1)
    cand = d < 45
    a = a.copy()
    a[..., 3] = np.where(_flood(cand), 0, 255)
    return a


def cell96(cell):
    a = np.array(cell.convert("RGBA"))
    a = key_background(a)
    al = a[..., 3:4] / 255.0
    pm = np.concatenate([a[..., :3] * al, al * 255], -1).astype(np.float32)
    small = np.array(Image.fromarray(pm.astype(np.uint8), "RGBA").resize((96, 96), Image.BOX)).astype(np.float32)
    alpha = small[..., 3] / 255.0
    lum = (small[..., 0] * 0.3 + small[..., 1] * 0.55 + small[..., 2] * 0.15) / np.maximum(alpha, 1e-3)
    q = TONES[np.abs(lum[..., None] - TONES[None, None, :]).argmin(-1)]
    out = np.zeros((96, 96, 4), np.uint8)
    on = alpha >= 0.45
    out[on, 0] = out[on, 1] = out[on, 2] = q[on]
    out[on, 3] = 255
    return out


KO = {"창병": "spear", "궁수": "archer", "방패병": "shield", "도끼병": "axe", "기마병": "cavalry", "투석병": "slinger", "무당": "healer",
      "화차": "cannon", "쌍검무사": "twin", "쌍검": "twin", "장수": "general", "신궁": "sniper", "해치": "haetae", "처용": "cheoyong",
      "청룡": "dragon", "백호": "baekho", "주작": "jujak", "현무": "hyeonmu"}
ROLES = list(dict.fromkeys(KO.values()))
INBOX = os.path.join(ROOT, "art/incoming/skill_fx")


def guess_grid(img):
    w, h = img.size
    if w >= h * 3:
        return max(1, round(w / h)), 1
    if abs(w / h - 4 / 3) < 0.08:
        return 4, 3
    return 4, 4


def role_of(name):
    low = name.lower()
    for r in sorted(ROLES, key=len, reverse=True):
        if r in low:
            return r
    for k in sorted(KO, key=len, reverse=True):
        if k in name:
            return KO[k]
    return None


def convert(src, role, grid=None, frames=0):
    img = Image.open(src)
    gx, gy = grid or guess_grid(img)
    cells = to_cells(img, gx, gy)
    if frames:
        cells = cells[:frames]
    strip = np.concatenate([cell96(c) for c in cells], 1)
    dst = os.path.join(ROOT, "assets/sprites/fx/skill_%s.png" % role)
    Image.fromarray(strip, "RGBA").save(dst)
    print("%s → %s (%d×%d 격자, %d장면, %dx%d)" % (os.path.basename(src), os.path.relpath(dst, ROOT), gx, gy, len(cells), strip.shape[1], strip.shape[0]))
    return os.path.relpath(dst, ROOT)


def protect(path):
    pf = os.path.join(ROOT, "PROTECTED.txt")
    lines = open(pf, encoding="utf-8").read().splitlines()
    if path not in lines:
        with open(pf, "a", encoding="utf-8") as f:
            f.write(path + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src", nargs="?")
    ap.add_argument("role", nargs="?")
    ap.add_argument("--inbox", action="store_true")
    ap.add_argument("--grid", default="")
    ap.add_argument("--frames", type=int, default=0)
    a = ap.parse_args()
    grid = tuple(map(int, a.grid.split("x"))) if a.grid else None
    if a.inbox:
        import datetime
        import shutil
        keep = os.path.join(ROOT, "work", datetime.date.today().isoformat() + "-사용자이펙트")
        os.makedirs(keep, exist_ok=True)
        files = [f for f in sorted(os.listdir(INBOX)) if f.lower().endswith((".png", ".webp", ".jpg", ".jpeg", ".gif"))]
        if not files:
            print("art/incoming/skill_fx/ 가 비어 있습니다")
        for f in files:
            r = role_of(f)
            if r is None:
                print("건너뜀 (역할 이름을 못 찾음):", f)
                continue
            protect(convert(os.path.join(INBOX, f), r, grid, a.frames))
            shutil.move(os.path.join(INBOX, f), os.path.join(keep, f))
        return
    protect(convert(a.src, a.role, grid, a.frames))


if __name__ == "__main__":
    main()
