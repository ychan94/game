결과: 통과

병사 6종 × 별 5단계의 PNG 30장과 GIF 60개를 만들었다. 여기서 통과는 산출물 생성 및 아래에 명시한 파일 검사 결과다. 게임 적용 승인이나 모든 미술 세부 규격의 최종 승인을 뜻하지 않는다.
검사는 통과, 재미·미술 판단은 사용자 몫.

## 바뀐 파일

- `assets/sprites/unit/spear_s1.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/spear_s2.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/spear_s3.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/spear_s4.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/spear_s5.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/archer_s1.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/archer_s2.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/archer_s3.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/archer_s4.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/archer_s5.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/shield_s1.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/shield_s2.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/shield_s3.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/shield_s4.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/shield_s5.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/axe_s1.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/axe_s2.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/axe_s3.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/axe_s4.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/axe_s5.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/cavalry_s1.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/cavalry_s2.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/cavalry_s3.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/cavalry_s4.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/cavalry_s5.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/slinger_s1.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/slinger_s2.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/slinger_s3.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/slinger_s4.png` — 64×64 12칸, 768×64 투명 PNG.
- `assets/sprites/unit/slinger_s5.png` — 64×64 12칸, 768×64 투명 PNG.
- `work/2026-12-01-모션외형/preview-13/<병사>_s<별>.gif` 30개 — 12칸 전체 순서 미리보기, 4배, 256×256.
- `work/2026-12-01-모션외형/preview-13/<병사>_s<별>-walk.gif` 30개 — 2~7번 걷기 6칸 반복, 4배, 256×256.
- `work/2026-12-01-모션외형/sheet-13.png` — 1440×1700 비교 시트. 행은 병사 6종, 열은 별 1~5, 서 있기 첫 칸을 최근접 4배 확대. 유약 열쇠색 그대로.
- `work/2026-12-01-모션외형/handoff-13.report.md` — 이 보고서. 허용 범위에 NOTES.md가 없으므로 작업 기록과 시작 상태를 여기에 남김.

## 직접 확인한 것

- 30장 모두 768×64, 64×64 12칸. 총 360칸 모두 그림이 있다.
- 모든 칸의 최하단 불투명 픽셀은 y=59, 아래 4행은 투명. 좌우 끝 열도 투명. 이것은 최하단 접촉 위치 검사이며, 모든 자세에서 해당 픽셀이 발인지까지 자동 판정한 것은 아니다.
- 알파는 0 또는 255만 사용. 반투명 가장자리 없음.
- 파일당 불투명 색 12~16개, 그중 유약색은 정확히 #4a0f42 / #8a1a7a / #c62aa8 / #f27ae0. 유약색을 제외하면 8~12색.
- 금색 팔레트는 별 5에서만 사용. 별 1~4에서는 사용하지 않음.
- 8방향 이웃이 없는 외톨이 1픽셀 없음.
- 30장 각각 걷기 6칸의 픽셀이 서로 다름. 이는 프레임 중복 검사이며 자연스러움의 자동 판정은 아니다.
- 60 GIF를 .NET 디코더로 열어 총 540프레임 확인. 크기 256×256, 프레임 수 12 또는 6, 각 프레임이 대응 PNG 칸의 최근접 4배 확대와 RGB·투명도 일치.
- 30종의 서 있기 첫 칸을 1배 실루엣 격자와 4배 비교 시트로 직접 열어 확인.
- 별 1~5의 전체 동작을 프레임 펼침 이미지로 직접 확인. 창 찌르기, 활 당기기, 방패와 칼, 도끼 내리치기, 말의 다리 변화와 기마 창, 투석 줄 동작이 프레임에 있음.
- 창병은 길이 보정 후 5단계를 다시 펼쳐 확인. 별 5 공격 준비의 중복 창을 이미지 편집으로 제거한 뒤 다시 가공함.
- 실제 시간 흐름으로 GIF를 재생해서 본 것은 아님. 브라우저 접근이 허용되지 않아 프레임 펼침 확인과 GIF 디코딩 검증으로 확인한 범위를 한정함.

### 검사 출력

저장소 Python 스크립트는 실행하지 않았다. 아래는 이번 작업의 인라인 PowerShell/C# 이미지 검사 결과다.

```text
PNG=30 GIF=60 decoded GIF frames=540
key | opaque colors | glaze colors | idle total height | bottom | unique walk frames
spear_s1 | 13 | 4 | 47 | 59..59 | 6
spear_s2 | 13 | 4 | 48 | 59..59 | 6
spear_s3 | 13 | 4 | 56 | 59..59 | 6
spear_s4 | 13 | 4 | 57 | 59..59 | 6
spear_s5 | 16 | 4 | 58 | 59..59 | 6
archer_s1 | 13 | 4 | 40 | 59..59 | 6
archer_s2 | 13 | 4 | 43 | 59..59 | 6
archer_s3 | 13 | 4 | 46 | 59..59 | 6
archer_s4 | 13 | 4 | 49 | 59..59 | 6
archer_s5 | 16 | 4 | 52 | 59..59 | 6
shield_s1 | 13 | 4 | 40 | 59..59 | 6
shield_s2 | 13 | 4 | 43 | 59..59 | 6
shield_s3 | 13 | 4 | 46 | 59..59 | 6
shield_s4 | 13 | 4 | 49 | 59..59 | 6
shield_s5 | 16 | 4 | 52 | 59..59 | 6
axe_s1 | 12 | 4 | 40 | 59..59 | 6
axe_s2 | 12 | 4 | 43 | 59..59 | 6
axe_s3 | 13 | 4 | 46 | 59..59 | 6
axe_s4 | 13 | 4 | 50 | 59..59 | 6
axe_s5 | 16 | 4 | 53 | 59..59 | 6
cavalry_s1 | 13 | 4 | 40 | 59..59 | 6
cavalry_s2 | 13 | 4 | 43 | 59..59 | 6
cavalry_s3 | 13 | 4 | 46 | 59..59 | 6
cavalry_s4 | 13 | 4 | 49 | 59..59 | 6
cavalry_s5 | 16 | 4 | 52 | 59..59 | 6
slinger_s1 | 13 | 4 | 45 | 59..59 | 6
slinger_s2 | 13 | 4 | 49 | 59..59 | 6
slinger_s3 | 13 | 4 | 51 | 59..59 | 6
slinger_s4 | 13 | 4 | 55 | 59..59 | 6
slinger_s5 | 16 | 4 | 58 | 59..59 | 6
ERRORS=0
```

높이는 무기·머리 위 줄·장식까지 포함한 첫 칸의 전체 높이다. 몸 높이 측정값과 혼동하지 말 것.

## 그리는 데 쓴 방법

- 사용자 지정 방법인 **이미지 생성 → 코드로 크기·투명도·팔레트·정렬 다듬기** 사용.
- 이미지 생성 도구 image_gen으로 같은 인물의 여러 동작을 한 줄로 함께 생성. 이후 별 단계는 앞 단계 이미지를 참조해 같은 무기와 인물 계열을 유지하도록 편집.
- 생성본에서 필요한 자세를 추출하여 규격의 12칸 순서에 배치. 일부 생성본의 여분 자세는 제외.
- 인라인 PowerShell/C# System.Drawing으로 최근접 축소, 팔레트 강제 매핑, 알파 이진화, 외톨이 점 제거, 칸 안쪽으로 제한, 바닥 정렬 수행. 얼굴 위치를 기준으로 가로 정렬을 보조함.
- 창병의 긴 창은 이미지 편집으로 다시 생성하고 가공 배율을 조정. 투석 줄과 도끼 공격에서 겹친 원본 영역도 추출 경계를 조정.
- GIF는 같은 최종 PNG 픽셀로 제작. 전체 동작은 서 있기 300ms, 걷기 120ms, 공격·맞음 150ms; 걷기 전용은 120ms/칸 반복.
- 기존 병사·도깨비 그림, 기준 그림, 게임 코드, 저장소 검사 스크립트는 수정하지 않음. git commit / push 하지 않음.

### 생성에 사용한 공통 프롬프트

```text
Production pixel-art game animation strip for KILNBORN. Transparent background. EXACTLY TWELVE poses of ONE identical Korean ceramic doll character facing RIGHT, single horizontal row, separated by clear empty gaps. Each pose fits square; intended final output 12 x 64x64 cells. No text labels, no ground, no cast shadow. Frame order: 2 idle breath poses, SIX distinct walking poses (alternating legs with contact/down/passing, legs and arms articulate, opposite arm swing, stationary centered torso), 3 weapon attack poses (windup, fully extended impact, recovery), 1 recoil pose eyes shut. Keep face, size, outfit and weapon consistent across frames. Ceramic grey face with tiny simple black eyes, large head and short stout articulated legs, restrained muted Korean miniature style. Clear ink-brown 1px outlines, flat deliberate clusters, NO antialias/blur/noise. Light upper left. Glazed outfit regions ONLY magenta #4a0f42 #8a1a7a #c62aa8 #f27ae0. NO other magentas, not on face/weapons. Face/metal grey #6f6c66 #b0b8c0 #dfe6ee, wood #7a5a44 #b98a5e, ink #282322. Planted feet on same baseline with 4px space below, body stable centered. No floor platforms. Leave weapon margin around each pose.
```

### 병사별 프롬프트 구성

```text
spear: Korean spearman, brimmed jeonrip hat (rank 1 plain cloth cap with modest brim), long SPEAR taller than his body, thrust forward

archer: Korean ARCHER, crescent-shaped composite BOW held out in forward hand, full quiver and visible arrow feathers behind shoulder, grey ceramic face, slender body; attack draw bowstring back to cheek then release arrow

shield: Korean SHIELD SOLDIER, very broad short body, HUGE ROUND wooden rattan SHIELD covering most torso, short curved sword in other hand; attack pull sword back then slash forward while bracing shield

axe: Korean AXEMAN, stocky strong body and thick bare grey ceramic arms, TWO-HANDED LARGE AXE blade as large as his head, clearly both hands holding shaft; attack lift axe over shoulder then powerful downward chop

cavalry: Korean CAVALRY rider seated on a ceramic HORSE, wide silhouette, clearly four horse legs and mane, rider holding long cavalry lance; walk six DISTINCT four-legged horse gait poses, bent knees and alternating paired hooves, rider stays seated; attack lance pullback then mounted lance thrust

slinger: Korean SLINGER, cloth headwrap, SLING with visible cord and stone spinning ABOVE HEAD, stone pouch at belt, lightly equipped nimble grey ceramic body; attack wind up sling overhead then release stone forward then recover
```

### 별 단계 편집 프롬프트 구성

별 1은 단순한 무기·천옷·부분 유약을 기준으로 생성. 다음은 별 2~5에 사용한 공통 편집 지시 구성이다. 개별 재생성의 모든 대화 기록을 복원한 목록은 아니다.

```text
2: RANK 2 trained: SAME FACE AND BODY as reference rank 1, add full magenta glazed torso and ceramic helmet or Korean brimmed jeonrip hat, waist belt, decorated weapon grip. No shoulder plates yet, no cape, no gold. Clear taller helmet silhouette; final body 43px.

3: RANK 3 elite: SAME FACE AND BODY identity, add bold shoulder and chest armor PLATES, bigger finely shaped weapon, knotted tassel. Full magenta glaze. No cape, NO GOLD. final body 46px.

4: RANK 4 commander: SAME FACE AND BODY identity, full armor with COPPER brown edge trim, short flowing cloak and small back banner, magenta glaze patterns on weapon. Distinct back silhouette. NO GOLD. final body 49px.

5: RANK 5 legendary: SAME FACE AND BODY identity, crown shaped helmet and small halo ring, GOLD KINTSUGI CRACK lines flowing across glazed armor, bright gold weapon tip, majestic cloak. Gold #e8c35a #fff1c4 allowed ONLY this rank. Keep readable quiet clusters, not clutter. Body final 52px.
```

### 최종 가공에 사용한 생성 원본

원본은 이미지 생성 도구가 저장한 위치이며, 게임에는 가공된 PNG만 들어간다.

- archer_s1: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-2c6b0538-0697-42a4-a07a-798f7728562d.png`
- archer_s2: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-e2c3cd51-cee2-4f58-9e57-d7be871779d4.png`
- archer_s3: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-790113b0-a39c-4ea5-ae60-74013ad426f6.png`
- archer_s4: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-35fe559e-3a58-4de1-8f13-4b9480ca75c5.png`
- archer_s5: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-9a026172-7d1c-41e7-8d2c-1efead11c480.png`
- axe_s1: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-b947f0b3-01a1-408f-b114-f9dd97a72d78.png`
- axe_s2: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-6124c6af-5252-4737-9fef-9b5ead3a5a29.png`
- axe_s3: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-d17527e4-389f-41f5-a9e1-26294fa189bf.png`
- axe_s4: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-9e0c2a84-da12-4b7c-a98e-ca9fa90a9cb0.png`
- axe_s5: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-f553d5c5-58c7-4571-baa5-93a4941fb1c8.png`
- cavalry_s1: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-24d0135a-bf12-49c7-9efd-d3661ee0b327.png`
- cavalry_s2: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-dbdf0575-fcfb-4cf4-90e6-02943ae7a1a6.png`
- cavalry_s3: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-dc44850e-eb59-4048-abf2-70c457daa025.png`
- cavalry_s4: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-a161013e-ce51-4e6a-bdff-0e8beb2f7d40.png`
- cavalry_s5: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-f434f952-fbf4-4667-8b4b-3f6adcacde20.png`
- shield_s1: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-e013dfda-5e1b-4d11-b011-6461b52a36e8.png`
- shield_s2: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-fd49dcb7-c721-4d7a-9b49-1b796583f14e.png`
- shield_s3: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-4338e2e5-e815-457b-86b0-e7d504602cff.png`
- shield_s4: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-ac1ac01d-9e97-4ba3-92cd-61037b86005d.png`
- shield_s5: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-4a4da06e-eb36-4a56-b8f2-5040e9c981ea.png`
- slinger_s1: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-c56f9187-b1c0-4054-829c-df547b02d39e.png`
- slinger_s2: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-6e0e796a-3fdd-4c60-b770-7d1f5dfe0317.png`
- slinger_s3: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-a07e7399-b794-4ee7-a105-14d5e814ca55.png`
- slinger_s4: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-a571b3f3-66ec-46ad-9106-7316bb9e4041.png`
- slinger_s5: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-cd1e9498-0a25-486a-b18c-15cffd725a02.png`
- spear_s1: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-b9cb9905-ca0d-481a-b490-4f5a43a63741.png`
- spear_s2: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-ea87501f-5c3d-4fed-aac0-aae8e0c8c872.png`
- spear_s3: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-68229999-13d0-49ae-8789-5f9005c09c14.png`
- spear_s4: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-20b65bf2-6b67-4441-a5be-173cd2dac233.png`
- spear_s5: `C:/Users/pc/.codex/generated_images/01a2247f-1cac-7e33-8a79-e8fc1464e311/exec-23ab8c28-2a6a-4c69-bfa7-2085766823a7.png`

## 못 한 것 / 걱정되는 것

- 실제 GIF 연속 재생, 게임 화면의 걷기·공격·전환 타이밍, 유약 3색 재착색은 확인하지 못함. Claude가 게임에서 확인해야 함.
- 저장소 `scripts/check_sprites.py` 및 보호 검사·테스트는 지시대로 실행하지 않음. Claude의 후속 검사 대상.
- 호흡의 몸통 이동이 정확히 1px인지, 모든 맞음 표정이 눈 감음인지, 몸 기울임이 정확히 2px인지, 무기를 제외한 몸 높이와 창/몸 길이 비율이 매 칸 목표와 일치하는지까지 개별 계측하지 못함. 작은 얼굴·장식의 프레임 일관성과 발의 실제 접촉점도 확대/실재생 검토 필요.
- 높은 별 단계의 창병은 긴 무기가 칸 안에 들어가도록 가로 배율을 조정했으므로 체형의 가로 비율을 함께 검토할 것.
- 생성 원본을 작은 팔레트로 축소한 결과이며, 미술 기준 적합성과 움직임의 자연스러움은 사용자 판단을 남김.

## 작업 중 적용한 사용자 지시

날짜는 지시서의 2026-12-01을 사용.

- 2026-12-01 "확실하게 걷는 모션이 등장하도록 걷는 모션들을 확실하게 만들어서 넣어줘."
  → 단일 그림 이동 대신 걷기 6칸을 포함한 시트와 걷기 전용 GIF 제작.
- 2026-12-01 "어떤 병사인지, 어떤 유닛인지 이름듣고 볼 때 확실히 맞네 생각이 들정도로 디자인해줘."
  → 창·활과 화살통·등패와 짧은 칼·큰 도끼·도자기 말·머리 위 투석 줄을 병사별 구분 요소로 사용.
- 2026-12-01 "별이 오를때마다 외형도 같이 변해야 해. 그래서 별 1개부터 별 5개까지 전부 외형이 다르도록 디자인해줘."
  → 별 단계마다 모자·갑옷·망토·깃발·금이음과 관 장식을 단계별 추가.
- 2026-12-01 "이 목록에 없는 파일은 만들거나 고치지 않는다."
  → NOTES.md 대신 허용된 보고서에 시작 상태와 작업 기록을 작성.

## 작업 시작 시 git status --porcelain

아래는 작업 시작 시 이미 있던 변경. 이번 작업에서 되돌리거나 수정하지 않았다.

```text
 M assets/audio/music/battle.ogg.import
 M assets/audio/music/battle_1.ogg.import
 M assets/audio/music/battle_2.ogg.import
 M assets/audio/music/battle_3.ogg.import
 M assets/audio/music/battle_4.ogg.import
 M assets/audio/music/battle_5.ogg.import
 M assets/audio/music/boss.ogg.import
 M assets/audio/music/boss_1.ogg.import
 M assets/audio/music/boss_2.ogg.import
 M assets/audio/music/boss_3.ogg.import
 M assets/audio/music/boss_4.ogg.import
 M assets/audio/music/boss_5.ogg.import
 M assets/audio/music/lobby.ogg.import
 M assets/audio/sfx/arrow.ogg.import
 M assets/audio/sfx/boss_appear.ogg.import
 M assets/audio/sfx/boss_rain.ogg.import
 M assets/audio/sfx/boss_roar.ogg.import
 M assets/audio/sfx/boss_slam.ogg.import
 M assets/audio/sfx/boss_warn.ogg.import
 M assets/audio/sfx/card_pick.ogg.import
 M assets/audio/sfx/chapter_clear.ogg.import
 M assets/audio/sfx/clay.ogg.import
 M assets/audio/sfx/clay_crack_1.ogg.import
 M assets/audio/sfx/clay_crack_2.ogg.import
 M assets/audio/sfx/clay_crack_3.ogg.import
 M assets/audio/sfx/click.ogg.import
 M assets/audio/sfx/coin.ogg.import
 M assets/audio/sfx/combo.ogg.import
 M assets/audio/sfx/combo_blaze.ogg.import
 M assets/audio/sfx/combo_fortress.ogg.import
 M assets/audio/sfx/combo_guardians.ogg.import
 M assets/audio/sfx/combo_march.ogg.import
 M assets/audio/sfx/combo_quake.ogg.import
 M assets/audio/sfx/combo_rite.ogg.import
 M assets/audio/sfx/combo_tide.ogg.import
 M assets/audio/sfx/combo_volley.ogg.import
 M assets/audio/sfx/confirm.ogg.import
 M assets/audio/sfx/crack.ogg.import
 M assets/audio/sfx/crackle.ogg.import
 M assets/audio/sfx/deny.ogg.import
 M assets/audio/sfx/die.ogg.import
 M assets/audio/sfx/die_big.ogg.import
 M assets/audio/sfx/draft.ogg.import
 M assets/audio/sfx/equip.ogg.import
 M assets/audio/sfx/fire.ogg.import
 M assets/audio/sfx/heal.ogg.import
 M assets/audio/sfx/hit.ogg.import
 M assets/audio/sfx/hit_arrow.ogg.import
 M assets/audio/sfx/hit_big.ogg.import
 M assets/audio/sfx/hit_blade.ogg.import
 M assets/audio/sfx/hit_blunt.ogg.import
 M assets/audio/sfx/hit_earth.ogg.import
 M assets/audio/sfx/hit_fire.ogg.import
 M assets/audio/sfx/hit_water.ogg.import
 M assets/audio/sfx/hurt.ogg.import
 M assets/audio/sfx/kiln_load.ogg.import
 M assets/audio/sfx/lose.ogg.import
 M assets/audio/sfx/pause.ogg.import
 M assets/audio/sfx/reinforce.ogg.import
 M assets/audio/sfx/reveal_boom.ogg.import
 M assets/audio/sfx/reveal_common.ogg.import
 M assets/audio/sfx/reveal_hero.ogg.import
 M assets/audio/sfx/reveal_legend.ogg.import
 M assets/audio/sfx/reveal_mythic.ogg.import
 M assets/audio/sfx/reveal_rare.ogg.import
 M assets/audio/sfx/reveal_uncommon.ogg.import
 M assets/audio/sfx/skill.ogg.import
 M assets/audio/sfx/skill_earth.ogg.import
 M assets/audio/sfx/skill_fire.ogg.import
 M assets/audio/sfx/skill_hit_earth.ogg.import
 M assets/audio/sfx/skill_hit_fire.ogg.import
 M assets/audio/sfx/skill_hit_star5.ogg.import
 M assets/audio/sfx/skill_hit_water.ogg.import
 M assets/audio/sfx/skill_water.ogg.import
 M assets/audio/sfx/star_up.ogg.import
 M assets/audio/sfx/summon.ogg.import
 M assets/audio/sfx/win.ogg.import
 M assets/fonts/DoHyeon-Regular.ttf.import
 M assets/fonts/Pretendard-Bold.otf.import
 M assets/fonts/Pretendard-Medium.otf.import
 M assets/sprites/enemy/armored.png.import
 M assets/sprites/enemy/brute.png.import
 M assets/sprites/enemy/chief.png.import
 M assets/sprites/enemy/fox.png.import
 M assets/sprites/enemy/ghost.png.import
 M assets/sprites/enemy/giant.png.import
 M assets/sprites/enemy/goblin.png.import
 M assets/sprites/enemy/gumiho.png.import
 M assets/sprites/enemy/imp.png.import
 M assets/sprites/enemy/imugi.png.import
 M assets/sprites/enemy/king.png.import
 M assets/sprites/enemy/reaper.png.import
 M assets/sprites/field/battlefield.png.import
 M assets/sprites/field/grass_a.png.import
 M assets/sprites/field/grass_b.png.import
 M assets/sprites/field/house.png.import
 M assets/sprites/field/house_broken.png.import
 M assets/sprites/fx/cutin_earth.png.import
 M assets/sprites/fx/cutin_fire.png.import
 M assets/sprites/fx/cutin_water.png.import
 M assets/sprites/fx/death_poof.png.import
 M assets/sprites/fx/dust.png.import
 M assets/sprites/fx/earth_crack.png.import
 M assets/sprites/fx/fire_burst.png.import
 M assets/sprites/fx/fire_wall.png.import
 M assets/sprites/fx/hit_spark.png.import
 M assets/sprites/fx/legend_aura.png.import
 M assets/sprites/fx/skill_archer.png.import
 M assets/sprites/fx/skill_axe.png.import
 M assets/sprites/fx/skill_baekho.png.import
 M assets/sprites/fx/skill_cannon.png.import
 M assets/sprites/fx/skill_cavalry.png.import
 M assets/sprites/fx/skill_cheoyong.png.import
 M assets/sprites/fx/skill_dragon.png.import
 M assets/sprites/fx/skill_general.png.import
 M assets/sprites/fx/skill_haetae.png.import
 M assets/sprites/fx/skill_healer.png.import
 M assets/sprites/fx/skill_hyeonmu.png.import
 M assets/sprites/fx/skill_jujak.png.import
 M assets/sprites/fx/skill_shield.png.import
 M assets/sprites/fx/skill_slinger.png.import
 M assets/sprites/fx/skill_sniper.png.import
 M assets/sprites/fx/skill_spear.png.import
 M assets/sprites/fx/skill_twin.png.import
 M assets/sprites/fx/slash.png.import
 M assets/sprites/fx/splash.png.import
 M assets/sprites/fx/water_wave.png.import
 M assets/sprites/kiln/kiln_body.png.import
 M assets/sprites/kiln/soldier_archer_earth.png.import
 M assets/sprites/kiln/soldier_archer_fire.png.import
 M assets/sprites/kiln/soldier_archer_water.png.import
 M assets/sprites/kiln/soldier_axe_earth.png.import
 M assets/sprites/kiln/soldier_axe_fire.png.import
 M assets/sprites/kiln/soldier_axe_water.png.import
 M assets/sprites/kiln/soldier_baekho_earth.png.import
 M assets/sprites/kiln/soldier_baekho_fire.png.import
 M assets/sprites/kiln/soldier_baekho_water.png.import
 M assets/sprites/kiln/soldier_bulgasari_earth.png.import
 M assets/sprites/kiln/soldier_bulgasari_fire.png.import
 M assets/sprites/kiln/soldier_bulgasari_water.png.import
 M assets/sprites/kiln/soldier_cannon_earth.png.import
 M assets/sprites/kiln/soldier_cannon_fire.png.import
 M assets/sprites/kiln/soldier_cannon_water.png.import
 M assets/sprites/kiln/soldier_cavalry_earth.png.import
 M assets/sprites/kiln/soldier_cavalry_fire.png.import
 M assets/sprites/kiln/soldier_cavalry_water.png.import
 M assets/sprites/kiln/soldier_cheoyong_earth.png.import
 M assets/sprites/kiln/soldier_cheoyong_fire.png.import
 M assets/sprites/kiln/soldier_cheoyong_water.png.import
 M assets/sprites/kiln/soldier_dragon_earth.png.import
 M assets/sprites/kiln/soldier_dragon_fire.png.import
 M assets/sprites/kiln/soldier_dragon_water.png.import
 M assets/sprites/kiln/soldier_general_earth.png.import
 M assets/sprites/kiln/soldier_general_fire.png.import
 M assets/sprites/kiln/soldier_general_water.png.import
 M assets/sprites/kiln/soldier_haetae_earth.png.import
 M assets/sprites/kiln/soldier_haetae_fire.png.import
 M assets/sprites/kiln/soldier_haetae_water.png.import
 M assets/sprites/kiln/soldier_healer_earth.png.import
 M assets/sprites/kiln/soldier_healer_fire.png.import
 M assets/sprites/kiln/soldier_healer_water.png.import
 M assets/sprites/kiln/soldier_hyeonmu_earth.png.import
 M assets/sprites/kiln/soldier_hyeonmu_fire.png.import
 M assets/sprites/kiln/soldier_hyeonmu_water.png.import
 M assets/sprites/kiln/soldier_jujak_earth.png.import
 M assets/sprites/kiln/soldier_jujak_fire.png.import
 M assets/sprites/kiln/soldier_jujak_water.png.import
 M assets/sprites/kiln/soldier_shield_earth.png.import
 M assets/sprites/kiln/soldier_shield_fire.png.import
 M assets/sprites/kiln/soldier_shield_water.png.import
 M assets/sprites/kiln/soldier_slinger_earth.png.import
 M assets/sprites/kiln/soldier_slinger_fire.png.import
 M assets/sprites/kiln/soldier_slinger_water.png.import
 M assets/sprites/kiln/soldier_sniper_earth.png.import
 M assets/sprites/kiln/soldier_sniper_fire.png.import
 M assets/sprites/kiln/soldier_sniper_water.png.import
 M assets/sprites/kiln/soldier_spear_earth.png.import
 M assets/sprites/kiln/soldier_spear_fire.png.import
 M assets/sprites/kiln/soldier_spear_water.png.import
 M assets/sprites/kiln/soldier_twin_earth.png.import
 M assets/sprites/kiln/soldier_twin_fire.png.import
 M assets/sprites/kiln/soldier_twin_water.png.import
 M assets/sprites/ui/button_9.png.import
 M assets/sprites/ui/button_primary_9.png.import
 M assets/sprites/ui/card_9.png.import
 M assets/sprites/ui/chip_9.png.import
 M assets/sprites/ui/icon_armor.png.import
 M assets/sprites/ui/icon_bell.png.import
 M assets/sprites/ui/icon_blade.png.import
 M assets/sprites/ui/icon_charm.png.import
 M assets/sprites/ui/icon_clay.png.import
 M assets/sprites/ui/icon_ember.png.import
 M assets/sprites/ui/icon_fire.png.import
 M assets/sprites/ui/icon_gourd.png.import
 M assets/sprites/ui/icon_pearl.png.import
 M assets/sprites/ui/icon_scale.png.import
 M assets/sprites/ui/icon_scroll.png.import
 M assets/sprites/ui/icon_shard.png.import
 M assets/sprites/ui/icon_ticket.png.import
 M assets/sprites/ui/icon_whetstone.png.import
 M assets/sprites/ui/merchant.png.import
 M assets/sprites/ui/panel_9.png.import
 M assets/sprites/ui/panel_corner.png.import
 M assets/sprites/ui/title_bg.png.import
 M assets/sprites/ui/title_plate_9.png.import
 M project.godot
 M reports/boss/history.csv
?? assets/sprites/enemy/armored_sheet.png
?? assets/sprites/enemy/armored_sheet.png.import
?? assets/sprites/enemy/brute_sheet.png
?? assets/sprites/enemy/brute_sheet.png.import
?? assets/sprites/enemy/chief_sheet.png
?? assets/sprites/enemy/chief_sheet.png.import
?? assets/sprites/enemy/fox_sheet.png
?? assets/sprites/enemy/fox_sheet.png.import
?? assets/sprites/enemy/ghost_sheet.png
?? assets/sprites/enemy/ghost_sheet.png.import
?? assets/sprites/enemy/giant_sheet.png
?? assets/sprites/enemy/giant_sheet.png.import
?? assets/sprites/enemy/goblin_sheet.png
?? assets/sprites/enemy/goblin_sheet.png.import
?? assets/sprites/enemy/gumiho_sheet.png
?? assets/sprites/enemy/gumiho_sheet.png.import
?? assets/sprites/enemy/imp_sheet.png
?? assets/sprites/enemy/imp_sheet.png.import
?? assets/sprites/enemy/imugi_sheet.png
?? assets/sprites/enemy/imugi_sheet.png.import
?? assets/sprites/enemy/king_sheet.png
?? assets/sprites/enemy/king_sheet.png.import
?? assets/sprites/enemy/reaper_sheet.png
?? assets/sprites/enemy/reaper_sheet.png.import
?? "work/2026-11-28-\353\241\234\352\263\240/render-project/"
?? "work/2026-11-28-\353\241\234\352\263\240/runtime-user/"
?? "work/2026-11-28-\355\221\234\354\247\200/render-project/"
?? "work/2026-11-30-UI\352\267\270\353\246\274/final-run2-backup/"
?? "work/2026-12-01-\353\252\250\354\205\230\354\231\270\355\230\225/handoff-12.log"
?? "work/2026-12-01-\353\252\250\354\205\230\354\231\270\355\230\225/handoff-12.report.md"
?? "work/2026-12-01-\353\252\250\354\205\230\354\231\270\355\230\225/handoff-13.log"
?? "work/2026-12-01-\353\252\250\354\205\230\354\231\270\355\230\225/pre-12-status.txt"
?? "work/2026-12-01-\353\252\250\354\205\230\354\231\270\355\230\225/preview-12/"
?? "work/2026-12-01-\353\252\250\354\205\230\354\231\270\355\230\225/sheet-12.png"
```

