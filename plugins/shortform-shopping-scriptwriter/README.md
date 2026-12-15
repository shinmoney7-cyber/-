# shortform-shopping-scriptwriter

상품 정보나 레퍼런스 영상 내용을 입력받아 아래 3가지 숏폼 커머스 결과물을 한 번에 생성하는 Claude Code 플러그인입니다.

- **유튜브 쇼츠 · 썰쇼핑형:** 입소문·비하인드 스토리 형식의 내레이션 대본 + 상·하단 제목 2줄
- **인스타그램 릴스 · 인스타 쇼핑형:** 1인칭 실사용자 추천 대본 + 댓글 키워드 CTA
- **인스타그램 캐러셀 · 카드뉴스형:** 5~6장 슬라이드 카피

각 대본은 촬영 참고용 `[화면 연출 팁]`과 TTS 복사용 순수 텍스트를 함께 제공합니다.

## 구조

```
shortform-shopping-scriptwriter/
├── .claude-plugin/
│   └── plugin.json
├── skills/
│   └── shortform-shopping-scriptwriter/
│       └── SKILL.md
└── README.md
```

## 사용 방법

Claude Code에서 플러그인 디렉터리를 지정해 실행합니다.

```bash
claude --plugin-dir /home/user/-/plugins/shortform-shopping-scriptwriter
```

이후 상품명, 스펙, 또는 레퍼런스 영상 스크립트를 입력하면 스킬이 자동으로 호출됩니다.

예시 요청:
- "이 상품으로 쇼츠 썰쇼핑 대본이랑 릴스 대본 만들어 줘: 무선 청소기, 흡입력 25kPa"
- "이 영상 스크립트 기반으로 카드뉴스 구성해 줘: (스크립트 붙여넣기)"
