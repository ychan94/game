결과: 통과

판정 범위: 요청한 25개 PNG 제작 및 파일 규격 확인. 실제 GIF 연속 재생과 게임 렌더 확인은 아래 미확인 항목 참조.

바뀐 파일:
- `assets/sprites/fx/combo_tide.png` — 해일 진격, 128×128 12칸, 1536×128.
- `assets/sprites/fx/cutin_tide.png` — 해일 진격 병사 구성 컷신, 560×220, 글자 없음.
- `assets/sprites/fx/combo_blaze.png` — 화염 폭풍, 128×128 12칸, 1536×128.
- `assets/sprites/fx/cutin_blaze.png` — 화염 폭풍 병사 구성 컷신, 560×220, 글자 없음.
- `assets/sprites/fx/combo_quake.png` — 대지 가르기, 128×128 12칸, 1536×128.
- `assets/sprites/fx/cutin_quake.png` — 대지 가르기 병사 구성 컷신, 560×220, 글자 없음.
- `assets/sprites/fx/combo_march.png` — 진군의 함성, 128×128 12칸, 1536×128.
- `assets/sprites/fx/cutin_march.png` — 진군의 함성 병사 구성 컷신, 560×220, 글자 없음.
- `assets/sprites/fx/combo_fortress.png` — 철벽진, 128×128 12칸, 1536×128.
- `assets/sprites/fx/cutin_fortress.png` — 철벽진 병사 구성 컷신, 560×220, 글자 없음.
- `assets/sprites/fx/combo_rite.png` — 큰 굿판, 128×128 12칸, 1536×128.
- `assets/sprites/fx/cutin_rite.png` — 큰 굿판 병사 구성 컷신, 560×220, 글자 없음.
- `assets/sprites/fx/combo_volley.png` — 명궁 일제 사격, 128×128 12칸, 1536×128.
- `assets/sprites/fx/cutin_volley.png` — 명궁 일제 사격 병사 구성 컷신, 560×220, 글자 없음.
- `assets/sprites/fx/combo_guardians.png` — 사신 강림, 128×128 12칸, 1536×128.
- `assets/sprites/fx/cutin_guardians.png` — 사신 강림 병사 구성 컷신, 560×220, 글자 없음.
- `assets/sprites/fx/hit_blade.png` — 칼·창·도끼 피격, 64×64 6칸, 384×64.
- `assets/sprites/fx/hit_arrow.png` — 화살·돌 피격, 64×64 6칸, 384×64.
- `assets/sprites/fx/hit_blunt.png` — 방패·몸통 피격, 64×64 6칸, 384×64.
- `assets/sprites/fx/hit_fire.png` — 불 피격, 64×64 6칸, 384×64.
- `assets/sprites/fx/hit_water.png` — 물 피격, 64×64 6칸, 384×64.
- `assets/sprites/fx/hit_earth.png` — 땅 피격, 64×64 6칸, 384×64.
- `assets/sprites/fx/star_aura_3.png` — ★3 반복 기운, 96×96 8칸, 768×96.
- `assets/sprites/fx/star_aura_4.png` — ★4 반복 기운, 96×96 8칸, 768×96.
- `assets/sprites/fx/star_aura_5.png` — ★5 반복 기운, 96×96 8칸, 768×96.
- `work/2026-12-01-모션외형/sheet-16.png` — 25장 비교 시트.
- `work/2026-12-01-모션외형/preview-16/` — GIF 17개, 갤러리 index.html, 전체 프레임, 생성 원본, 프롬프트, 후처리 C# 및 재현용 PowerShell, 검사 결과, 시작·종료 Git 상태.
- `work/2026-12-01-모션외형/handoff-16.report.md` — 이 보고서.

직접 확인한 것:
- 비교 시트, PNG 전체 프레임, GIF를 디코딩한 전체 프레임을 이미지로 열어 확인.
- 합동 8종은 파도 / 불기둥 / 바위 가시 / 깃발과 원형 충격파 / 육각 돔 / 오색 천과 등불 / 화살비와 물보라 / 네 신수와 폭발로 구분.
- 컷신의 병사 구성은 COMBOS와 대조. 사신 강림은 네 신수를 모두 표현.
- 25개 모두 지정 크기와 칸 수 일치. FX 17개는 투명 바탕 및 0/255 알파만 사용; 투명 픽셀 RGB도 0. 컷신은 handoff-09 형식의 불투명 직사각형 일러스트.
- FX는 투명색 포함 6~24색, 컷신은 각 64색(handoff-09 기준). 칸 가장자리 최소 3px 여백.
- 합동 12칸은 1~3칸 모으기, 4~8칸 중 최대 면적, 9~12칸 소멸. 피격 6칸은 첫 두 칸 이내 최대 면적, 마지막 칸 완전 소멸. 마지막 빈 칸도 프레임 수에 포함.
- 별 기운의 발밑 기준점은 약 (48,69~70). ★3 얇은 한 겹 / ★4 두 겹과 상승 입자 / ★5 금빛 문양과 기둥. ★3·★4에는 금빛 없음.
- GIF 17개 총 156프레임을 System.Drawing으로 다시 디코딩해 PNG 픽셀과 비교: 프레임 수 일치, 픽셀 불일치 0. 연속 재생을 직접 보았다는 뜻은 아님. 보행 동작은 이번 작업 대상 아님.
- 상세 수치: [verification.json](preview-16/verification.json), [asset-checks.json](preview-16/asset-checks.json).
- 시작과 종료의 기존 추적 파일 Git 상태 동일. 이번 작업은 허용된 새 자산·미리보기·보고서에 한정. 보호 파일, 기존 FX 및 게임 코드는 편집하지 않음.

그리는 데 쓴 방법:
- image_gen 이미지 생성 → 생성 원본을 preview-16/sources에 보관 → C# System.Drawing으로 각 칸 분리, 최근접 축소, 중심·발 위치 정렬, 알파 정리, 팔레트 제한, 1픽셀 잡티 제거 → 가로 시트·GIF·비교 시트 출력.
- 이미지 생성에서 도자기 병사·한국 신수·청자/진사/흙빛 소재를 지시하고 기존 참고 그림 및 컷신 형식을 반영.
- 철벽진은 병사 실루엣이 섞인 초안을 다시 생성해 돔 효과로 교체.
- 일제 사격은 화살대가 사라지던 초안을 다시 생성. 두 번째 생성본의 굵은 화살과 첫 생성본의 하단 물보라를 합성해 식별성을 보정.
- 최종 생성 출처는 generation-manifest-final.json, 최종 프롬프트는 prompts-final.json. 일제 사격 물보라 원본은 sources/combo_volley-splash-original.png.
- Art16.cs가 실제 후처리 구현. build.ps1은 재현용 순서를 보관한 파일이며 실행 정책으로 직접 실행은 막혔음. 같은 C# 메서드를 PowerShell 명령으로 호출해 제작함.
- 저장소 Python 스크립트 실행, git commit/push 없음.

못 한 것 / 걱정되는 것:
- 컴퓨터/브라우저 도구의 Node 런타임 시작 실패(os error 3)로 GIF 연속 재생을 직접 보지 못함. GIF 디코딩 검증과 프레임 이미지 확인으로 파일 내용은 확인했지만, 움직임의 속도감·반복 경계의 자연스러움은 미확인.
- Godot 실제 화면의 가산 혼합, 병사 뒤 배치, 컷신 확대, 화면 흔들림·번쩍임·느려짐·소리는 미확인. 이 부분은 게임 코드 담당 Claude의 게임 렌더 확인이 필요.
- GIF는 어두운 배경에 일반 합성한 미리보기. 실게임의 가산 혼합에서는 밝기와 색이 달라질 수 있음.
- 저장소 공식 check_sprites.py 및 게임 테스트는 역할 규칙에 따라 실행하지 않음. 이번 C# 파일 규격 검증이 공식 검사나 사용자 미술 승인을 대신하지 않음.
- 검사는 통과, 재미·미술 판단은 사용자 몫.

작업 메모 (지시서 날짜 2026-12-01):
- 최신 지시서의 파일 허용 목록에 NOTES.md가 없어, 이번 기록은 허용된 보고서와 preview-16 안에 남김.
- 시작 시 git status --porcelain 출력: [initial-status.txt](preview-16/initial-status.txt). 종료: [final-status.txt](preview-16/final-status.txt). 차이: [status-delta.json](preview-16/status-delta.json).
- 2026-12-01 "합동 공격을 보니까 전부다 똑같은 모습으로 공격하더라. 너무 이상해. 스킬 이펙트나 모션이 완전 새롭고 진짜 궁극기 쓰는 듯한 쾌감이 들어야 한다고."
  → 합동 기술별로 서로 다른 주 실루엣과 컷신 구성.
- 2026-12-01 "병사들의 스킬이 한 눈에 안 들어오는 것 같아. 스킬이 더 확실하게 화려하게 잘 보이도록 수정해줘. 별 등급에 따라서 외형 뿐만 아니라 스킬도 다르니까 그에 맞춰서 스킬이 더 강해진 느낌이 들도록 이펙트를 전체 수정해줘. 잘 디자인하고 좋은 에셋으로 만들어줘."
  → 이번 지시서 범위의 합동 8종, 컷신 8장, 별 기운 3종 제작.
- 2026-12-01 "도깨비가 공격맞으면 맞는 이펙트도 없이 그냥 없어지는데, 맞은 효과 이펙트가 보이도록 수정해줘."
  → 공격 유형별 피격 6종 제작. 사망 직전 표시 타이밍은 게임 코드 담당 확인 대상.

