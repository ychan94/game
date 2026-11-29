결과: 통과

지시서 15 — 자산 제작 및 정적 규격 검사 기준 통과. GIF 실시간 재생과 게임 화면 검증은 미확인입니다. 검사는 통과, 재미·미술 판단은 사용자 몫.

## 바뀐 파일

- assets/sprites/unit/haetae_s1.png ~ haetae_s5.png — 별 1~5, 각 768×64 RGBA, 64×64 12칸.
- assets/sprites/unit/cheoyong_s1.png ~ cheoyong_s5.png — 별 1~5, 각 768×64 RGBA, 64×64 12칸.
- assets/sprites/unit/dragon_s1.png ~ dragon_s5.png — 별 1~5, 각 768×64 RGBA, 64×64 12칸.
- assets/sprites/unit/baekho_s1.png ~ baekho_s5.png — 별 1~5, 각 768×64 RGBA, 64×64 12칸.
- assets/sprites/unit/jujak_s1.png ~ jujak_s5.png — 별 1~5, 각 768×64 RGBA, 64×64 12칸.
- assets/sprites/unit/hyeonmu_s1.png ~ hyeonmu_s5.png — 별 1~5, 각 768×64 RGBA, 64×64 12칸.
- work/2026-12-01-모션외형/preview-15/<이름>.gif — 전체 동작 12칸, 30개.
- work/2026-12-01-모션외형/preview-15/<이름>-walk.gif — 이동 6칸만 반복, 30개.
- work/2026-12-01-모션외형/sheet-15.png — 1280×1536 비교 시트. 행: 해치·처용·청룡·백호·주작·현무, 열: ★1~★5. 첫 서 있기 칸을 최근접 4배, 자홍 열쇠색 유지.
- work/2026-12-01-모션외형/handoff-15.report.md — 이 보고서.

## 직접 확인한 것

- 최종 PNG 30개를 저장 후 다시 읽어 검사: 모두 768×64, 12칸. 총 360칸.
- 칸 순서: 0~1 서 있기, 2~7 이동, 8 준비·9 공격·10 회복, 11 피격.
- 모든 칸의 최하단 불투명 픽셀 y=59. 아래 4줄 완전 투명. 좌우 여백 2px 이상. 경계 침범 없음.
- 알파값 0 또는 255만 존재. 반투명 가장자리 없음. 유약은 지정한 4개 열쇠색만 사용.
- 전체 색 수 14~25개(유약 포함), 유약 제외 10~21개. sheet-spec의 유약 제외 32색 이내.
- 모든 시트의 이동 6칸은 서로 다른 이미지. 사지·소매·날개·목/꼬리 자세가 바뀜.
- 6종 각각 별 5단계 × 12칸을 2배 연속 칸으로 직접 열어 검토. 해치·백호는 앞뒤 발 교대, 처용은 소매와 발 교대, 청룡은 몸 굽힘과 발/구름 위치, 주작은 위·중간·아래 날갯짓, 현무는 다리 교대와 뱀 목 자세를 확인.
- 첫 칸 30개를 1배 크기와 4배 비교 시트로 직접 확인. 해치 뿔/갈기, 처용 가면/꽃/소매, 청룡 뿔/수염/긴 몸, 백호 줄무늬/둥근 귀, 주작 날개/불꽃 꼬리, 현무 거북/감긴 뱀을 비교.
- GIF 60개를 Windows System.Drawing 독립 디코더로 읽고 모든 프레임 선택 성공. 모두 256×256. 전체 GIF는 12프레임, walk GIF는 6프레임.
- 실제 시간에 따라 GIF가 재생되는 화면은 보지 못함. 내장 브라우저: “The browser access host is unavailable”. Chrome: “Computer Use was not approved to use Google Chrome”. 연속 칸 검토와 디코딩 검사는 실시간 재생 확인을 대신하지 않음.

## 첫 서 있기 칸의 유약·금 비율

분모는 투명 픽셀을 뺀 첫 칸 전체 불투명 픽셀 수입니다. 몸뿐 아니라 관·후광·꼬리·구름 등도 포함합니다. 유약은 #4a0f42/#8a1a7a/#c62aa8/#f27ae0 합계, 금은 #a8862e/#e8c35a/#fff1c4 합계입니다. 금은 ★5에만 사용했습니다.

| 파일 | 유약 % | 금 % | 시트 전체 색 수 | 첫 칸 높이 px |
|---|---:|---:|---:|---:|
| haetae_s1.png | 44.7 | 0.0 | 14 | 40 |
| haetae_s2.png | 24.2 | 0.0 | 16 | 43 |
| haetae_s3.png | 26.6 | 0.0 | 16 | 46 |
| haetae_s4.png | 28.1 | 0.0 | 20 | 49 |
| haetae_s5.png | 56.1 | 2.5 | 25 | 51 |
| cheoyong_s1.png | 30.4 | 0.0 | 21 | 40 |
| cheoyong_s2.png | 34.8 | 0.0 | 19 | 43 |
| cheoyong_s3.png | 32.4 | 0.0 | 19 | 46 |
| cheoyong_s4.png | 31.8 | 0.0 | 20 | 49 |
| cheoyong_s5.png | 40.3 | 2.0 | 23 | 52 |
| dragon_s1.png | 35.7 | 0.0 | 17 | 40 |
| dragon_s2.png | 36.9 | 0.0 | 19 | 43 |
| dragon_s3.png | 34.4 | 0.0 | 19 | 46 |
| dragon_s4.png | 41.0 | 0.0 | 22 | 49 |
| dragon_s5.png | 36.8 | 4.4 | 25 | 52 |
| baekho_s1.png | 34.3 | 0.0 | 16 | 40 |
| baekho_s2.png | 33.6 | 0.0 | 17 | 43 |
| baekho_s3.png | 32.4 | 0.0 | 18 | 44 |
| baekho_s4.png | 29.5 | 0.0 | 21 | 45 |
| baekho_s5.png | 35.1 | 5.0 | 25 | 49 |
| jujak_s1.png | 50.2 | 0.0 | 21 | 40 |
| jujak_s2.png | 45.6 | 0.0 | 22 | 43 |
| jujak_s3.png | 39.7 | 0.0 | 21 | 46 |
| jujak_s4.png | 37.0 | 0.0 | 22 | 49 |
| jujak_s5.png | 57.9 | 4.7 | 25 | 52 |
| hyeonmu_s1.png | 53.6 | 0.0 | 16 | 40 |
| hyeonmu_s2.png | 49.5 | 0.0 | 17 | 43 |
| hyeonmu_s3.png | 48.5 | 0.0 | 19 | 46 |
| hyeonmu_s4.png | 44.4 | 0.0 | 22 | 49 |
| hyeonmu_s5.png | 39.2 | 3.6 | 25 | 52 |

★1 여섯 장 모두 유약 25% 이상. ★5 여섯 장 모두 유약 30% 이상·금 12% 이하. ★2~★4에는 별도 최저 비율 조건이 없으며 실제 측정치를 그대로 기재했습니다.

## 그리는 데 쓴 방법

1. image_gen으로 동일 인물의 12동작을 한 번에 4열×3행 원본으로 생성. 다음 별 단계는 앞 단계 원본을 참조해 편집. 칸별 독립 생성 없음.
2. JavaScript로 외곽과 연결된 밝은 배경 제거 및 알파 이진화, 지정 팔레트에 강제 맞춤, 작은 외톨이 성분 제거.
3. 각 시트에 공통 축척을 적용하여 최근접 축소. 각 칸 실루엣을 가운데 배치하고 최하단을 y=59에 정렬. 여백 확보 후 12칸 가로줄로 재배치.
4. 손실 없는 PNG 저장, 고정 팔레트 GIF 제작. 전체 GIF 지연은 순서대로 45,45,14,14,14,14,14,14,22,15,24,40cs; 이동 GIF는 각 14cs. 4배 정수 확대, 반복 재생.
5. 유약 비율이 낮았던 해치 ★1과 백호 ★5는 이미지 생성으로 다시 그린 뒤 같은 정리 절차 적용. 측정표는 교체 후 파일 기준.

## 못 한 것 / 걱정되는 것

- 실제 GIF 재생의 리듬·연결감은 브라우저 접근 제한으로 미확인. Claude가 GIF 재생 및 게임 화면에서 확인해야 합니다.
- 게임 실행, 게임 안의 걷기/공격/별 단계·청자/진사/흑유 변환은 확인하지 않았습니다.
- 저장소 Python 스크립트는 지시대로 실행하지 않았습니다. Claude가 scripts/check_sprites.py 및 게임 렌더 검사를 해야 합니다.
- 64px 축소로 ★5의 가는 금 균열·수염·후광 일부가 짧은 픽셀 군집으로 보입니다. 별 단계별 장식 밀도와 이동 중 중심 흔들림은 실제 게임에서 사용자 판단이 필요합니다.
- 백호처럼 가로로 긴 종은 칸 폭 제한 때문에 ★5 첫 칸 높이가 49px입니다. ★1 40px에서 점진적으로 커지며 spec의 약 52px 목표와 차이를 기록합니다.
- 범위 밖 파일·기존 kiln/enemy 그림·게임 코드·보호 파일을 수정하지 않았습니다. 커밋/푸시하지 않았습니다.

## 작업 메모 및 시작 상태

- 2026-12-01 사용자: “이 목록에 없는 파일은 만들거나 고치지 않는다.” → NOTES.md가 허용 목록에 없으므로 시작 상태와 작업 메모를 이 보고서에 기록.
- 2026-12-01 사용자: “별이 오를때마다 외형도 같이 변해야 해. 그래서 별 1개부터 별 5개까지 전부 외형이 다르도록 디자인해줘.” → 여섯 종 모두 별 단계별 별도 원본과 시트 작성.

작업 시작 git status --porcelain:

```text
 M project.godot
 M reports/boss/history.csv
?? work/2026-11-28-로고/render-project/
?? work/2026-11-28-로고/runtime-user/
?? work/2026-11-28-표지/render-project/
?? work/2026-11-30-UI그림/final-run2-backup/
?? work/2026-12-01-모션외형/handoff-15.log
?? work/2026-12-01-모션외형/preview-12/
?? work/2026-12-01-모션외형/preview-13/
?? work/2026-12-01-모션외형/preview-14/
```

작업 종료 git status --porcelain:

```text
 M project.godot
 M reports/boss/history.csv
?? assets/sprites/unit/baekho_s1.png
?? assets/sprites/unit/baekho_s2.png
?? assets/sprites/unit/baekho_s3.png
?? assets/sprites/unit/baekho_s4.png
?? assets/sprites/unit/baekho_s5.png
?? assets/sprites/unit/cheoyong_s1.png
?? assets/sprites/unit/cheoyong_s2.png
?? assets/sprites/unit/cheoyong_s3.png
?? assets/sprites/unit/cheoyong_s4.png
?? assets/sprites/unit/cheoyong_s5.png
?? assets/sprites/unit/dragon_s1.png
?? assets/sprites/unit/dragon_s2.png
?? assets/sprites/unit/dragon_s3.png
?? assets/sprites/unit/dragon_s4.png
?? assets/sprites/unit/dragon_s5.png
?? assets/sprites/unit/haetae_s1.png
?? assets/sprites/unit/haetae_s2.png
?? assets/sprites/unit/haetae_s3.png
?? assets/sprites/unit/haetae_s4.png
?? assets/sprites/unit/haetae_s5.png
?? assets/sprites/unit/hyeonmu_s1.png
?? assets/sprites/unit/hyeonmu_s2.png
?? assets/sprites/unit/hyeonmu_s3.png
?? assets/sprites/unit/hyeonmu_s4.png
?? assets/sprites/unit/hyeonmu_s5.png
?? assets/sprites/unit/jujak_s1.png
?? assets/sprites/unit/jujak_s2.png
?? assets/sprites/unit/jujak_s3.png
?? assets/sprites/unit/jujak_s4.png
?? assets/sprites/unit/jujak_s5.png
?? work/2026-11-28-로고/render-project/
?? work/2026-11-28-로고/runtime-user/
?? work/2026-11-28-표지/render-project/
?? work/2026-11-30-UI그림/final-run2-backup/
?? work/2026-12-01-모션외형/handoff-15.log
?? work/2026-12-01-모션외형/handoff-15.report.md
?? work/2026-12-01-모션외형/preview-12/
?? work/2026-12-01-모션외형/preview-13/
?? work/2026-12-01-모션외형/preview-14/
?? work/2026-12-01-모션외형/preview-15/
?? work/2026-12-01-모션외형/sheet-15.png
```

시작부터 존재한 project.godot, reports/boss/history.csv 및 기타 untracked 경로는 이 작업에서 손대지 않았습니다.

## 생성 원본과 최종 사용 프롬프트

아래 원본 경로는 이미지 도구가 자동 저장한 파일입니다. 저장소에는 허용된 최종 자산만 기록했습니다. 원본은 수정/삭제하지 않았습니다.

### haetae_s1

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-836bbfcf-1b46-4b1b-8224-596334a7d4b7.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine pixel-art animation atlas, Haetae star level 1. Produce 12 coherent animation frames of EXACTLY THE SAME right-facing quadruped Korean haetae: lionlike ceramic guardian with a SINGLE forehead horn, curly mane, squat powerful four legs, rounded muzzle. Matte gray ceramic face and curly mane, magenta glazed body sections covering 35-45% of opaque sprite. Simple newly fired figurine, no armor crown or gold. Handcrafted compact pixel clusters, dark brown 1px equivalent contour, light upper left, hard pixel edges, no gradients noise dithering text labels or shadow floor. Fixed palette #282322 #38352f #66635b #929085 #b9b9aa #dddccf and glaze ONLY #4a0f42 #8a1a7a #c62aa8 #f27ae0. Transparent background. Layout EXACTLY 4 columns x 3 rows equal square cells, no gaps or labels. Read cells row-major: 0 neutral idle; 1 tiny breathing idle; 2 walk left foreleg and right hindleg reaching forward; 3 walk weight down bent legs; 4 walk passing raised legs; 5 opposite right foreleg left hindleg forward; 6 opposite weight down; 7 opposite passing raised legs; 8 attack windup crouch backward; 9 attack horn thrust and forepaw swipe right; 10 attack recovery; 11 hit flinch leaning backward shut eyes. All cells align fixed body center and grounded foot baseline 4/64 above cell bottom; enough margin each side, entire character within cell. Character about 40/64 of cell height. Four feet must articulate with distinctly different contact and passing poses, no whole-image translation posing as walk. Keep face, horn, curly mane identity and body size identical across all 12. Intended downsample to 64x64 pixels per cell, silhouette must remain distinct. REQUIRED CORRECTION: keep this exact star-1 simple haetae, grid, face, horn, scale and all 12 poses unchanged. Change GRAY PAWS and LOWER CURLS OF MANE to the same magenta glazed ceramic as body. Upper mane and muzzle remain gray. This must increase glazed opaque area from 20% to at least 35%. No added clothes armor cap cape gold or jewelry; stay star 1. All paws magenta, lower mane curls magenta in EVERY frame.
```

### haetae_s2

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-684378e8-3a81-47ed-bc61-c725df96dd2d.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine pixel-art animation atlas, Haetae star level 2. Produce 12 coherent animation frames of EXACTLY THE SAME right-facing quadruped Korean haetae: lionlike ceramic guardian with a SINGLE forehead horn, curly mane, squat powerful four legs, rounded muzzle. Matte gray ceramic face and curly mane, magenta glazed body sections covering 35-45% of opaque sprite. Star 2 trained guardian: same face, horn and curly mane, add small ceramic brow cap and a distinct glazed chest collar with tied belt; full body glaze occupying 45-55% of sprite, no gold. Handcrafted compact pixel clusters, dark brown 1px equivalent contour, light upper left, hard pixel edges, no gradients noise dithering text labels or shadow floor. Fixed palette #282322 #38352f #66635b #929085 #b9b9aa #dddccf and glaze ONLY #4a0f42 #8a1a7a #c62aa8 #f27ae0. Transparent background. Layout EXACTLY 4 columns x 3 rows equal square cells, no gaps or labels. Read cells row-major: 0 neutral idle; 1 tiny breathing idle; 2 walk left foreleg and right hindleg reaching forward; 3 walk weight down bent legs; 4 walk passing raised legs; 5 opposite right foreleg left hindleg forward; 6 opposite weight down; 7 opposite passing raised legs; 8 attack windup crouch backward; 9 attack horn thrust and forepaw swipe right; 10 attack recovery; 11 hit flinch leaning backward shut eyes. All cells align fixed body center and grounded foot baseline 4/64 above cell bottom; enough margin each side, entire character within cell. Character about 43/64 of cell height. Four feet must articulate with distinctly different contact and passing poses, no whole-image translation posing as walk. Keep face, horn, curly mane identity and body size identical across all 12. Intended downsample to 64x64 pixels per cell, silhouette must remain distinct. Reference image is the SAME Haetae at star 1. Evolve its outfit only. Keep the reference's 4x3 atlas layout and 12 actions, same character identity. Make six walk poses more visibly different.
```

### haetae_s3

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-85ee584e-78e7-41f9-a855-113c4dacd931.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine pixel-art animation atlas, Haetae star level 3. Produce 12 coherent animation frames of EXACTLY THE SAME right-facing quadruped Korean haetae: lionlike ceramic guardian with a SINGLE forehead horn, curly mane, squat powerful four legs, rounded muzzle. Matte gray ceramic face and curly mane, magenta glazed body sections covering 35-45% of opaque sprite. Star 3 elite guardian: same face single horn and curly mane, distinct LARGE MAGENTA GLAZED shoulder armor plates and segmented breastplate, brow cap, tied belt and gray tassels. Glaze 50% of sprite. No gold, no halo. Handcrafted compact pixel clusters, dark brown 1px equivalent contour, light upper left, hard pixel edges, no gradients noise dithering text labels or shadow floor. Fixed palette #282322 #38352f #66635b #929085 #b9b9aa #dddccf and glaze ONLY #4a0f42 #8a1a7a #c62aa8 #f27ae0. Transparent background. Layout EXACTLY 4 columns x 3 rows equal square cells, no gaps or labels. Read cells row-major: 0 neutral idle; 1 tiny breathing idle; 2 walk left foreleg and right hindleg reaching forward; 3 walk weight down bent legs; 4 walk passing raised legs; 5 opposite right foreleg left hindleg forward; 6 opposite weight down; 7 opposite passing raised legs; 8 attack windup crouch backward; 9 attack horn thrust and forepaw swipe right; 10 attack recovery; 11 hit flinch leaning backward shut eyes. All cells align fixed body center and grounded foot baseline 4/64 above cell bottom; enough margin each side, entire character within cell. Character about 46/64 of cell height. Four feet must articulate with distinctly different contact and passing poses, no whole-image translation posing as walk. Keep face, horn, curly mane identity and body size identical across all 12. Intended downsample to 64x64 pixels per cell, silhouette must remain distinct. Evolve the referenced star 2 outfit, preserve character and motion layout exactly.
```

### haetae_s4

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-53125c4d-3d07-440d-8f75-30283374eecf.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine pixel-art animation atlas, Haetae star level 4. Produce 12 coherent animation frames of EXACTLY THE SAME right-facing quadruped Korean haetae: lionlike ceramic guardian with a SINGLE forehead horn, curly mane, squat powerful four legs, rounded muzzle. Matte gray ceramic face and curly mane, magenta glazed body sections covering 35-45% of opaque sprite. Star 4 master guardian: retain glazed shoulder plates and breastplate, add a distinct swept-back MAGENTA GLAZED ceremonial cape/banner rising above back and trailing behind haunch, dark COPPER trim #8a6a48 (NOT yellow or gold). Same horn face curly mane. Broad body and cape 55% magenta glaze. No gold halo. Handcrafted compact pixel clusters, dark brown 1px equivalent contour, light upper left, hard pixel edges, no gradients noise dithering text labels or shadow floor. Fixed palette #282322 #38352f #66635b #929085 #b9b9aa #dddccf and glaze ONLY #4a0f42 #8a1a7a #c62aa8 #f27ae0. Transparent background. Layout EXACTLY 4 columns x 3 rows equal square cells, no gaps or labels. Read cells row-major: 0 neutral idle; 1 tiny breathing idle; 2 walk left foreleg and right hindleg reaching forward; 3 walk weight down bent legs; 4 walk passing raised legs; 5 opposite right foreleg left hindleg forward; 6 opposite weight down; 7 opposite passing raised legs; 8 attack windup crouch backward; 9 attack horn thrust and forepaw swipe right; 10 attack recovery; 11 hit flinch leaning backward shut eyes. All cells align fixed body center and grounded foot baseline 4/64 above cell bottom; enough margin each side, entire character within cell. Character about 49/64 of cell height. Four feet must articulate with distinctly different contact and passing poses, no whole-image translation posing as walk. Keep face, horn, curly mane identity and body size identical across all 12. Intended downsample to 64x64 pixels per cell, silhouette must remain distinct. Evolve referenced star 3 outfit, preserve identity and same 12 motion poses and grid layout. Keep cape inside each cell.
```

### haetae_s5

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-00edcb61-2872-4296-9f06-b51ed2d53917.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine pixel-art animation atlas, Haetae star level 5. Produce 12 coherent animation frames of EXACTLY THE SAME right-facing quadruped Korean haetae: lionlike ceramic guardian with a SINGLE forehead horn, curly mane, squat powerful four legs, rounded muzzle. Matte gray ceramic muzzle only. MAGENTA GLAZED CURLY MANE, BODY, LEGS, ARMOR, AND CAPE covering 60% of opaque sprite. Star 5 legendary guardian: retain single horn, curly mane, chest and shoulder plates and cape. Small elegant gold crown around single horn, a thin incomplete halo behind head, a few fine kintsugi gold cracks on MAGENTA armor. GOLD at most 7% of opaque pixels, broad areas always magenta, gold never fills chest or cape. Handcrafted compact pixel clusters, dark brown 1px equivalent contour, light upper left, hard pixel edges, no gradients noise dithering text labels or shadow floor. Fixed palette #282322 #38352f #66635b #929085 #b9b9aa #dddccf and gold #a8862e #e8c35a #fff1c4; glaze ONLY #4a0f42 #8a1a7a #c62aa8 #f27ae0. Transparent background. Layout EXACTLY 4 columns x 3 rows equal square cells, no gaps or labels. Read cells row-major: 0 neutral idle; 1 tiny breathing idle; 2 walk left foreleg and right hindleg reaching forward; 3 walk weight down bent legs; 4 walk passing raised legs; 5 opposite right foreleg left hindleg forward; 6 opposite weight down; 7 opposite passing raised legs; 8 attack windup crouch backward; 9 attack horn thrust and forepaw swipe right; 10 attack recovery; 11 hit flinch leaning backward shut eyes. All cells align fixed body center and grounded foot baseline 4/64 above cell bottom; enough margin each side, entire character within cell. Character about 52/64 of cell height. Four feet must articulate with distinctly different contact and passing poses, no whole-image translation posing as walk. Keep face, horn, curly mane identity and body size identical across all 12. Intended downsample to 64x64 pixels per cell, silhouette must remain distinct. Evolve referenced star 4. Preserve 12-frame layout and identity; glaze both mane and paws to ensure recolorable surface is dominant.
```

### cheoyong_s1

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-061fb44b-91a0-4205-a031-0772216adb78.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels. Subject: CHEOYONG star1. Korean Cheoyong mask dancer with unmistakable LARGE ROUND smiling ceramic mask, broad nose, thick dark arched eyebrows, prominent mustache and small beard, rightward 3/4 profile. Small black SAMO hat with one simple red flower, very wide hanging sleeves in MAGENTA glazed hanbok, gray mask, gray hands and feet. Simple robe with no armor, no cape, no gold. Figure height 40/64 cell. Locomotion frames 2-7 are a clearly articulated Korean dance walk: knees alternating lifted and planted, feet crossing and stepping out, arms and very wide sleeves swinging in opposition, consistent mask face. Attack 8 draw sleeves back,9 both sleeves sweep strongly right,10 settle. Keep ceramic doll body proportions similar to provided reference aesthetic but detailed face.
```

### cheoyong_s2

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-a476af10-a1d3-45cd-94a5-79bb0b847a90.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels. Subject: CHEOYONG star1. Korean Cheoyong mask dancer with unmistakable LARGE ROUND smiling ceramic mask, broad nose, thick dark arched eyebrows, prominent mustache and small beard, rightward 3/4 profile. Small black SAMO hat with one simple red flower, very wide hanging sleeves in MAGENTA glazed hanbok, gray mask, gray hands and feet. Simple robe with no armor, no cape, no gold. Figure height 40/64 cell. Locomotion frames 2-7 are a clearly articulated Korean dance walk: knees alternating lifted and planted, feet crossing and stepping out, arms and very wide sleeves swinging in opposition, consistent mask face. Attack 8 draw sleeves back,9 both sleeves sweep strongly right,10 settle. Keep ceramic doll body proportions similar to provided reference aesthetic but detailed face. EDIT to CHEOYONG STAR 2: preserve round mask face, mustache, beard, flowered samo and exact 12 dance poses and 4x3 layout. Robe fully magenta glaze, slightly taller hat with two red flowers, substantial tied sash belt with a decorated ceramic knot, distinct cuff bands. Increase silhouette to 43/64 cell height. No gold, no armor yet. True transparent background.
```

### cheoyong_s3

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-57deb477-5a14-455f-975f-8cc7b82c0b48.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels. Subject: CHEOYONG star1. Korean Cheoyong mask dancer with unmistakable LARGE ROUND smiling ceramic mask, broad nose, thick dark arched eyebrows, prominent mustache and small beard, rightward 3/4 profile. Small black SAMO hat with one simple red flower, very wide hanging sleeves in MAGENTA glazed hanbok, gray mask, gray hands and feet. Simple robe with no armor, no cape, no gold. Figure height 40/64 cell. Locomotion frames 2-7 are a clearly articulated Korean dance walk: knees alternating lifted and planted, feet crossing and stepping out, arms and very wide sleeves swinging in opposition, consistent mask face. Attack 8 draw sleeves back,9 both sleeves sweep strongly right,10 settle. Keep ceramic doll body proportions similar to provided reference aesthetic but detailed face. EDIT to CHEOYONG STAR 3: exact same round mask, eyebrow mustache beard and flowered samo, same 12 dance poses and 4x3 atlas. Add prominent MAGENTA ceramic shoulder plates and a layered MAGENTA breastplate over the wide-sleeved robe, large decorative knotted sash with ivory tassels, two flowers on taller hat. Armor should visibly enlarge shoulders while sleeves stay flowing, glaze 50% of opaque sprite. Height 46/64. No gold, no cape yet. Transparent background.
```

### cheoyong_s4

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-d6635b40-7ec6-4842-9a90-f8bfd6a3bfbe.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference into CHEOYONG STAR4. Same mask dancer with large round smiling gray mask thick eyebrows, moustache beard, two-flower samo, magenta ceramic shoulder and chest plates over flowing magenta wide sleeves. ADD flowing MAGENTA cape trailing behind, high ornate black samo crown wings, restrained COPPER edges and a tall copper back fan ornament. Distinct from star3. 49/64 height. No gold. Same 12 poses arranged4x3: idle idle SIX dance walking poses windup sleeve strike recover flinch; alternate knees feet and sleeves. TRANSPARENT background.
```

### cheoyong_s5

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-22f90735-c4fd-4061-b75d-d130d919591f.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference into CHEOYONG STAR5 divine dancer. Same gray smiling round mask moustache beard flowered hat, broad MAGENTA layered sleeves shoulder chest plates and sweeping cape. Replace large COPPER back ornament with MAGENTA ceramic fan and only a thin GOLD halo contour. Add tiny gold crown on flowered hat and sparse fine kintsugi cracks on mask. Twelve same distinct poses and 4x3 layout. Gold only tiny crown points, THIN halo ring, fine kintsugi lines and edge tips; <=6% of opaque surface gold. Gold colors #a8862e #e8c35a #fff1c4. Main body 50% MAGENTA GLAZE. No gold armor surfaces. 52/64 height.
```

### dragon_s1

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-7516b49b-6eeb-4f2f-86be-692e2d8ca1d6.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  Subject AZURE DRAGON STAR1, a long serpentine KOREAN EASTERN DRAGON ceramic figurine, NO wings. S curved MAGENTA glazed scaly body and tail, gray belly, branching deer antlers, long gray whiskers, four small clawed legs, small gray cloud curls beneath. Rightward long snout and expressive eyes. Unarmored plain beast, no crown no gold. 40/64 height, coil length fits cell. SIX movement poses clearly undulate the long body and trailing tail crest successively and alternate four feet riding clouds; not a repeated static dragon. Attack8 curl neck back,9 extend neck and foreclaw right,10 retract,11 flinch. Magenta >=45% of silhouette. Use reference for ceramic pixel aesthetic only, NOT lion anatomy.
```

### dragon_s2

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-e01f39db-ad8b-494e-88df-e263e6e298b9.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference dragon into STAR2. Same Korean eastern long serpentine dragon antlers whiskers four claws cloud feet. Add small MAGENTA glazed forehead cap between antlers, MAGENTA collar and tied ceramic belt around upper torso with a single ivory knot. Body retains magenta scales and gray belly. Slightly larger43/64. No armor, no cape, no gold. Preserve twelve4x3 distinct movement phases including undulating tail and alternating feet, attack windup thrust recovery flinch. Keep margins.
```

### dragon_s3

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-94340151-fdca-4409-9e46-304463591df9.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference dragon to STAR3. Same long eastern dragon, antlers whiskers gray belly and cloud feet, magenta scaly body. Add broad MAGENTA glazed shoulder plates on front shoulders, tiered breastplate around neck base, ivory-knotted sash, larger forehead cap. Plates visibly thicken shoulders, no cape no gold.46/64 height. Twelve consistent4x3 motion frames undulating spine and tail and alternate clawed feet; distinct windup neck thrust recover flinch.
```

### dragon_s4

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-3e06deca-2112-43c2-9acb-50349e9af24c.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference dragon to STAR4. Same magenta serpentine eastern dragon antlers whiskers four claws cloud curls, gray belly. Retain magenta shoulder/breastplate and forehead cap. ADD long MAGENTA cape sweeping backwards along the flank, pronounced magenta dorsal fin standard with restrained COPPER edging, copper antler bands.49/64 height. No gold. Same12 coherent phases4x3, undulating tail and alternating claws, cape follows motion. Leave space around each figure.
```

### dragon_s5

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-c490033a-d991-462f-8992-c647d337c776.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference to DRAGON STAR5 divine eastern dragon. Same anatomy and 12 coherent motion poses4x3. Main head mane body armor and cape largely MAGENTA glaze, gray muzzle whiskers horns belly and cloud feet. Add small GOLD crown between antlers, thin GOLD halo ring behind head, fine sparse golden kintsugi cracks on gray cheek and magenta plates. More elaborate dorsal MAGENTA fins. No broad gold. Gold only tiny crown points, THIN halo ring, fine kintsugi lines and edge tips; <=6% of opaque surface gold. Gold colors #a8862e #e8c35a #fff1c4. Main body 50% MAGENTA GLAZE. No gold armor surfaces. 52/64 height.
```

### baekho_s1

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-d7d0c6e4-d7cd-4e84-b4a5-d6a5606de33f.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  Subject BAEKHO STAR1 Korean WHITE TIGER ceramic guardian. Unmistakable quadruped tiger, ROUND ears, no horns NO lion mane, large square gray-white muzzle and cheeks, broad gray-white forehead with dark ink TIGER STRIPES, dark tiger stripes along MAGENTA glazed torso and legs and long curved tail. Glaze >=45% of whole silhouette, white-gray face belly paws. Large powerful paws. Simple unarmored form40/64. Four-legged six-phase gait frames2-7: fore-left/hind-right forward then planted, opposite pair lifted, pass, forward, planted; visible negative gaps between legs, stable torso same tiger. Attack8 crouch9 swipe big forepaw right10 retract11 flinch with squeezed eyes.4x3 transparent. Reference aesthetic only do not copy dragon anatomy.
```

### baekho_s2

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-42edb098-f061-4630-98b1-bac07217fe96.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference BAEKHO TIGER to STAR2. Same gray-white tiger face with dark forehead cheek stripes, round ears, no mane no horns, magenta body with dark tiger stripes long striped tail huge gray paws. ADD simple magenta forehead cap BETWEEN ears and magenta neck collar, small tied belt across chest with ivory knot.43/64 height. No gold, no shoulder armor yet. Preserve12 poses4x3 including six articulated quadruped gait phases. Important preserve stripes and separate legs, true tiger.
```

### baekho_s3

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-3275271f-581c-4e98-a99c-8f5281ed69a2.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference to BAEKHO STAR3. Same white-gray tiger head ROUND ears dark stripes, magenta striped body and long curved tail, massive gray paws. ADD conspicuous MAGENTA ceramic shoulder guards and layered MAGENTA breastplate, ivory tasselled knot. Keep side flank stripes clearly exposed, no cape no gold. Small forehead cap stays.46/64 height. Same4x3 twelve poses, six quadruped gait phases with clear separation between planted and lifted paws, crouch swipe recovery flinch.
```

### baekho_s4

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-7973b380-bf57-4ed2-a50e-a5a65829c7ff.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference to BAEKHO STAR4. Same striped white-face tiger round ears magenta stripes long tail big paws, keep magenta shoulder/breastplate. ADD prominent flowing MAGENTA cape draped on back with COPPER trim, copper-backed fanlike crest on shoulders behind head, upgraded forehead cap with small copper edge. Keep face stripes and paw gait visible, no gold.49/64 height. Twelve4x3 exact poses articulated quadruped gait, crouch swipe recovery flinch.
```

### baekho_s5

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-ccb54487-c576-4132-a549-8db4bf84c6ee.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference to BAEKHO STAR5. SAME white tiger striped face round ears four paws long striped tail. MAGENTA body flank shoulder plate breastplate large cape back fan, preserve white-gray face belly paws. Add small golden crown between ears, THIN gold halo behind head, fine sparse golden kintsugi lines on face and armor, thin gold cape edge ONLY. Body remains MAGENTA at least45%. Twelve4x3 poses exactly preserving six different gait phases crouch swipe recovery flinch. Gold only tiny crown points, THIN halo ring, fine kintsugi lines and edge tips; <=6% of opaque surface gold. Gold colors #a8862e #e8c35a #fff1c4. Main body 50% MAGENTA GLAZE. No gold armor surfaces. 52/64 height. CORRECTION: glaze coverage insufficient. In ALL twelve poses make FRONT PAW UPPER SURFACES AND WRISTS MAGENTA CERAMIC, leave only three tiny gray claw tips. Replace gray belly patch with MAGENTA glazed plate. Keep white gray tiger FACE and dark stripes unchanged. Gold stays thin. All body armor cape paws and belly glaze; target50%. Do not add decorations.
```

### jujak_s1

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-612cd0d3-11dc-447d-a7b2-d67fd151b72f.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  Subject JUJAK STAR1 Korean phoenix VERMILION BIRD ceramic figurine. Slender long neck gray ceramic head with crest, sharp gray beak, broad OPEN feathered wings, very long trailing FLAME-SHAPED tail feathers curling behind and downward. Main wings torso and flowing tail all MAGENTA GLAZE at least55%, small red-orange feather tips only, gray feet and beak. No armor crown or gold.40/64 standing height, wing tips within cell at all phases. True bird, not mammal. SIX locomotion frames2-7 show a COMPLETE WING BEAT: wings high up, half down, full down, down-back, rising half, high back. Tail drifts with each flap; same bird anatomy head body size throughout. Frame8 tuck neck and wings,9 peck/lunge right with wings open,10 return,11 recoil eyes shut.4x3 twelve frames transparent. Reference for ceramic aesthetic only.
```

### jujak_s2

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-88d2dc01-67b7-4412-97f9-d719234cc44a.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference JUJAK phoenix to STAR2. Same gray bird face and curved beak crest, long neck, MAGENTA wings body long curling flame tail with small red-orange tips. ADD MAGENTA forehead cap behind beak crest, narrow MAGENTA collar, tied waist sash with small ivory knot on breast. No armor yet no cape no gold.43/64 idle height. SAME12 poses4x3 complete six phase wingbeat high half-down full-down down-back rising high, long tail follows, tuck peck recover flinch. Keep full wings tail within each cell.
```

### jujak_s3

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-7ce026b5-a1f3-461f-a52c-eefcb85845de.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference JUJAK phoenix to STAR3. Same gray bird face beak neck crest, MAGENTA broad wings long flame tail small red-orange tips. Add distinct tiered MAGENTA breastplate over chest and ceramic MAGENTA shoulder guards at wing roots, thicker ivory-knotted sash with two tassels. Headband stays. No cape or gold.46/64 idle height. Preserve anatomy and complete six-phase wingbeat4x3 twelve frames with idle idle six flaps tuck peck recover flinch. Margin around silhouette.
```

### jujak_s4

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-cbd3ddcd-2890-4962-8d4a-3454d098609c.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference JUJAK to STAR4. Same phoenix gray head long neck beak, open magenta wings long flame tail red-orange tips, magenta breastplate and shoulder guards knot tassels. ADD two long MAGENTA ceremonial back pennants sweeping behind along tail, COPPER edges on armor and pennants, taller MAGENTA back crest. Distinct silhouette but do not obscure wing joint.49/64 idle. No gold. SAME12 poses4x3 six complete wingbeat phases, tuck peck recover flinch. Full silhouette must fit cells.
```

### jujak_s5

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-22a9c2a2-c2ac-495c-b2e8-632bc93fce93.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference JUJAK to STAR5 divine phoenix. Same gray ceramic bird head beak long neck, MAGENTA wings flame tail breastplate pennants shoulder armor. Add tiny GOLD crown in crest and THIN GOLD halo behind head, fine kintsugi cracks on breastplate and neck. All large surfaces MAGENTA, reduce red-orange to small feather tips. Replace broad copper edging with very thin gold outline only, at least50% magenta. Preserve same12 frames4x3 six articulated wingbeat phases tuck peck recover flinch. Gold only tiny crown points, THIN halo ring, fine kintsugi lines and edge tips; <=6% of opaque surface gold. Gold colors #a8862e #e8c35a #fff1c4. Main body 50% MAGENTA GLAZE. No gold armor surfaces. 52/64 height.
```

### hyeonmu_s1

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-8c5a6196-ccc9-430b-85a0-9d29f237ccc8.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  Subject HYEONMU STAR1 Korean BLACK TORTOISE AND SNAKE guardian ceramic figurine. Large low domed turtle shell with bold HEXAGON plates MAGENTA glazed, sturdy gray turtle head facing right, four short thick legs with MAGENTA upper scales gray toes. One clearly separate SNAKE coils around shell and torso, raises distinct small snake head on S-shaped neck above back, snake MAGENTA with gray belly. Two heads turtle front lower and snake above rear, NO horns no mane no wings. Shell and snake magenta >=55% silhouette. Simple unarmored form40/64 height. Six locomotion frames2-7 short heavy alternating turtle footsteps with feet clearly lifted and extended, snake neck sways fluidly left/right, shell stable.8 turtle withdraws and snake coils9 turtle extends head and snake strikes right10 retract11 both flinch eyes shut.4x3 twelve poses. No gold. Reference aesthetic only.
```

### hyeonmu_s2

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-28a5caac-f412-4d3c-aa14-6c57976c53a0.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference HYEONMU to STAR2. Same large MAGENTA hexagonal turtle shell, gray turtle face, MAGENTA short legs gray toes, MAGENTA snake coiled visibly around shell and body with gray belly raised head. Add small MAGENTA forehead cap on turtle head, MAGENTA belt around shell under snake with ivory knot near chest. Small cap also on snake head.43/64 height. No gold no armor yet. Same12 poses4x3 six alternating heavy turtle steps with swaying snake, withdraw strike retract flinch. Do not merge two heads.
```

### hyeonmu_s3

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-4cf8f531-f4d1-4a25-9588-25c9dbac8f7d.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference HYEONMU to STAR3. Same turtle+coiled snake two heads, large MAGENTA hexagonal shell gray turtle face MAGENTA legs gray toes, raised MAGENTA snake gray belly. ADD MAGENTA ceramic shoulder guards above forelegs and layered MAGENTA breastplate below turtle head, larger ivory knot with tassels, thickened raised shell rim. Keep snake visibly wrapping OVER shell armor, heads unchanged with small caps.46/64 height. No gold no cape. Same12 poses4x3 six alternating short-leg steps, snake undulates, coil strike retract flinch.
```

### hyeonmu_s4

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-720a5d69-8532-45bb-b7cf-78542ee9c801.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference HYEONMU to STAR4. Same large MAGENTA hexagon shell turtle gray face magenta legs gray toes and separate MAGENTA snake coil gray belly, magenta shoulder/breastplate ivory knot. ADD compact flowing MAGENTA mantle from shell rear, tall MAGENTA shell-back fan ornament with COPPER border, copper rim on shell armor. Must keep hexagon pattern exposed and snake coil unmistakable in front.49/64 height. No gold. Same12 poses4x3 six articulated heavy alternating steps and snake swaying, withdraw strike retract flinch.
```

### hyeonmu_s5

원본: C:\Users\pc\.codex\generated_images\01a2261d-9c01-73e3-99c1-b6dc3af69c26\exec-0c57fe0d-c49f-41b4-8ac4-4b28b5112110.png

```text
Use case: stylized-concept. Asset: KILNBORN Korean ceramic figurine PIXEL ART animation atlas. Transparent background. EXACTLY 4 columns x 3 rows equal cells without gutters, labels, text or decorations outside characters. Twelve frames row-major: 0 idle,1 tiny breathing idle,2-7 SIX different locomotion phases,8 attack windup,9 attack extended impact,10 recovery,11 flinch backwards with shut eyes. ALL face RIGHT. Fixed body center, consistent identity and anatomy throughout; NO sliding a static pose. Feet baseline same, whole silhouette inside each cell with margin. Render as compact 64px-style hand placed pixel clusters, dark ink-brown contour, selective inner lines, light from upper left, hard 2-3 shade clusters, NO blur gradients speckle noise dithering. Matte gray ceramic and MAGENTA GLAZE, magenta represents recolorable glaze so must cover at least 40% of total opaque sprite. Palette: #282322 #38352f #66635b #929085 #b9b9aa #dddccf; glaze exactly #4a0f42 #8a1a7a #c62aa8 #f27ae0; small other materials #5a4630 #8a6a48 #b98a5e #7a5a44 #e8dcb8 #f2e6c8 #6f6c66 #b0b8c0 #dfe6ee #b8463a #7a2a24 #6b9878 #a6c5a3 #ff9a3c. Gold forbidden except star5. Same identity across star levels.  EDIT reference HYEONMU to STAR5. Same gray turtle face, large MAGENTA hexagon shell, MAGENTA stout legs gray toes, separately identifiable MAGENTA snake coiled around shell with gray belly and raised head. Keep MAGENTA shoulder and chest armor ivory knot, MAGENTA back mantle and shell-back fan. ADD tiny gold crown on turtle, thin gold halo ring BEHIND fan, fine gold kintsugi seams across MAGENTA hexagonal shell. Shell must stay at least 70% magenta; gray face readable; NO broad gold plates. Snake remains magenta with gray belly.  Gold only tiny crown points, THIN halo ring, fine kintsugi lines and edge tips; <=6% of opaque surface gold. Gold colors #a8862e #e8c35a #fff1c4. Main body 50% MAGENTA GLAZE. No gold armor surfaces. 52/64 height. Twelve poses as reference: idle0,breath1, six distinct alternating turtle steps2-7 with swaying snake,8 withdraw windup,9 thrust head and snake strike,10recovery,11flinch with shut eyes. Keep all twelve inside equal4x3 cells, SAME scale.
```
