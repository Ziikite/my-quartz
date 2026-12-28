---
title: "Spotify는 이긴 실험뿐 아니라 의사결정에 도움이 된 실험도 성과로 본다"
original_title: "Beyond Winning: Spotify’s Experiments with Learning Framework"
source: "https://engineering.atspotify.com/2025/09/spotifys-experiments-with-learning-framework"
author: "Spotify Engineering"
publish_date: "2025-09-23"
scraped_at: "2026-12-28"
language: "ko"
tags: ["UX리서치","서비스기획","데이터분석","A-B테스트","제품·비즈니스"]
---

원문: [Beyond Winning: Spotify’s Experiments with Learning Framework](https://engineering.atspotify.com/2025/09/spotifys-experiments-with-learning-framework) · Spotify Engineering · 2025-09-23

## 한 줄 요약

실험의 성공을 개선된 지표뿐 아니라 악화 방지와 충분히 검증된 중립 결과로 평가하는 EwL(Experiments with Learning) 프레임워크.

## 핵심 주장
- 유효한 실행과 판단 가능한 결과가 모두 있어야 학습으로 분류한다. 개선되고 부작용이 없으면 출시, 악화되면 중단·개선, 충분한 검정력을 갖춘 중립 결과라면 개선·폐기 또는 인프라 변경에 한해 출시 여부를 검토한다.
- 잘못된 배정·수집이나 표본 부족은 학습으로 인정하지 않는다.
- Spotify가 보고한 R&D 실험 평균 학습률은 64%, 팀별 16–76%. 실험 약 80%를 수행한 두 조직의 학습률은 약 64%, 승률 약 12%였다. 광고 캠페인 평가 제외, 같은 실험 재시작은 별도로 센다.

## 글의 구조와 관찰
Confidence 도입 후 실험 수에서 실험 품질로 기준이 이동한 이유, 분류 기준, 내부 지표, 전략·운영 적용 순으로 설명한다. 중립 결과는 유의하지 않다는 이유만으로 성과가 되지 않는다. 탐지할 효과 크기와 검정력에 대한 사전 기준이 필요하다.

## 실무 활용 예시
10개의 실험 중 개선 1, 악화 2, 충분히 검증된 중립 3, 무효·데이터 부족 4라면 예시 승률은 10%, 학습률은 60%. 실험 재시작 포함 여부와 품질 기준을 명시한다.

## 체크리스트
- [ ] 주요 지표와 보호 지표, 최소 탐지 효과를 사전 정의
- [ ] 배정과 로깅 오류 확인
- [ ] 충분한 검정력 확인 후 중립 판정
- [ ] 학습률과 실험 수·정밀도·승률 함께 추적

## 바로 쓸 프롬프트
이 실험 결과를 개선, 악화, 판단 가능한 중립, 무효·불충분으로 분류하고 각 분류의 근거 및 출시 판단을 제시해.

## 주의점·한계
Spotify 내부 사례의 수치를 다른 규모의 조직 목표로 그대로 적용하지 않는다. 관찰된 차이와 무작위 실험 결과를 구별하고, 중립은 모든 크기의 효과가 없다는 증명이 아니다.

## 관련 노트

- [리서치가 조직에 정착하려면 의사결정의 책임부터 바꿔야 한다](../ux-research/research-decision-accountability)
