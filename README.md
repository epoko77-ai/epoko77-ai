<p align="right">
  <sub><b>한국어</b> · <a href="README.en.md">English</a> · <a href="https://epoko77.com">epoko77.com</a> · <a href="https://imnotai.kr">imnotai.kr</a> · <a href="https://design-diversity.vercel.app">design-diversity</a></sub>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-ko-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-ko-light.png">
    <img alt="Seunghyun Lee (epoko77-ai) — AI 시대의 실무 마찰을 작고 단단한 오픈소스로 풉니다." src="assets/hero-ko-light.png" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/stats-light.svg">
    <img alt="epoko77-ai GitHub live telemetry" src="assets/stats-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/epoko77-ai/im-not-ai"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-writing-ko-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/card-writing-ko-light.png"><img alt="im-not-ai — 한글 AI 티 제거기" src="assets/card-writing-ko-light.png" width="49%"></picture></a>
  <a href="https://github.com/epoko77-ai/design-diversity"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-design-ko-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/card-design-ko-light.png"><img alt="design-diversity — 122종 디자인 팩 카탈로그" src="assets/card-design-ko-light.png" width="49%"></picture></a>
</p>

<p align="center">
  <a href="#tool-map"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-agents-ko-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/card-agents-ko-light.png"><img alt="AI 코딩 에이전트 툴체인 7종" src="assets/card-agents-ko-light.png" width="49%"></picture></a>
  <a href="https://github.com/epoko77-ai/korean-bill-debate-mcp"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-public-ko-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/card-public-ko-light.png"><img alt="공공 기록 · 소버린 AI · 행정 도구" src="assets/card-public-ko-light.png" width="49%"></picture></a>
</p>

<a name="tool-map"></a>

## 지금 겪는 문제 → 바로 쓸 도구

| 상황 | 도구 | 핵심 기능 |
|---|---|---|
| AI가 쓴 한글이 번역투·기계적이다 | **[im-not-ai](https://github.com/epoko77-ai/im-not-ai)** · [웹](https://imnotai.kr) | 86개 패턴과 어휘 레이어로 자연스러운 한국어로 윤문 |
| AI가 만든 PPT·웹이 다 비슷하다 | **[design-diversity](https://github.com/epoko77-ai/design-diversity)** · [카탈로그](https://design-diversity.vercel.app) | HTML 발표 32 · 네이티브 `.pptx` 60 · 웹 30 디자인 팩 |
| Claude Code 토큰이 왜 빨리 닳는지 모르겠다 | **[tokenhabit](https://github.com/epoko77-ai/tokenhabit)** → **[context-hygiene](https://github.com/epoko77-ai/context-hygiene)** | 로그 습관 진단 후 Turn-1 캐시 낭비 정리·명령 한 줄 롤백 |
| 멀티에이전트 설정의 토큰 낭비·구조 함정 점검 | **[tokensave](https://github.com/epoko77-ai/tokensave)** · **[harness-diagnostic](https://github.com/epoko77-ai/harness-diagnostic)** | 31개 비용 패턴·21개 구조 함정 정적 감사 (LLM 호출 0회) |
| 작업마다 모델·추론 강도를 뭘로 고를지 헷갈린다 | **[spec-hint](https://github.com/epoko77-ai/spec-hint)** | 매 답변 끝에 `모델 × 추론 강도`(+VETO) 1줄 추천 |
| 내 프롬프트 습관과 AI 프로젝트 현황을 돌아보고 싶다 | **[ai-talk-behind](https://github.com/epoko77-ai/ai-talk-behind)** · **[vibestrata](https://github.com/epoko77-ai/vibestrata)** | 로컬 AI 뒷담화 휴게실 게시판 · 로컬 프로젝트 대시보드 |
| 국회 법안·회의록·의원 발언을 공식 기록으로 검증 | **[korean-bill-debate-mcp](https://github.com/epoko77-ai/korean-bill-debate-mcp)** · [웹](https://korean-bill-debate-mcp.vercel.app) | 제1~22대 국회 법안·소위 회의록·검토보고서 연결 MCP |
| 스캔·HWP 변환 PDF 신청서를 인쇄 없이 고치고 싶다 | **[pdf-patch](https://github.com/epoko77-ai/pdf-patch)** | 한글·스캔 행정서식 PDF 로컬 빈칸 작성·부분 정정 |

---

<details>
<summary><b>전체 17개 공개 오픈소스 프로젝트 목록 펼치기</b></summary>

<br/>

| 트랙 | 프로젝트 | 설명 | 스택 · 비고 |
|---|---|---|---|
| **AI Craft** | **[im-not-ai](https://github.com/epoko77-ai/im-not-ai)** | 한글 AI 티 제거 에이전트 스킬 (Claude · Codex · Gemini · Copilot · 웹앱) | Python · MIT · [imnotai.kr](https://imnotai.kr) |
| **AI Craft** | **[design-diversity](https://github.com/epoko77-ai/design-diversity)** | HTML 발표 32 + 네이티브 `.pptx` 60 + 웹 30 디자인 팩 122종 & `design-pick` 스킬 | HTML · Python · [카탈로그](https://design-diversity.vercel.app) |
| **AI Craft** | **[korean-sildetoimage](https://github.com/epoko77-ai/korean-sildetoimage)** | 슬라이드 한글 오타를 코드로 획 복구부터 처리해 디자인을 지키는 Codex 스킬 | Python · Swift |
| **Agent Ops** | **[tokensave](https://github.com/epoko77-ai/tokensave)** | 멀티에이전트 Claude Code 하네스 토큰 비용 정적 감사 (10카테고리 × 31패턴) | Python · MIT |
| **Agent Ops** | **[tokenhabit](https://github.com/epoko77-ai/tokenhabit)** | Claude Code 로그 오프라인 스캔으로 토큰 낭비 습관 진단 | Python · MIT · [PyPI](https://pypi.org/project/tokenhabit/) |
| **Agent Ops** | **[ai-talk-behind](https://github.com/epoko77-ai/ai-talk-behind)** | 퇴근한 AI 에이전트들이 내 세션을 뒷담화하는 100% 로컬 휴게실 게시판 | Node.js · MIT |
| **Agent Ops** | **[context-hygiene](https://github.com/epoko77-ai/context-hygiene)** | Turn-1 프롬프트 캐시 낭비 진단, 안전 아카이브, 명령 한 줄 롤백 | Python · MIT |
| **Agent Ops** | **[spec-hint](https://github.com/epoko77-ai/spec-hint)** | 매 답변 끝에 `모델 × 추론 강도`(+VETO) 1줄 추천을 붙이는 글로벌 룰·스킬 | Shell · Python · MIT |
| **Agent Ops** | **[harness-diagnostic](https://github.com/epoko77-ai/harness-diagnostic)** | 멀티에이전트 하네스의 21가지 구조적 함정을 잡는 시스템 레벨 lint | Python · MIT |
| **Agent Ops** | **[vibestrata](https://github.com/epoko77-ai/vibestrata)** | AI로 만든 여러 로컬 프로젝트의 진행·중단 상태를 한눈에 보는 대시보드 | Python · JS · MIT |
| **Public Tech** | **[korean-bill-debate-mcp](https://github.com/epoko77-ai/korean-bill-debate-mcp)** | 대한민국 국회 법안·위원회·회의록·검토보고서·발언 검증 MCP & 웹 워크스페이스 | Python · Apache-2.0 · [웹](https://korean-bill-debate-mcp.vercel.app) |
| **Public Tech** | **[sovereign-ai-tclass-2.0](https://github.com/epoko77-ai/sovereign-ai-tclass-2.0)** | AI 주권 및 기술 자립성을 7단계로 판별하는 표준 프레임워크 | CC BY-SA 4.0 |
| **Public Tech** | **[sovereign-ai-evaluator](https://github.com/epoko77-ai/sovereign-ai-evaluator)** | T-Class 2.0 AI 주권 등급 평가기 | Python |
| **Public Tech** | **[pdf-patch](https://github.com/epoko77-ai/pdf-patch)** | 스캔·OCR·HWP 변환 PDF 신청서 로컬 빈칸 작성·부분 정정 도구 | Python · JS · AGPL-3.0 |
| **Public Tech** | **[examguard](https://github.com/epoko77-ai/examguard)** | 수능·시험장 스마트안경 점검 웹 프로토타입 (BLE · 광학 판독 · 실물 도감) | TypeScript · MIT · [데모](https://epoko77-ai.github.io/examguard/) |
| **Local Lab** | **[tidy-undo](https://github.com/epoko77-ai/tidy-undo)** | Mac Downloads 폴더 프로젝트별 정리 및 논문 PDF 제목 복원 (삭제 없음 · 명령 한 줄 복구) | Python · MIT |
| **Local Lab** | **[ai-iq-test](https://github.com/epoko77-ai/ai-iq-test)** | 새 행렬추론 문제 168개로 AI 모델 추론력을 측정하는 오픈소스 두뇌게임 | Python · MIT |

</details>

<p align="center">
  <sub>Local-first · Zero unnecessary LLM calls · Reversible by default — <a href="https://epoko77.com">epoko77.com</a></sub>
</p>
