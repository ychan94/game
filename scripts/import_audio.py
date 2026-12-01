"""사용자가 만든 효과음·음악을 게임에 넣기 (2026-12-01).

  python3 scripts/import_audio.py            # art/incoming/sfx/ 와 art/incoming/music/ 를 모두

효과음 (art/incoming/sfx/ → assets/audio/sfx/<이름>.ogg)
- 이름: 효과음_프롬프트.md 의 파일 이름 (skill_spear, combo_tide, atk_blade, hit_arrow …) 또는 한글 (창병_스킬, 해일진격, 칼_타격 …)
- 앞 빈 소리 자르기 · 크기 맞추기(가장 큰 0.15초 기준) · 끝 0.03초 부드럽게 · 모노 32kHz
음악 (art/incoming/music/ → assets/audio/music/<이름>.ogg)
- 이름: title · lobby · battle_1~5 · boss_1~5 (또는 한글: 타이틀, 로비, 전투_챕터2, 보스_챕터3 …)
- 크기 맞추기(전체 평균 기준) · 앞뒤 빈 소리 자르기 · 끝 1초 부드럽게 (게임이 반복할 때 튀지 않게) · 스테레오 44.1kHz
원본은 work/<날짜>-사용자소리/ 로 옮기고, 넣은 파일은 PROTECTED.txt 에 올린다.
"""
import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROLE_KO = {"창병": "spear", "궁수": "archer", "방패병": "shield", "도끼병": "axe", "기마병": "cavalry", "투석병": "slinger", "무당": "healer",
           "화차": "cannon", "쌍검무사": "twin", "쌍검": "twin", "장수": "general", "신궁": "sniper", "해치": "haetae", "처용": "cheoyong",
           "청룡": "dragon", "백호": "baekho", "주작": "jujak", "현무": "hyeonmu"}
COMBO_KO = {"해일": "tide", "화염": "blaze", "대지": "quake", "진군": "march", "철벽": "fortress", "굿판": "rite", "명궁": "volley", "사신": "guardians"}
ATK_KO = {"칼_휘": "atk_blade", "활_쏘": "atk_bow", "무릿매": "atk_sling", "방패_밀": "atk_blunt", "불_쏘": "atk_fire", "물_쏘": "atk_water",
          "칼_타격": "hit_blade", "화살_타격": "hit_arrow", "둔기_타격": "hit_blunt", "불_타격": "hit_fire", "물_타격": "hit_water", "흙_타격": "hit_earth",
          "쓰러짐": "die", "밤_클리어": "win", "밤클리어": "win", "챕터_클리어": "chapter_clear", "챕터클리어": "chapter_clear",
          "모든_챕터": "all_clear", "전체_클리어": "all_clear", "실패": "lose", "패배": "lose", "간신히": "night_hold",
          "일반_뽑기": "reveal_common", "고급_뽑기": "reveal_uncommon", "희귀_뽑기": "reveal_rare", "영웅_뽑기": "reveal_hero",
          "전설_뽑기": "reveal_legend", "신화_뽑기": "reveal_mythic", "가마_터짐": "reveal_boom", "요변": "yobyeon"}
SFX_NAMES = (["skill_" + r for r in set(ROLE_KO.values())] + ["combo_" + c for c in COMBO_KO.values()] +
             ["win", "lose", "chapter_clear", "all_clear", "night_hold", "reveal_common", "reveal_uncommon", "reveal_rare", "reveal_hero",
              "reveal_legend", "reveal_mythic", "reveal_boom", "yobyeon"] +
             ["atk_blade", "atk_bow", "atk_sling", "atk_blunt", "atk_fire", "atk_water", "hit_blade", "hit_arrow", "hit_blunt", "hit_fire", "hit_water", "hit_earth", "die"])
MUSIC_NAMES = ["title", "lobby", "shop"] + ["battle_%d" % i for i in range(1, 6)] + ["boss_%d" % i for i in range(1, 6)]
EXTS = (".mp3", ".wav", ".ogg", ".flac", ".m4a")


def sfx_name(fn):
    low = os.path.splitext(fn)[0].lower()
    for n in sorted(SFX_NAMES, key=len, reverse=True):
        if n in low:
            return n
    for k, v in ATK_KO.items():
        if k in fn:
            return v
    for k, v in COMBO_KO.items():
        if k in fn:
            return "combo_" + v
    for k in sorted(ROLE_KO, key=len, reverse=True):
        if k in fn:
            return "skill_" + ROLE_KO[k]
    return None


def music_name(fn):
    low = os.path.splitext(fn)[0].lower()
    for n in sorted(MUSIC_NAMES, key=len, reverse=True):
        if n in low:
            return n
    m = re.search(r"([1-5])", fn)
    if "타이틀" in fn or "title" in low:
        return "title"
    if "로비" in fn or "준비" in fn:
        return "lobby"
    if "상점" in fn or "shop" in low:
        return "shop"
    if m and ("보스" in fn or "boss" in low):
        return "boss_" + m.group(1)
    if m and ("전투" in fn or "챕터" in fn or "battle" in low):
        return "battle_" + m.group(1)
    return None


def load(path, sr, ch):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "s16le", "-ac", str(ch), "-ar", str(sr), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32).reshape(-1, ch) / 32768


def save(x, path, sr, q):
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    with wave.open(tmp, "wb") as w:
        w.setnchannels(x.shape[1])
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-c:a", "libvorbis", "-q:a", str(q), path], check=True)
    os.remove(tmp)


def trim(x, sr, thr_db=-45, keep_tail=True):
    env = np.abs(x).max(1)
    thr = 10 ** (thr_db / 20)
    on = np.where(env > thr)[0]
    if len(on) == 0:
        return x
    a = max(0, on[0] - int(0.003 * sr))
    b = on[-1] + int(0.02 * sr) if keep_tail else len(x)
    return x[a:b]


def fade_end(x, sec, sr):
    n = min(len(x), int(sec * sr))
    x = x.copy()
    x[-n:] *= np.linspace(1, 0, n)[:, None]
    return x


def protect(rel):
    pf = os.path.join(ROOT, "PROTECTED.txt")
    lines = open(pf, encoding="utf-8").read().splitlines()
    if rel not in lines:
        with open(pf, "a", encoding="utf-8") as f:
            f.write(rel + "\n")


def main():
    keep = os.path.join(ROOT, "work", datetime.date.today().isoformat() + "-사용자소리")
    done = []
    for kind, folder in [("sfx", "art/incoming/sfx"), ("music", "art/incoming/music")]:
        src_dir = os.path.join(ROOT, folder)
        if not os.path.isdir(src_dir):
            continue
        for fn in sorted(os.listdir(src_dir)):
            if not fn.lower().endswith(EXTS):
                continue
            name = sfx_name(fn) if kind == "sfx" else music_name(fn)
            if name is None:
                print("건너뜀 (이름을 못 알아봄):", fn)
                continue
            p = os.path.join(src_dir, fn)
            if kind == "sfx":
                sr = 32000
                x = trim(load(p, sr, 1), sr)
                w = int(0.15 * sr)
                e = np.convolve(x[:, 0] ** 2, np.ones(w) / w, "same")
                tgt = -9.0 if name.startswith("combo") else (-13.0 if name.startswith(("atk", "hit", "die")) else -11.0)
                x = x * (10 ** (tgt / 20) / (np.sqrt(e.max()) + 1e-9))
                x = np.tanh(x / 0.89) * 0.89
                # 전투 중 수십 번 겹치는 소리는 짧게 자른다 (기본 공격·맞음 0.45초 · 스킬 1.2초 · 합동 2.5초)
                cap = 0.45 if name.startswith(("atk", "hit", "die")) else (2.5 if name.startswith("combo") else (6.0 if name in ("win", "lose", "chapter_clear", "all_clear", "night_hold") or name.startswith("reveal") or name == "yobyeon" else 1.2))
                if len(x) > cap * sr:
                    x = fade_end(x[: int(cap * sr)], min(0.15, cap * 0.3), sr)
                x = fade_end(x, 0.03, sr)
                q = 4
            else:
                sr = 44100
                x = trim(load(p, sr, 2), sr, -50)
                rms = np.sqrt(np.mean(x ** 2)) + 1e-9
                x = x * (10 ** (-16 / 20) / rms)
                x = np.tanh(x / 0.95) * 0.95
                x = fade_end(x, 1.0, sr)
                q = 5
            rel = "assets/audio/%s/%s.ogg" % (kind, name)
            save(x, os.path.join(ROOT, rel), sr, q)
            protect(rel)
            os.makedirs(keep, exist_ok=True)
            shutil.move(p, os.path.join(keep, fn))
            done.append(rel)
            print("%s → %s (%.2f초)" % (fn, rel, len(x) / sr))
    if not done:
        print("art/incoming/sfx/ · art/incoming/music/ 가 비어 있습니다")
    return 0


if __name__ == "__main__":
    sys.exit(main())
