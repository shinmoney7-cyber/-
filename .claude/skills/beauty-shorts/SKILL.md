---
name: beauty-shorts
description: 뷰티 제품 하나로 9:16 숏폼(쇼츠·릴스·틱톡) 광고 대본·스토리보드·모델 사진 장면·영상을 만들고, 뷰티쇼츠 대본 스튜디오(docs/beauty-shorts/studio.html)·모바일 앱·납품 대본(Word·PDF)에 새 안(버전)으로 넣는다. "뷰티쇼츠", "쇼츠 대본", "OO안 만들어줘", "전후 영상", "몇 초 몇 컷으로", "모델이 제품 홍보", "장면 추가", "스토리보드" 요청에 사용.
---

# 뷰티쇼츠 제작 → 스튜디오·앱·납품 반영

모든 설명·결과·대본은 한국어로 쓴다. 작업 폴더는 `docs/beauty-shorts/`.

## 1. 대본 짜기 (전문가 기법)

한 안 = 제품 1개 × 길이 1개. 기본은 **25초 · 19컷**(1~2초 점프컷, 같은 구도 2초 초과 금지). 시간은 정수 초, 장면마다 최소 1초.

흐름: 주의(0~2초) → 흥미 → 욕망 → 행동(링크). 아래 기법을 제품에 맞게 섞는다.

| 구간 | 기법 |
|---|---|
| 주의 | 결과 먼저 보여주기(완성 얼굴로 시작) · 같은 포즈의 '전' 컷으로 매치컷 · 첫 프레임부터 제품/얼굴이 화면 중앙 · 0.3초 줌 펀치인 |
| 흥미 | 렌즈 앞 POV로 제품 내밀기 · 랙포커스 · 매크로 360° 회전 · 손등 발색·문지르기(실촬영) · ASMR 근접 소리 |
| 욕망 | 번호 자막 ①②③ 단계 튜토리얼 · 스피드 램프 + 비트 드롭 · 반반 화면 전후 비교(슬라이더 와이프) · 고개 좌우로 옆선 · 렌즈로 다가오며 윙크 · 시간 경과 체크(실제 테스트가 있을 때만) |
| 행동 | 제품을 볼 옆에 들기 · 제품 단독 컷 · 손가락으로 프로필 링크 가리키기(하단 20% 비움) · 루프 엔딩(마지막 프레임이 1번과 이어짐) |

**모든 컷에 모델의 표정과 동작을 넣는다(정지 컷 없음).** `emo` 칸에 "표정 → 변화 + 몸 동작"으로 쓴다. 예: "고개 돌리며 눈 크게 뜸 → 한쪽 눈썹 올리며 자신만만한 미소". 손·제품만 나오는 컷은 "(손 연기) …"로 쓴다.

'최고의 제품'은 말이 아니라 표정·연출로 보여준다. 다음을 지킨다.
- "최고·1위·유일·완벽·100%·절대 안 번짐" 같은 단정·최상급, 치료·미백·주름 같은 효능 표현은 근거 자료 없이 쓰지 않는다(스튜디오의 RISKY 목록이 자막을 검수함).
- 전후 컷은 같은 위치·조명·각도·보정으로 찍는다. 발색·지속·흡수는 실제 촬영 결과만 쓴다(`[실촬영]` 표시).
- 화면에는 오른쪽 위 작은 "광고" 표기만 넣는다. "AI 가상 모델" 같은 문구는 화면에 넣지 않고 설명란·플랫폼 라벨로 안내한다.
- 실존 인물(연예인·광고 모델) 얼굴을 따라 만들지 않는다. 모델은 사용자가 만든 AI 모델 사진만 쓴다.

## 2. 스튜디오에 새 안 넣기

`studio.html`의 `const VERSIONS = {` 안에 키(알파벳 한 글자, 기존과 겹치지 않게)로 추가한다.

```js
I: {
  name: "아이라이너 전→후 25초 19컷", note: "흐름 요약 + 쓴 기법",
  product: { name: "[제품명]", color: "#5a3a2e", shape: "pencil" }, // shape 없으면 세럼병 그림, src 있으면 제품 사진
  scenes: [ { t: "0:00–0:01", stage: "주의", kind: "glow", shot: "...", say: "...", sub: "자막(한 줄 14자 기준)", cam: "...", fx: "...", emo: "..." }, ... ]
}
```

- `stage`: 주의·흥미·욕망·행동. `kind`(그림·사진 규칙): face·glow·day1·day7·hold·cta·eye·lip은 **얼굴 장면**(기본 얼굴 사진이 들어감), product·label·open·drop·swatch·hand는 제품·손 클로즈업(일러스트 유지).
- 제품 실사가 있으면 `photos/products/`에 넣고 `product.src`로 연결(기존 L안 참고).
- 장면별 모델 사진: `build_mobile.py`의 `SCENE_PHOTOS`에 `"I-0": "ref_….webp"`(0부터 세는 장면 번호). 사진은 `photos/reference/`, 모델 목록은 `MODELS`. 전·후 사진은 같은 구도 짝으로 쓴다. 장면 번호를 셀 때 실제 `scenes` 배열 순서와 꼭 대조한다.
- 버전 목록 갱신: `build_examples.js`의 버전 배열과 마지막 로그, `build_docx.js`·`build_print.py`의 `([A-F…])안` 정규식에 새 키를 넣는다.
- 납품 대본 `shinjh-serum-01_납품대본.md`에 `## N. X안 — 제목 (길이)` 장을 추가한다(장면표, 촬영 기법표, 표정·동작표, 쓴 기법, 표현 주의). 개요의 "총 N편"도 고친다.

## 3. 앱 기능 (이미 들어 있음 — 깨지지 않게 유지)

- 그리기·길이·편집 코드는 `/* ---------- drawing ---------- */` ~ `/* ---------- UI ---------- */` 사이에 있고 `build_mobile.py`가 모바일로 복사한다. 공용 기능은 반드시 이 구간에 넣는다.
- **기본 얼굴**: 사진을 따로 안 넣은 얼굴 장면은 `PHOTOS["face-"+버전]` 또는 `PHOTOS.face`. `PHOTOS[key] === false`는 일러스트로 직접 고른 장면. 모바일 기본값은 `FACE_DEFAULT`(버전에서 가장 많이 쓴 모델, build_mobile.py가 계산).
- **장면 편집**: 추가(`SCENE_TEMPLATES` 12종)·앞뒤 이동·±1초·복제·삭제·문구 직접 수정·원래대로. localStorage `bs-edit`에 저장. 새 장면 키는 `n…` 문자열.
- **길이 버튼**: 5·10·15·30·45·60·65초(`setLength`, 짧으면 후킹+핵심+링크만 남김).
- **크기**: 출력은 항상 9:16 · 1080×1920. "폰 화면으로 보기"(`openPhone`)로 꽉 찬 화면·자동 재생.

## 4. 빌드·확인·게시

```bash
cd docs/beauty-shorts
python3 build_mobile.py                      # mobile.html (모델 사진 내장)
NODE_PATH=$(npm root -g) node build_examples.js   # examples/ 스토리보드·장면 이미지 (구글 폰트는 HTTPS_PROXY로)
NODE_PATH=$(npm root -g) node build_docx.js       # 납품 대본 Word
python3 build_print.py --fonts <폰트폴더>          # 납품 대본 PDF
```

- PDF 폰트(bhs.ttf, noto400.ttf, noto700.ttf)는 스크래치 폴더에 받는다: `curl -A Wget/1.0 "https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Noto+Sans+KR:wght@400;700"`에서 나온 gstatic .ttf 주소.
- Playwright로 studio.html·mobile.html을 열어 새 안의 장면 수와 `pageerror`가 없는지 확인하고, `examples/storyboard_X_photo.jpg`를 직접 보고 사진이 맞는 장면에 들어갔는지 본다.
- 커밋·푸시 후 아티팩트 재게시: 스튜디오 https://claude.ai/artifact/6Pqewh97guG4r3j2S1wsST, 모바일 https://claude.ai/artifact/R4MCQwkzT2d3HPuAJfP7bw (같은 파일 경로 + `url`).
- 강의 PDF 등 `materials/`는 커밋하지 않는다(.gitignore).

## 5. 영상·이미지 생성 (크레딧)

- 모델이 움직이는 컷은 사진→영상 생성(아보카도 등)으로 만든다. 생성 전 반드시 예상 크레딧과 잔액을 알려주고 동의를 받은 뒤 다음 턴에 제출한다.
- 업로드가 막히면 공개 URL(예: Higgsfield 업로드 cloudfront 주소)을 참조 이미지로 쓴다.
- 컷 영상이 모이면 `build_clip.py <설정.json>`으로 이어 붙이고 자막·"광고" 표기를 넣어 1080×1920으로 만든다.
