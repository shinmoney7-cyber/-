#!/usr/bin/env bash
# SessionStart hook: 이전 세션이 남긴 brief.md(인수인계 문서)를 새 세션 컨텍스트에 주입한다.
# brief.md가 없으면 아무것도 하지 않는다.
set -u

ROOT="${CLAUDE_PROJECT_DIR:-$(pwd)}"
BRIEF="$ROOT/brief.md"

[ -f "$BRIEF" ] || exit 0
command -v jq >/dev/null 2>&1 || exit 0

jq -Rs '{
  hookSpecificOutput: {
    hookEventName: "SessionStart",
    additionalContext: ("## 이전 세션 인수인계 (brief.md)\n아래 문서를 읽고 \"다음 할 일\"부터 이어서 진행하라. 작업 전 문서가 오래됐는지 확인하라.\n\n" + .)
  }
}' "$BRIEF"
