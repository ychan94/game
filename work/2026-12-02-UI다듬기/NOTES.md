# UI 다듬기 (Codex + 아티팩트 시안)

작업 시작 git status --porcelain:
```

```

- 2026-12-02 "Codex랑 Claude 아티팩트를 활용해서 지금 UI 중에서 미흡하고 너무 기본적인 느낌만 내는 부분은 새롭게 세련되게 다듬으면 좋겠어."
  → 시안 아티팩트: https://claude.ai/artifact/CzcRhrv2uF6FfGE1CdtaDB (부품 지금 vs 다듬은 방향 · 로비 시안 · 스테이지 지도 시안)
  방향: 옻칠 나무판 + 금박 + 한지 + 청자. 주 버튼 붉은 옻칠+금테, 보조 버튼 어두운 나무, 탭 한지, 칩 둥근 받침, 패널 금박 두 줄+모서리+한지 이름표, 카드 등급 윗줄·요변 금테·고른 흰 테, 켜기/끄기 판, 스테이지 청자 메달
- 2026-12-02 "이대로 가고 코드로 직접 그리기로 해줘."
  → 그리는 방법: 코드로 직접 그린다. 지시서 handoff-01.md (새 파일만, 기존 그림 덮어쓰기 없음)
- 2026-12-02 "UI 그림 올렸어. 확인해줘." (사용자 커밋 315a986 "Codex UI 그림 v2", 보고 handoff-01.report.md = 결과: 통과)
  Claude 확인: 바뀐 파일은 범위 안(새 그림 20 + tools/ui_art/make_ui_v2.cjs + 보고·시트)만. 보호 검사 표시는 사용자가 직접 커밋해서 생긴 것 — 새 그림은 읽어 쓰기만 하고 고치지 않음.
  20장 모두 반투명 0, 색 2~7개, 크기 지시서대로. 비교 시트 직접 봄.
  → 연결: proto_base button()(주 btn_main_9/누름 btn_main_down_9, 보조 btn_sub_9, 못 누름 btn_off_9), panel()(panel_lacquer_9 + panel_corner_gold + name_tag_9), chip()(chip_slot_9), 새 tab()·segmented()·medal()
     kiln_scene: 위 칩 받침, 도감 탭·스테이지 챕터 탭(tab), 환경설정(segmented), 병사 카드(card_frame_9 등급색 · 요변 card_yobyeon_9 바탕 · 고른 card_pick_9), 메뉴 칸(btn_sub_9/btn_off_9), 스테이지 메달(stage_node/_lock/_boss/_ring)
  · 처음 연결 때 요변 금테 그림이 병사 위에 그려져 병사가 가려짐 → 카드 바탕으로 먼저 그리게 고침
  · 그림이 없으면 예전 모양으로 그려지게 둠 (높이 18 미만 작은 버튼은 예전 그림)
