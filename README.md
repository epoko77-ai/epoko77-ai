# Seunghyun Lee (`epoko77-ai`)

[English](README.en.md) · [epoko77.com](https://epoko77.com) · [imnotai.kr](https://imnotai.kr)

쓰다가 불편했던 문제를 로컬 우선 오픈소스 도구와 AI 에이전트 스킬로 풉니다.
한글 글쓰기, 발표·웹 디자인, AI 코딩 에이전트(Claude Code · Codex · Gemini CLI · Antigravity), 공공 데이터까지 다룹니다.

---

## 대표 프로젝트

### [im-not-ai](https://github.com/epoko77-ai/im-not-ai) · [imnotai.kr](https://imnotai.kr)
AI가 쓴 한글에서 번역투, 기계적 병렬, 어색한 낱말을 걷어내고 자연스러운 한국어로 다듬는 에이전트 스킬입니다. Claude Code, Codex CLI, Gemini CLI, GitHub Copilot CLI와 Claude·ChatGPT 웹앱을 지원합니다.

### [design-diversity](https://github.com/epoko77-ai/design-diversity) · [카탈로그 보기](https://design-diversity.vercel.app)
AI에게 맡긴 발표자료와 웹사이트가 늘 비슷해지는 문제를 푸는 122종 디자인 팩 카탈로그입니다. 브라우저에서 바로 여는 움직이는 HTML 발표 32종, 편집 가능한 네이티브 `.pptx` 60종, 단일 HTML 웹 30종과 Claude Code용 `design-pick` 스킬을 담았습니다.

### [korean-bill-debate-mcp](https://github.com/epoko77-ai/korean-bill-debate-mcp) · [웹 워크스페이스](https://korean-bill-debate-mcp.vercel.app)
대한민국 국회 법안, 처리상태, 소위원회 회의록, 전문위원 검토보고서, 의원과 정부의 실제 발언을 질문 하나로 연결해 검증하는 MCP 서버이자 웹 입법조사 도구입니다.

---

## AI 코딩 에이전트 도구

Claude Code, Codex CLI, Gemini CLI, Antigravity를 매일 쓰면서 만든 진단·최적화·관리 도구들입니다. 대부분 외부 의존성과 LLM 호출 없이 로컬에서 바로 돌아갑니다.

| 프로젝트 | 설명 | 스택 |
|---|---|---|
| **[tokensave](https://github.com/epoko77-ai/tokensave)** | 멀티에이전트 Claude Code 하네스 토큰 비용 정적 감사 (10카테고리 × 31패턴) | Python · MIT |
| **[tokenhabit](https://github.com/epoko77-ai/tokenhabit)** | Claude Code 로그를 오프라인 스캔해 토큰을 태우는 습관 진단 ([PyPI](https://pypi.org/project/tokenhabit/)) | Python · MIT |
| **[ai-talk-behind](https://github.com/epoko77-ai/ai-talk-behind)** | 퇴근한 AI 에이전트들이 내 작업 세션을 뒷담화하는 100% 로컬 휴게실 게시판 | Node.js · MIT |
| **[context-hygiene](https://github.com/epoko77-ai/context-hygiene)** | Turn-1 프롬프트 캐시 낭비 진단, 안전 아카이브, 명령 한 줄 롤백 | Python · MIT |
| **[spec-hint](https://github.com/epoko77-ai/spec-hint)** | 매 답변 끝에 `모델 × 추론 강도`(+VETO) 1줄 추천을 붙이는 초경량 글로벌 룰·스킬 | Shell · Python · MIT |
| **[harness-diagnostic](https://github.com/epoko77-ai/harness-diagnostic)** | 멀티에이전트 하네스의 21가지 구조적 함정을 잡는 시스템 레벨 lint | Python · MIT |
| **[vibestrata](https://github.com/epoko77-ai/vibestrata)** | AI로 만든 여러 로컬 프로젝트의 진행·중단 상태를 한눈에 보는 대시보드 + 플러그인 | Python · JS · MIT |

---

## 공공·소버린 AI · 로컬 유틸리티

| 프로젝트 | 설명 | 비고 |
|---|---|---|
| **[sovereign-ai-tclass-2.0](https://github.com/epoko77-ai/sovereign-ai-tclass-2.0)** | AI 주권과 기술 자립성을 7단계로 판별하는 표준 프레임워크 ([평가기](https://github.com/epoko77-ai/sovereign-ai-evaluator)) | CC BY-SA 4.0 |
| **[pdf-patch](https://github.com/epoko77-ai/pdf-patch)** | 스캔·OCR·HWP 변환 PDF 신청서를 로컬에서 빈칸 작성·부분 정정하는 도구 | Python · JS · AGPL-3.0 |
| **[korean-sildetoimage](https://github.com/epoko77-ai/korean-sildetoimage)** | 슬라이드 한글 오타를 코드로 획 복구부터 처리해 디자인을 지키는 Codex 스킬 | Python · Swift |
| **[examguard](https://github.com/epoko77-ai/examguard)** | 수능·시험장 스마트안경 점검 웹 프로토타입 (BLE 단서·광학 판독·실물 도감) | [데모](https://epoko77-ai.github.io/examguard/) · TypeScript |
| **[tidy-undo](https://github.com/epoko77-ai/tidy-undo)** | Mac Downloads 폴더를 프로젝트 단위로 정리하고 논문 PDF 제목 복원 (삭제 없음 · 명령 한 줄 복구) | Python · MIT |
| **[ai-iq-test](https://github.com/epoko77-ai/ai-iq-test)** | 새 행렬추론 문제 168개로 AI 모델의 추론력을 측정하는 오픈소스 두뇌게임 | Python · MIT |
