# B 후보 복원 후속 작업

- 작업일: 2026-11-29 (환경 날짜), 원 지시서: 2026-12-01 handoff-14
- 사용자: "B candidates (Recommended)"
  → A 25장을 candidate-<병사>_s<별>.gif의 B 25장으로 대체. 색·모양 수정 없음.
- 사용자: "반투명 점 0 / 투명 배경이 제대로 빠졌는지 (GIF 투명색이 검정이나 흰색으로 남지 않았는지) / 12칸·768×64·발 아래 4px / 칸마다 줄인 그림을 다시 4배로 키우면 GIF와 똑같은지"
  → GIF 투명 인덱스 직접 해독, PNG 알파 0 보존, 전 픽셀 역확대 비교.
- 최신 허용 범위에 맞춰 기존 작업 폴더 NOTES.md는 수정하지 않고 preview-14/NOTES.md에 기록.
- 새 그림 생성·색 보정 없음. 저장소 Python·git commit/push 없음.

## 작업 시작 git status --porcelain

```text
 M project.godot
 M reports/boss/history.csv
 M work/2026-12-01-모션외형/NOTES.md
?? assets/sprites/unit/
?? work/2026-11-28-로고/render-project/
?? work/2026-11-28-로고/runtime-user/
?? work/2026-11-28-표지/render-project/
?? work/2026-11-30-UI그림/final-run2-backup/
?? work/2026-12-01-모션외형/handoff-13.log
?? work/2026-12-01-모션외형/handoff-14.log
?? work/2026-12-01-모션외형/handoff-14.report.md
?? work/2026-12-01-모션외형/handoff-14c.log
?? work/2026-12-01-모션외형/preview-12/
?? work/2026-12-01-모션외형/preview-13/
?? work/2026-12-01-모션외형/preview-14/
?? work/2026-12-01-모션외형/sheet-14.png
```

## 종료 확인

- B 후보 GIF 25개의 시작/종료 SHA-256 일치.
- AGENTS.md, PROTECTED.txt, project.godot, reports/boss/history.csv, 기존 작업 NOTES.md, sheet-spec.md, handoff-14.md의 시작/종료 SHA-256 일치.
- 복원 25/25장 픽셀 일치·투명도·색·크기 검사 통과. 화차 병사 발 아래 5~6px로 4px 조건 미달: 최종 결과 실패. 원본 B 그대로 유지.
