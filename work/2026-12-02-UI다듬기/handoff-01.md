# Codex 작업 지시서

- 날짜: 2026-12-02
- 작업 폴더: work/2026-12-02-UI다듬기/
- 지시서 번호: 01

## 먼저 읽을 것
1. AGENTS.md
2. art/rubric.md 와 art/references/ (우리 그림체)
3. work/2026-12-02-UI다듬기/NOTES.md (이 작업에서 정한 것)
4. 시안 (사용자가 승인함): https://claude.ai/artifact/CzcRhrv2uF6FfGE1CdtaDB — 열 수 없으면 아래 "부품마다" 설명만으로 그린다
5. 지금 UI 그림 (모양·크기 참고, 고치지 않는다): assets/sprites/ui/button_9.png, button_primary_9.png, panel_9.png, panel_corner.png, card_9.png, chip_9.png, title_plate_9.png
6. 지금 화면: work/2026-12-02-로비정리/로비_2차.png, work/2026-12-02-로비정리/스테이지_지도.png

## 목표 (사용자 말 그대로)
> "Codex랑 Claude 아티팩트를 활용해서 지금 UI 중에서 미흡하고 너무 기본적인 느낌만 내는 부분은 새롭게 세련되게 다듬으면 좋겠어."
> "이대로 가고 코드로 직접 그리기로 해줘."

해석(참고용): 시안의 방향(옻칠 나무판 + 금박 + 한지 + 청자)을 **9칸 늘림 그림(9-slice)** 과 작은 부품 그림으로 만든다.
게임은 640×400 으로 그린 뒤 2배로 보여 주므로 그림 1px = 화면 2px. 지금 그림처럼 **또렷한 픽셀, 반투명 없음(알파는 0 또는 255), 그림 하나에 색 24개 이하**.
코드 연결(어떤 버튼에 어떤 그림을 쓸지)은 Claude 가 한다. Codex 는 그림 파일만 만든다.

## 그리는 방법 (사용자가 정한 것)
- [ ] 이미지 생성 기능(image_gen)으로 그린다
- [x] 코드로 직접 그린다 — 도형·테두리·모서리를 픽셀 단위로 정확하게
- [ ] 이미지 생성 후 코드로 다듬는다

정한 방법을 쓸 수 없으면 다른 방법으로 바꾸지 말고 `결과: 못 돌림` 으로 보고한다.
그림을 만드는 코드는 아래 범위의 `tools/ui_art/make_ui_v2.*` 한 파일에 둔다 (언어는 Codex 가 쓸 수 있는 것: Node.js 등. **Python 은 쓰지 않는다** — Windows 쓰기 모드에서 안 됨).

## 9칸 늘림 그림 규칙
- 가장자리 `m` px (표의 "여백") 안쪽은 늘어나도 깨지지 않게 **가운데 줄은 한 색이거나 가로·세로로 반복되는 무늬**.
- 모서리 `m×m` 은 그대로 쓰이므로 장식은 모서리에.
- 입체감은 그러데이션 대신 **줄 단위 명암**: 위 1~2줄 밝게, 아래 2~3줄 어둡게, 바깥 1px 검은 테(#0a070c).

## 색 (시안과 같게)
- 옻칠 어둠 #1d1622 · 깊은 바탕 #120d14 · 검은 테 #0a070c
- 금박 #d9a441 · 금 그림자 #8a6420 · 놋쇠 #a8803c · 짙은 갈색 테 #6b4a2a / #5a4430
- 붉은 옻칠 #a3302a · 밝은 #d8584a · 어두운 #6a1a16 · 낙관 붉은 #b8322a
- 나무 #3a2a20 · 밝은 #5a4430 · 어두운 #22180f
- 한지 #e8dcc4 · 밝은 #fff6e4 · 먹 #2a1a14
- 청자 #7fb8a4 · 밝은 #c8ecd8 · 어두운 #4a7a6a
- 잠김 #2a2228 / #4a4058 · 회색 글자 #6b6478

## 부품마다 (모두 새 파일, assets/sprites/ui/ 안)
| 파일 | 크기 | 여백 m | 모양 |
|---|---|---|---|
| btn_main_9.png | 32×32 | 8 | 주 버튼: 붉은 옻칠 판, 바깥 1px 검은 테 → 2px 금박 테, 안쪽 위 2줄 밝은 붉은색, 아래 3줄 어두운 붉은색. 네 모서리 1px 깎기 |
| btn_main_down_9.png | 32×32 | 8 | 위 버튼을 누른 모습: 밝은 줄이 아래로, 전체 1px 내려감(위 1줄은 어둡게) |
| btn_sub_9.png | 32×32 | 8 | 보조 버튼: 어두운 나무 판, 2px 놋쇠 테, 위 2줄 밝은 나무, 아래 2줄 어두운 나무 |
| btn_off_9.png | 32×32 | 8 | 못 누르는 버튼: #26212c 판, 2px #3a3346 테, 명암 없음 |
| tab_on_9.png | 32×32 | 8 | 고른 탭: 한지 판(아래 변은 열림 — 아래 테 없음), 2px 놋쇠 테, 오른쪽 위 모서리 3px 접힌 귀(한지 밝은색 삼각형) |
| tab_off_9.png | 32×32 | 8 | 안 고른 탭: #2a2030 판, 2px 짙은 갈색 테, 위 1줄 밝게 |
| chip_slot_9.png | 24×24 | 8 | 자원 칩 바탕: 깊은 바탕이 움푹 들어간 홈(위 2줄 더 어둡게 = 안쪽 그림자), 2px 짙은 갈색 테, 아래 1px 금 그림자 |
| medal.png | 18×18 | — | 아이콘 받침: 둥근 금속 고리(놋쇠 2px 원, 위쪽 1px 금박 하이라이트), 가운데는 투명 (아이콘이 들어간다) |
| panel_lacquer_9.png | 48×48 | 12 | 패널: 옻칠 어둠 판, 바깥 2px 검은 테, 그 안 1px 짙은 갈색, 2px 비움(판 색), 1px 놋쇠 — **금박 두 줄** 느낌 |
| panel_corner_gold.png | 12×12 | — | 패널 모서리 장식(왼쪽 위 기준, 코드가 돌려서 네 모서리에 씀): 금박 L자 + 작은 마름모 장식, 금 그림자 |
| name_tag_9.png | 24×16 | 6 | 패널 이름표: 한지 판, 2px 놋쇠 테, 아래 2px 검은 그림자 줄 |
| card_frame_9.png | 32×40 | 8 | 병사 카드: 옻칠 어둠 판, **흰색~밝은 회색 2px 테**(코드가 등급 색으로 물들임), 위쪽 안에 3px 띠(역시 밝은 회색 → 등급 색), 아래 3px 검은 그림자 |
| card_yobyeon_9.png | 32×40 | 8 | 요변 카드: 위와 같은 모양이되 테가 금박 2px + 안쪽 1px 금 그림자(두 줄), 위 띠는 금빛 |
| card_pick_9.png | 32×40 | 8 | 고른 카드 표시(카드 위에 덧그림): 가운데 투명, 바깥 2px 흰 테(#f6f0e4) + 그 밖 2px #3a3346 |
| toggle_track_9.png | 32×20 | 7 | 켜기/끄기 판: 깊은 바탕 홈, 2px 짙은 갈색 테 |
| toggle_knob_9.png | 24×16 | 6 | 고른 쪽 손잡이: 청자 판, 위 2줄 밝은 청자, 아래 2줄 어두운 청자, 1px 검은 테 |
| stage_node.png | 40×40 | — | 스테이지 자리(깬 곳·열린 곳): 청자 메달 — 위왼쪽 밝은 점, 가장자리로 갈수록 어두운 청자(단계 3~4개), 2px 금박 고리, 1px 검은 테. 가운데에 숫자가 들어가니 무늬는 가장자리에만(빙렬 잔금 1~2줄) |
| stage_node_lock.png | 40×40 | — | 잠긴 자리: 금 간 어두운 흙 메달(#2a2228 / #4a4058), 가운데 작은 자물쇠 |
| stage_node_boss.png | 56×56 | — | 대장 자리: 붉은 옻칠 메달(#5a1a16 바탕, #a3302a 안쪽), 2px 금박 고리 + 도깨비 뿔 두 개가 위로 살짝 튀어나옴. 가운데는 비워 둔다(대장 그림이 들어감) |
| stage_node_ring.png | 48×48 | — | 다음에 갈 곳 표시 고리: 가운데 투명, 2px 한지 흰색 원 + 1px 검은 테 |

## 고쳐도 되는 범위
- 위 표의 새 파일 20개: assets/sprites/ui/btn_main_9.png, btn_main_down_9.png, btn_sub_9.png, btn_off_9.png, tab_on_9.png, tab_off_9.png, chip_slot_9.png, medal.png, panel_lacquer_9.png, panel_corner_gold.png, name_tag_9.png, card_frame_9.png, card_yobyeon_9.png, card_pick_9.png, toggle_track_9.png, toggle_knob_9.png, stage_node.png, stage_node_lock.png, stage_node_boss.png, stage_node_ring.png
- 그림 만드는 코드: tools/ui_art/make_ui_v2.* (새 파일 하나)
- 비교 시트: work/2026-12-02-UI다듬기/ui_v2_sheet.png (20개를 4배로 키워 어두운 바탕 #0d0a10 에 늘어놓은 것 + 9칸 그림은 가로로 길게 늘린 예시 하나씩)

이 목록에 없는 파일은 만들거나 고치지 않는다. **.import 파일은 만들지 않는다** (Godot 가 만든다).

## 보호 검사 결과 (Claude가 미리 확인함)
- `python3 scripts/protected.py assets/sprites/ui/button_9.png assets/sprites/ui/button_primary_9.png assets/sprites/ui/panel_9.png assets/sprites/ui/panel_corner.png assets/sprites/ui/card_9.png assets/sprites/ui/chip_9.png assets/sprites/ui/title_plate_9.png` → 걸린 파일 없음
- 이번 범위는 모두 **새 파일**이라 덮어쓰는 파일은 없다.
- 이 검사는 Claude가 했다. Codex는 다시 돌리지 않는다.

## 하면 안 되는 일
- 범위 밖 파일 수정·삭제 (기존 button_9 · panel_9 · card_9 · chip_9 등 포함 — 고치지 않는다)
- PROTECTED.txt 에 있는 파일 덮어쓰기
- 저장소의 Python 스크립트 실행 (검사·테스트는 Claude가 작업 후에 한다)
- art/references/, art/rubric.md, 검사 기준(test_map.json, art/loop_config.json) 수정
- 게임 코드(src/) 수정
- git commit / push
- 못 했는데 했다고 보고하기

## 끝나면 이 형식으로 보고
```
결과: 통과 | 실패 | 못 돌림   ← 셋 중 하나만
바뀐 파일:
- 경로 — 무엇을
직접 확인한 것:
- 예) 그림 크기·투명 배경·색 수를 눈으로 확인
만든 렌더/그림:
- work/2026-12-02-UI다듬기/ui_v2_sheet.png
못 한 것 / 걱정되는 것:
- …
```
- 통과: 목표대로 만들었다
- 실패: 만들었지만 목표에 못 미친다 (이유를 적는다)
- 못 돌림: 도구·권한·파일이 없어서 작업 자체를 하지 못했다 (무엇이 없었는지 적는다)
- 저장소의 Python 검사를 못 돌린 것만으로는 `못 돌림`이 아니다. 검사는 Claude가 한다.
