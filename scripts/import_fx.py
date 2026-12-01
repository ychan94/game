"""사용자가 다른 사이트에서 만든 스킬 이펙트를 게임 규격으로 (2026-12-01).

  python3 scripts/import_fx.py <원본 그림> <역할> [--grid 4x4] [--frames 16]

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


def to_cells(img, gx, gy):
    w, h = img.size
    cw, ch = w // gx, h // gy
    return [img.crop((c * cw, r * ch, c * cw + cw, r * ch + ch)) for r in range(gy) for c in range(gx)]


def key_background(a):
    """투명 배경이 아니면 가장자리 색과 가까운 것을 투명으로"""
    if (a[..., 3] < 250).mean() > 0.2:
        return a
    edge = np.concatenate([a[0, :, :3], a[-1, :, :3], a[:, 0, :3], a[:, -1, :3]]).mean(0)
    d = np.abs(a[..., :3].astype(int) - edge).sum(-1)
    a = a.copy()
    a[..., 3] = np.where(d < 60, 0, 255)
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("role")
    ap.add_argument("--grid", default="4x4")
    ap.add_argument("--frames", type=int, default=0)
    a = ap.parse_args()
    gx, gy = map(int, a.grid.split("x"))
    cells = to_cells(Image.open(a.src), gx, gy)
    if a.frames:
        cells = cells[: a.frames]
    strip = np.concatenate([cell96(c) for c in cells], 1)
    dst = os.path.join(ROOT, "assets/sprites/fx/skill_%s.png" % a.role)
    Image.fromarray(strip, "RGBA").save(dst)
    print(dst, strip.shape[1], "x", strip.shape[0], len(cells), "장면")


if __name__ == "__main__":
    main()
