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


BG = None   # 그림 전체의 바탕색 (convert 가 정한다). 칸 가장자리가 그림으로 꽉 찬 장면도 바탕을 알 수 있게


def key_background(a):
    """배경이 투명이 아니면(흰색·회색·검정 판) 가장자리에서 이어진 배경색만 지운다 — 그림 안의 흰 빛은 남긴다"""
    if (a[..., 3] < 250).mean() > 0.2:
        return a
    rgb = a[..., :3].astype(int)
    edge = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = BG if BG is not None else np.median(edge, 0)
    d = np.abs(rgb - bg).sum(-1)
    cand = d < 45
    a = a.copy()
    a[..., 3] = np.where(_flood(cand), 0, 255)
    return a


def cell96(cell, size=96, color=False):
    """한 장면 → size×size, 또렷한 픽셀. color=False 면 무채색 5단(스킬), True 면 색 그대로 32색(합동 기술)"""
    a = np.array(cell.convert("RGBA"))
    a = key_background(a)
    al = a[..., 3:4] / 255.0
    pm = np.concatenate([a[..., :3] * al, al * 255], -1).astype(np.float32)
    small = np.array(Image.fromarray(pm.astype(np.uint8), "RGBA").resize((size, size), Image.BOX)).astype(np.float32)
    alpha = small[..., 3] / 255.0
    rgb = small[..., :3] / np.maximum(alpha, 1e-3)[..., None]
    out = np.zeros((size, size, 4), np.uint8)
    on = alpha >= 0.45
    if color:
        q = np.array(Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB").quantize(32, method=Image.Quantize.MEDIANCUT).convert("RGB"))
        out[on, :3] = q[on]
    else:
        lum = rgb[..., 0] * 0.3 + rgb[..., 1] * 0.55 + rgb[..., 2] * 0.15
        qg = TONES[np.abs(lum[..., None] - TONES[None, None, :]).argmin(-1)]
        out[on, 0] = out[on, 1] = out[on, 2] = qg[on]
    out[on, 3] = 255
    return out


KO = {"창병": "spear", "궁수": "archer", "방패병": "shield", "도끼병": "axe", "기마병": "cavalry", "투석병": "slinger", "무당": "healer",
      "화차": "cannon", "쌍검무사": "twin", "쌍검": "twin", "장수": "general", "신궁": "sniper", "해치": "haetae", "처용": "cheoyong",
      "청룡": "dragon", "백호": "baekho", "주작": "jujak", "현무": "hyeonmu"}
ROLES = list(dict.fromkeys(KO.values()))
# 합동 기술 (색 그대로, 128칸) — 파일 이름에 combo_tide 또는 한글 이름
COMBO_KO = {"해일": "tide", "화염": "blaze", "대지": "quake", "진군": "march", "철벽": "fortress", "굿판": "rite", "명궁": "volley", "사신": "guardians"}
COMBOS = list(COMBO_KO.values())
INBOX = os.path.join(ROOT, "art/incoming/skill_fx")
# 적 이펙트 (2026-12-01 적이펙트_프롬프트.md): 파일 이름 "적_<한글>" → fx/enemy_<영문>.png, 색 그대로, 칸 크기
ENEMY_FX = {
    "보호막_유지": ("shield_loop", 64), "보호막_깨짐": ("shield_break", 96), "보호막": ("shield", 96),
    "북_강화": ("drum", 128), "곡소리_강화": ("wail", 128), "강화_받음": ("buffed", 64),
    "회복_나무정령": ("heal_tree", 96), "회복_늪무당": ("heal_marsh", 96), "회복_주술사": ("heal_shaman", 96),
    "투사체_도깨비불": ("proj_imp", 48), "맞음_도깨비불": ("hit_imp", 64),
    "투사체_여우불": ("proj_foxfire", 48), "맞음_여우불": ("hit_foxfire", 64),
    "투사체_독침": ("proj_spit", 48), "맞음_독침": ("hit_spit", 64),
    "투사체_고드름": ("proj_icicle", 48), "맞음_고드름": ("hit_icicle", 64),
    "투사체_불화살": ("proj_fire_arrow", 48), "맞음_불화살": ("hit_fire_arrow", 64),
    "투사체_바위": ("proj_rock", 48), "맞음_바위": ("hit_rock", 128),
    "할퀴기": ("claw", 64), "들이받기": ("charge", 96), "붙잡기": ("grab", 64), "내려찍기": ("stomp", 128),
    "창찌르기": ("thrust", 64), "불폭탄": ("bomb", 128),
}


def enemy_of(name):
    if not (name.startswith("적_") or name.lower().startswith("enemy_")):
        return None
    base = os.path.splitext(name)[0]
    for k in sorted(ENEMY_FX, key=len, reverse=True):
        if k in base:
            return ENEMY_FX[k]
    return None


def convert_enemy(src, key, size):
    """적 이펙트: 격자 → 칸마다 배경 지우고 size 로 줄여 색 그대로 한 줄. 끝의 빈 장면은 버린다"""
    img = Image.open(src)
    global_bg(img)
    gx, gy = guess_grid(img)
    cells = [cell96(c, size, True) for c in to_cells(img, gx, gy)]
    while len(cells) > 1 and (cells[-1][..., 3] > 0).sum() < size * size * 0.004:
        cells.pop()
    strip = np.concatenate(cells, 1)
    dst = os.path.join(ROOT, "assets/sprites/fx/enemy_%s.png" % key)
    Image.fromarray(strip, "RGBA").save(dst)
    print("%s → %s (%d장면, %dpx)" % (os.path.basename(src), os.path.relpath(dst, ROOT), len(cells), size))
    return os.path.relpath(dst, ROOT)


def guess_grid(img):
    w, h = img.size
    if w >= h * 3:
        return max(1, round(w / h)), 1
    if abs(w / h - 4 / 3) < 0.08:
        return 4, 3
    return 4, 4


def combo_of(name):
    low = name.lower()
    if "combo" in low:
        for c in COMBOS:
            if c in low:
                return c
    for k, c in COMBO_KO.items():
        if k in name:
            return c
    return None


def field_of(name):
    """챕터 배경·집 그림이면 저장할 이름 (field/battlefield_chN · field/house_chN), 아니면 None"""
    import re
    low = name.lower()
    m = re.search(r"(?:챕터|ch)\s*_?([2-5])", low)
    if not m:
        return None
    n = m.group(1)
    if "배경" in name or "battlefield" in low or "bg" in low:
        return "battlefield_ch" + n
    if "집" in name or "house" in low:
        return "house_ch" + n
    return None


def convert_field(src, dst_name):
    img = Image.open(src)
    if dst_name.startswith("battlefield"):
        w, h = 640, 260
        img = img.convert("RGB")
        sw, sh = img.size
        if sw / sh > w / h:
            nw = int(sh * w / h)
            img = img.crop(((sw - nw) // 2, 0, (sw - nw) // 2 + nw, sh))
        else:
            nh = int(sw * h / w)
            img = img.crop((0, (sh - nh) // 2, sw, (sh - nh) // 2 + nh))
        img = img.resize((w, h), Image.LANCZOS).quantize(96, method=Image.Quantize.MEDIANCUT).convert("RGB")
    else:
        a = key_background(np.array(img.convert("RGBA")))
        img = Image.fromarray(a, "RGBA")
        bb = img.getbbox()
        if bb:
            img = img.crop(bb)
        s2 = 64.0 / max(img.size)
        img = img.resize((max(1, round(img.size[0] * s2)), max(1, round(img.size[1] * s2))), Image.LANCZOS)
        a2 = np.array(img)
        a2[..., 3] = np.where(a2[..., 3] >= 128, 255, 0)
        canvas = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        canvas.alpha_composite(Image.fromarray(a2, "RGBA"), ((64 - img.size[0]) // 2, 64 - img.size[1] - 4))
        img = canvas
    dst = os.path.join(ROOT, "assets/sprites/field/%s.png" % dst_name)
    img.save(dst)
    print("%s → %s %s" % (os.path.basename(src), os.path.relpath(dst, ROOT), img.size))
    return os.path.relpath(dst, ROOT)


BEAST_KO = {"청룡": "dragon", "백호": "baekho", "주작": "jujak", "현무": "hyeonmu"}


def cutin_of(name):
    """컷신 그림이면 저장할 이름 (cutin_<합동> 또는 cutin_guardian_<신수>), 아니면 None"""
    low = name.lower()
    if "cutin" not in low and "컷신" not in name:
        return None
    for k, b in BEAST_KO.items():
        if k in name or b in low:
            if "guardians" not in low and "사신" not in name:
                return "cutin_guardian_" + b
    c = combo_of(name.replace("cutin", "combo"))
    if c:
        return "cutin_" + c
    for el, ko in [("water", "물"), ("fire", "불"), ("earth", "흙")]:
        if el in low or ko in name:
            return "cutin_" + el
    return None


def convert_cutin(src, dst_name):
    """컷신. 정사각 격자(4×4 등)로 그린 움직이는 컷신이면 장면들을 가로 한 줄 띠(장면 256×256)로 — 게임이 정사각 칸에서 재생.
    한 장짜리 그림이면 칸 비율(560×220 · 신수 280×220)로 가운데를 잘라 64색으로"""
    im0 = Image.open(src)
    if im0.size[0] == im0.size[1] and im0.size[0] >= 768:
        cells = to_cells(im0.convert("RGBA"), 4, 4, 0.0)
        frames = [np.array(c.resize((256, 256), Image.LANCZOS)) for c in cells]
        strip = np.concatenate(frames, 1)
        dst = os.path.join(ROOT, "assets/sprites/fx/%s.png" % dst_name)
        Image.fromarray(strip, "RGBA").save(dst, optimize=True)
        print("%s → %s (움직이는 컷신 16장면, %dx%d)" % (os.path.basename(src), os.path.relpath(dst, ROOT), strip.shape[1], strip.shape[0]))
        return os.path.relpath(dst, ROOT)
    w, h = (280, 220) if "guardian_" in dst_name else (560, 220)
    img = Image.open(src).convert("RGB")
    sw, sh = img.size
    if sw / sh > w / h:
        nw = int(sh * w / h)
        img = img.crop(((sw - nw) // 2, 0, (sw - nw) // 2 + nw, sh))
    else:
        nh = int(sw * h / w)
        img = img.crop((0, (sh - nh) // 2, sw, (sh - nh) // 2 + nh))
    img = img.resize((w, h), Image.LANCZOS).quantize(64, method=Image.Quantize.MEDIANCUT).convert("RGB")
    dst = os.path.join(ROOT, "assets/sprites/fx/%s.png" % dst_name)
    img.save(dst)
    print("%s → %s (%dx%d, 64색)" % (os.path.basename(src), os.path.relpath(dst, ROOT), w, h))
    return os.path.relpath(dst, ROOT)


def role_of(name):
    low = name.lower()
    for r in sorted(ROLES, key=len, reverse=True):
        if r in low:
            return r
    for k in sorted(KO, key=len, reverse=True):
        if k in name:
            return KO[k]
    return None


def global_bg(img):
    """그림 바깥 테두리 4px 의 가운데 값 (불투명한 그림일 때만)"""
    global BG
    a = np.array(img.convert("RGBA"))
    if (a[..., 3] < 250).mean() > 0.2:
        BG = None
        return
    b = np.concatenate([a[:4, :, :3].reshape(-1, 3), a[-4:, :, :3].reshape(-1, 3), a[:, :4, :3].reshape(-1, 3), a[:, -4:, :3].reshape(-1, 3)])
    BG = np.median(b, 0)


def convert(src, role, grid=None, frames=0, combo=False):
    img = Image.open(src)
    global_bg(img)
    gx, gy = grid or guess_grid(img)
    cells = to_cells(img, gx, gy)
    if frames:
        cells = cells[:frames]
    strip = np.concatenate([cell96(c, 128 if combo else 96, combo) for c in cells], 1)
    dst = os.path.join(ROOT, "assets/sprites/fx/%s_%s.png" % ("combo" if combo else "skill", role))
    Image.fromarray(strip, "RGBA").save(dst)
    print("%s → %s (%d×%d 격자, %d장면, %dx%d)" % (os.path.basename(src), os.path.relpath(dst, ROOT), gx, gy, len(cells), strip.shape[1], strip.shape[0]))
    return os.path.relpath(dst, ROOT)


def soften_dense(path, seed=3):
    """칸을 거의 꽉 채운 장면(60% 넘게)이 네모난 판처럼 보이지 않게 (2026-12-01 명궁 일제 사격):
    아주 밝은 무채색 막은 지우고, 가운데에서 멀수록 점을 성기게 흩는다"""
    a = np.array(Image.open(path)).astype(np.int32)
    h = a.shape[0]
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:h]
    r = np.sqrt(((xx - (h - 1) / 2) / (h * 0.5)) ** 2 + ((yy - (h - 1) / 2) / (h * 0.5)) ** 2)
    for i in range(a.shape[1] // h):
        f = a[:, i * h:(i + 1) * h]
        if (f[..., 3] > 0).mean() <= 0.6:
            continue
        rgb = f[..., :3] / 255.0
        mx = rgb.max(-1)
        sat = (mx - rgb.min(-1)) / np.maximum(mx, 1e-3)
        f[(mx > 0.86) & (sat < 0.12), 3] = 0
        keep = rng.random((h, h)) > np.clip((r - 0.62) / 0.38, 0, 1) ** 1.2
        f[~keep, 3] = 0
    Image.fromarray(a.astype(np.uint8)).save(path)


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
            en = enemy_of(f)
            if en:
                protect(convert_enemy(os.path.join(INBOX, f), en[0], en[1]))
                shutil.move(os.path.join(INBOX, f), os.path.join(keep, f))
                continue
            fd = field_of(f)
            if fd:
                protect(convert_field(os.path.join(INBOX, f), fd))
                shutil.move(os.path.join(INBOX, f), os.path.join(keep, f))
                continue
            ct = cutin_of(f)
            if ct:
                protect(convert_cutin(os.path.join(INBOX, f), ct))
                shutil.move(os.path.join(INBOX, f), os.path.join(keep, f))
                continue
            cb = combo_of(f)
            r = cb or role_of(f)
            if r is None:
                print("건너뜀 (병사·합동 기술 이름을 못 찾음):", f)
                continue
            dst = convert(os.path.join(INBOX, f), r, grid, a.frames, cb is not None)
            if cb is not None:
                soften_dense(os.path.join(ROOT, dst))
            protect(dst)
            shutil.move(os.path.join(INBOX, f), os.path.join(keep, f))
        return
    protect(convert(a.src, a.role, grid, a.frames))


if __name__ == "__main__":
    main()
