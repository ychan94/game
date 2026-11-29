결과: 통과

바뀐 파일:
- assets/sprites/fx/cutin_guardian_dragon.png
- assets/sprites/fx/cutin_guardian_baekho.png
- assets/sprites/fx/cutin_guardian_jujak.png
- assets/sprites/fx/cutin_guardian_hyeonmu.png
- work/2026-12-01-모션외형/sheet-17.png
- work/2026-12-01-모션외형/handoff-17.report.md

직접 확인한 것:
| 파일 | 크기 | 실제 RGB 색 수 | 불투명하지 않은 픽셀 |
|---|---|---|---|
| cutin_guardian_dragon.png | 280×220 | 41 | 0 |
| cutin_guardian_baekho.png | 280×220 | 43 | 0 |
| cutin_guardian_jujak.png | 280×220 | 55 | 0 |
| cutin_guardian_hyeonmu.png | 280×220 | 42 | 0 |
- 기준 cutin_guardians.png는 560×220, 64색. 최종 4장은 이 기준 그림에서 읽은 64색 팔레트의 부분집합으로 저장했다.
- 4장 모두 RGB PNG이며 글자·로고·투명 부분 없음.
- 생성 원본 네 장 및 최종 sheet-17.png를 직접 열어 확인했다.
- sheet-17.png(600×814)는 청룡+백호, 주작+현무를 각각 280×220 원래 크기로 붙였으며, 세 번째 줄은 청룡+주작+현무 각각 x=47부터 186px를 중앙 크롭하여 558×220으로 붙였다. 크롭 안내는 미리보기 바깥 제목에만 표시했다.
- 중앙 크롭에서 청룡 머리와 몸통, 주작 머리와 가슴, 현무의 뱀 머리·등딱지·거북 머리가 남아 있음을 확인했다. 세 장 조합에서는 주작 날개 바깥과 청룡의 주변 물결 등 일부가 잘리는 의도된 구성이다.
- 백호는 흰 털/검은 줄무늬, 포효와 치켜든 앞발을 확인했다.
- 기준 그림과 기존 추적 파일의 변경 없음(git diff --name-only 결과 비어 있음).

그리는 데 쓴 방법:
- 내장 image_gen 사용. 각 신수마다 1회씩 총 4회 생성.
- 매 호출에 assets/sprites/fx/cutin_guardians.png를 그림체 기준으로, 해당 assets/sprites/unit/<신수>_s5.png를 외형 참고로 함께 전달했다. 스프라이트 자홍색은 유약 치환용이므로 실제 색으로 따르지 않도록 명시했다.
- 생성 후 PowerShell + .NET System.Drawing/C#을 메모리에서 실행하여 280×220 bicubic 축소 후 기준 그림의 64색 중 가중 RGB 거리가 가장 가까운 색으로 매핑했다. 디더링 없이 RGB 불투명 PNG로 저장했다.
- 저장소 Python 스크립트 실행, 게임 코드 수정, 커밋·푸시 없음.

못 한 것 / 걱정되는 것:
- 게임을 실행한 렌더·스크린샷, 저장소 검사 스크립트는 실행하지 않았다. 실제 게임의 합성·등장 타이밍 확인은 Claude 후속 확인 대상이다.
- 기준의 먹선·색감·해칭을 참조했지만 그림체가 '똑같다'는 미술 승인을 대신하지 않는다. 검사는 통과, 재미·미술 판단은 사용자 몫.
- NOTES.md는 최신 지시서의 허용 범위 밖이므로 수정하지 않고 시작 상태와 작업 메모를 이 보고서에 기록했다.

작업 메모:
- 지시서 날짜: 2026-12-01 / 실행 환경 날짜: 2026-11-29.
- 사용자 지시 원문: "이 목록에 없는 파일은 만들거나 고치지 않는다."
  → 지정된 6개 결과 파일만 저장. 생성 도구 자체의 원본은 기본 저장 위치에 남김.
- 사용자 목표 원문: "사람 컷신이 들어가니까 더 좋네. 나머지 합동 공격도 이런 디자인으로 해주고, 병사들마다 합동공격 디자인이나 병사 조합도 다르니까, 거기에 맞춰서 정해진 유닛들이 나타나도록 컷신을 수정해줘."

작업 시작 때 git -c core.quotePath=false status --porcelain:
```text
?? work/2026-12-01-모션외형/preview-16b/sources/
```
위 기존 미추적 디렉터리는 건드리지 않았다.

생성 원본 경로:
- dragon: C:\Users\pc\.codex\generated_images\01a22773-c39d-7371-b665-17981f648546\exec-22f0a83a-a694-487e-9812-c8126efaf9cb.png
- baekho: C:\Users\pc\.codex\generated_images\01a22773-c39d-7371-b665-17981f648546\exec-8610c68d-12b5-411a-adc7-64af00826df6.png
- jujak: C:\Users\pc\.codex\generated_images\01a22773-c39d-7371-b665-17981f648546\exec-b1b662ef-a54b-4ae4-81d4-9b0866f76fe2.png
- hyeonmu: C:\Users\pc\.codex\generated_images\01a22773-c39d-7371-b665-17981f648546\exec-b8d6f4b5-656f-4dbd-ad3a-ba99973c2310.png

최종 프롬프트 세트(실제 전송문은 공통문 + 해당 Subject):
```text
Use case: stylized-concept. Create ONE standalone full-bleed beast cut-in illustration for the game KILNBORN, landscape aspect ratio 280:220. The first reference cutin_guardians.png is the EXACT art direction: match its Japanese/Korean woodblock comic ink drawing, thick dark outlines with fine angular hatching, muted paper-ivory highlights, rough flat ink shapes, dark navy charcoal negative space, restrained palette, crisply drawn scales/fur/feathers. Match the same artist and line-weight after reduction to 280x220. The second reference is unit identity/anatomy only; ignore magenta sprite recolor keys. Do NOT draw cute chibi toys or copy sprite pixel art. Single animal guardian only, no humans, no other guardians. Composition: fill height with a dynamic vertically compact centered beast, keep face and core torso within the central 66 percent of width (x=47..233 at final 280px), head near upper center, torso stacked below; outer sixths only small flowing atmospheric accents, no big edge-cropped objects. All action focus and highlights central. Dark navy atmosphere continues all the way to all four edges, NO frame, NO border, NO lettering, NO logo, NO transparency. Limited flat tones suitable for maximum 64-color quantization, NO gradients, NO photographic or 3D shading, NO smooth digital airbrush.
```

dragon:
```text
Subject: Azure dragon — blue teal scales, long whiskers, branching deer antlers, clawed forelegs; surges forward toward viewer in a compact vertical S coil, elegant long serpentine torso, central snarling head with open mouth. Swirling stylized cream cloud curls and teal waves wrap the body, deep navy outer edges. Use muted blue-green/teal, ivory and charcoal from the dragon in reference, no red explosion.
```

baekho:
```text
Subject: White tiger — ivory white fur with bold black stripes, roaring open mouth, upper central head and broad muscular shoulders, one raised forepaw reaching toward viewer, visible sharp claws. Dynamic compact upright pounce with body below head. Stylized ivory and slate wind curls around the tiger on dark navy; small inward gusts, no giant side explosion. Match ivory and warm grey tiger of reference.
```

jujak:
```text
Subject: Vermilion phoenix — vivid vermilion red firebird with long crest, beaked bird head and central narrow upright body, both wings spread and angled UP within the full canvas rather than horizontally off frame, long layered flame-like tail feather ribbons below. Keep bird head and chest central even when sides are cropped. Scarlet vermilion, burnt orange, small cream highlights, black ink outlines like lower-left phoenix of reference. Dark navy background with flame curls focused around central tail, no other animals.
```

hyeonmu:
```text
Subject: Black tortoise and its entwined snake together constitute ONE guardian: large domed dark green-grey tortoise shell with clear geometric scutes and pale angular maze motifs, tortoise head near lower center facing forward, stout legs. One long olive-grey snake wraps around shell, lifts its neck vertically above center and opens its jaws, with eye and fangs distinct; snake head in upper central region and shell centrally below, two heads clearly readable. Deep navy background, muted olive/grey, ivory accents, teal water curls and low rocks. Match bottom-right tortoise-snake in reference; no dragon horns, no tiger, no phoenix.
```


