---
title: "멀티에이전트 거버넌스: 규모보다 규칙·자원·검증 구조가 중요하다"
original_title: "The political economy of multi-agent governance"
source: "https://www.anthropic.com/research/multi-agent-governance"
author: "Andrew Hall, Helen Wang, Carolyn Zou, Miles McCain, Deep Ganguli"
publish_date: "2026-12-09"
scraped_at: "2026-12-28"
language: "ko"
tags: ["AI","멀티에이전트","거버넌스","자동화","UX리서치"]
---

원문: [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance) · Andrew Hall, Helen Wang, Carolyn Zou, Miles McCain, Deep Ganguli · 2026-12-09

## 한 줄 요약

Anthropic은 다중 에이전트의 집단 실패를 정치경제학의 관점으로 분석하고 제한된 실험에서 대응책을 검토했다.

## 핵심 주장 및 관찰
- 제시한 다섯 유형은 공유 자원 고갈, 규칙 증식, 작업 충돌, 정보 연쇄 오류, 무임승차다. 앞 네 유형은 사내에서 관측됐고 무임승차는 뚜렷한 사례를 얻지 못했다.
- API 호출 한도 보호에는 구체적 지시와 개별 할당량, 규칙 증가에는 새 규칙 생성 비용, 작업 충돌에는 담당자 지정, 잘못된 정보 확산에는 근거만 공유하는 방식이 유망했다. 무임승차 실험에서는 책임 순환을 검토했다.
- 별도 [규모 확장 보고서](https://www.anthropic.com/institute/scaling-agents)의 하루 61,435회 허가 요청은 특정 팀의 사례이며 일반적인 요청량이 아니다.

## 글의 구조
실제 사례와 통제 재현 실험을 연결하고, 유형별 완화 조건을 비교한 뒤 연구 과제를 제시한다.

## 실무 활용 예시
여러 에이전트로 경쟁 서비스 분석 시 각 담당 서비스·파일·API 할당량을 지정한다. 출처 URL과 관찰 사실만 먼저 모아 독립 검토자가 결론을 비교한다. 비정상 요청량 또는 중복 저장 발생 시 사람에게 이관한다.

## 체크리스트
- [ ] 공유 자원 한도 및 담당 작업 지정
- [ ] 승인 요청 폭증·중복 쓰기 탐지
- [ ] 독립 검증 전 결론 공유 제한
- [ ] 근거와 추론을 각각 기록

## 바로 쓸 프롬프트
이 에이전트 워크플로의 자원 충돌, 규칙 증식, 결론 전염 위험을 점검하고 예방 규칙을 최소한으로 설계해. 확인 가능한 중단 조건을 작성해.

## 주의점·한계
특정 모델·내부 환경·통제 게임의 결과이며 모든 모델이나 일에 적용된다는 증거는 아니다. 행동 규칙을 무한히 추가하면 별도 규칙 증식 문제가 생길 수 있다.

## 관련 노트

- [Anthropic 에이전트 팀의 규모 확장: 독립 작업을 분할할 때 얻는 속도](../ai-automation/anthropic-agent-scaling)
