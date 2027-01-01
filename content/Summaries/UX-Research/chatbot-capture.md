---
title: "챗봇 캡처: 답변이 빨라질수록 비교는 줄어들까?"
tags: ["UX-리서치", "AI-자동화", "서비스기획", "의사결정", "브리핑-정정"]
---

## 한 줄 요약

챗봇을 오래 썼다는 사실만으로 좋은 의사결정 경험이라고 평가할 수 없다. 답변을 받은 뒤에도 사용자가 다른 출처와 대안을 비교했는지 봐야 한다.

## 핵심 주장

참가자 272명이 여행 사이트 세 곳에서 항공편을 고른 온라인 실험이다. 챗봇은 한 사이트에만 있었다. 호기심을 유도한 조건에서 챗봇 사용률은 62.3%, 통제 조건에서는 33.3%였다. 챗봇을 선택하거나 질문을 더 많이 한 참가자는 다른 사이트에서 보낸 시간의 비중이 낮았고, 그 비중이 낮을수록 분당 노출된 항공편 선택지도 적었다.

## 글의 구조

단일 출처에 탐색이 집중되는 현상을 정의하고, 실험에서 챗봇 이용·외부 탐색·정보 획득률을 분리해 측정한 뒤 설계 시사점을 제안한다.

## 주요 관찰 포인트

논문에서 ‘정보 획득률’은 분당 화면에 표시된 서로 다른 항공편 목록 수다. 사용자가 그 정보를 읽고 이해했는지나 더 좋은 항공편을 골랐는지를 직접 측정한 값은 아니다.

## 글로 풀 질문

챗봇이 첫 답을 빨리 주는 것과, 사용자가 더 비교할 필요가 없다고 느끼게 하는 것을 어떻게 구분할까?

## 실무 활용 예시

여행 추천 챗봇에서 ‘추천 1개’ 화면과 ‘같은 추천 + 포함·제외한 출처 + 다른 대안 보기’ 화면을 비교한다. 두 화면의 가격·수하물·환불 조건은 같게 둔다. 첫 답의 클릭률보다 참가자가 서로 다른 대안 두 개의 조건 차이를 자기 말로 설명할 수 있는지 먼저 본다. 완료 시간과 이탈률은 별도로 확인한다.

## 체크리스트

- [ ] 사용자가 추천이 다루지 않은 범위를 알 수 있나?
- [ ] ‘다른 대안 보기’가 같은 답을 다시 보여주는 대신 실제 비교 목록을 여나?
- [ ] 대안 열람률, 조건 이해도, 완료 시간을 분리해 기록하나?

## 바로 쓸 프롬프트

> 추천 하나만 보여주는 화면과 출처 범위·대안 비교를 함께 보여주는 화면을 테스트하려고 해. 동일한 항공편으로 진행할 과제 1개, 대안 두 개의 조건을 비교하게 하는 질문 3개, 이해도를 채점할 기준을 만들어 줘. 클릭 자체를 이해한 증거로 보지 마.

## 주의점·한계

동료 심사 여부가 확인되지 않은 프리프린트이며, 한 번의 항공편 선택 과제에서 정해진 응답을 주는 챗봇을 썼다. 통제군은 필요할 때만 챗봇을 쓰라는 지시도 받았으므로 사용률 차이를 호기심만의 효과로 해석할 수 없다. ‘다른 대안 보기’ 버튼은 후속 실험 제안이지 검증된 해결책이 아니다.

## 출처

[arXiv 논문](https://arxiv.org/abs/2612.08477) · Sahar Babaei, Saeed Nosratabadi, Eric Walden · 2026-12-05 최초 제출

## 관련 노트

- [약관 동의율과 실제 이해를 따로 측정하기](https://ziikite.github.io/my-quartz/summaries/service-planning/toss-terms-comprehension-ux)

## 함께 정정한 UX 브리핑

- [AI의 ‘X가 아니라 Y’ 말투: 문장보다 중요한 상대에 대한 기대](https://ziikite.github.io/my-quartz/summaries/ux-research/ai-contrastive-negation)
- [소셜 피드의 격한 부정 콘텐츠를 줄이면 일일 만족도가 오를까](https://ziikite.github.io/my-quartz/summaries/ux-research/social-feed-wellbeing)
- [UX 실무자가 AI를 잘 쓰기 위해 익힐 여섯 가지](https://ziikite.github.io/my-quartz/summaries/ux-research/ai-ux-six-proficiencies)
- [생성형 AI가 흔해지면 커뮤니티에 어떤 질문이 남을까](https://ziikite.github.io/my-quartz/summaries/ux-research/generative-ai-community-questions)
- [AI가 해석한 분석 의도를 사용자가 확인하고 고치는 법](https://ziikite.github.io/my-quartz/summaries/ux-research/visual-analytics-intent-repair)
- [원격 조작 숙련도는 도구 끝보다 팔의 움직임에서 드러났다](https://ziikite.github.io/my-quartz/summaries/ux-research/surgical-teleoperation-kinematics)
- [ChromaScribe: AI가 붙인 인터뷰 코드에서 원음으로 돌아가는 UX](https://ziikite.github.io/my-quartz/summaries/ux-research/chromascribe-evidence-tracing)
- [움직이는 학습 경험에서 ‘시작 전 편안함’을 측정하는 법](https://ziikite.github.io/my-quartz/summaries/ux-research/embodied-learning-expected-comfort)

## 이어 읽기: 2027-01-02 브리핑
- [Noemia: 음성 AI 대화의 공유 사고 공간과 주의 비용](./noemia-shared-thought-space)
- [AI의 동의와 칭찬: 아첨 인식과 실제 태도 변화의 차이](./ai-sycophancy-agreement-praise)
