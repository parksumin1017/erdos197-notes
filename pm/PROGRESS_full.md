# #197 전체 중간 집계 (PM, 내부용) — 2026-11-30 10:50 KST

> main에는 독립 검토 또는 전수 인증을 통과한 것만 올린다(main `PROGRESS.md`). 이 파일은 도전 중인 것까지 모두 담는다.
> 기준 커밋: room1 7369789 · room2 f388aa3 · room3 d6ff8fe · room4 c29888c · main fc6c74f

## 0. 한 줄 상태
**(12-06 계획 수정) 넓히기 → 닫기. 닫을 목표: (1) 1번 방 ODD-KILL 점근 정리 완결(버그 수정 + 전수 인증), (2) Theorem W: Wythoff 아래 집합은 permutable 아님 → Wythoff 분할은 해 아님(이후 Beatty 일반). 3·4번은 W에 서로 다른 방법으로, 2번은 문헌·감사. 외부: Peng(Lean, 밀도 1 근사 3분할·창 정리), Yu(d≥2, 미검증). KNOWN_RESULTS §G·§H.**

**(12-01 갱신) AGY 기간(11-30 오후~12-01) 결과는 KNOWN_RESULTS §F에 감사 상태별로 정리. 1번 방 exactcover eff() 버그로 ODD-KILL T∖COR 덮개 주장 보류. θ 클래스 1 사망 인증(AGY-2). 최전선 가설: MP(3번), K3(4번), W-H(4번 Claude), θ 클래스 0. 클로드 1·2·3·4번 방 체제로 복귀: 1번 room1-gapres, 2번 agy-lopez-audit 이어받음, 3번 room3-cover, 4번 agy-afford-general 이어받음.**

**(16:30 갱신) 2번 방 R19: SPLIT은 일반 GAP-AFFORD′의 모서리일 뿐(축 (b)(c)는 Kasel notes/46 §5 휴리스틱에서 옴). 진짜 남은 노드는 일반 GAP-AFFORD′이고, Lopez A3 생존 후보(8칸 로그 주기, θ 클래스 0)는 모서리 밖이라 따로 남는다. 4번 방 R47: Conjecture W-H ⇒ rot8b 무효(모서리 안). 1번 방 꼬리 판독은 결론 OK(근거는 T-TEL″ cofinite로 교체, 실효 문턱 약 8N₀).**

#197은 미해결이다. Kasel의 조건부 NO 증명에서 남은 노드는 **GAP-N6a**(1번 방이 ODD-KILL·H-LAT을 맡음, 나머지 하위 항목은 미배정)와 **GAP-AFFORD′**다. GAP-AFFORD′의 진짜 잔여는 **GAP-AFFORD‴-SPLIT**(비주기·2-adic 분할·간격 ≥3 소수)이다.

## 1. 노드별 현황
| 노드 | 담당 | 상태 | 등급 | main 공개 |
|---|---|---|---|---|
| Case 1 | — | chart lemma로 닫힘 | 자체 검토 (main 기존) | 기존 |
| ODD-KILL, g=1 선분 | 1번 | L ≥ 101,310, 0.32 ≤ q/L < 0.47 | CERTIFIED (896/896) | ✅ |
| ODD-KILL, 영역 D | 1번 | 점근 | 증명기, 표본 인증 | ✅ (등급 표시) |
| ODD-KILL, D 밖 띠 | 1번 | 대각 띠 일부 완료, STALL 모서리·자유 q 열 진행 중 | 증명기 (진행) | ❌ |
| H-LAT | 1번 | 비율 보존 반분, D 내부에서 성립 | R1·PURE에 조건부 | ❌ |
| GAP-N6a 나머지 (ThW1′, DICH, SPLIT, LLOP, ASM′ …) | 미배정 | 1번 방이 범위 표 작성 중 | — | ❌ |
| AFFORD′: 궤도 이론 (ALT-ORBIT, Theorem C/D) | 3번 | 완료 | 사람 증명 + 2번 방 검토 OK(정정 반영) | ✅ |
| AFFORD′: TC-L5, L5, EP | 4번 | 완료 | 사람 증명 + 2번 방 검토 OK | ✅ |
| AFFORD′: det34 색칠 (R19/R23/R26/R28) | 3번 | **구멍과 무관하게 모두 main Cor. 3(q=7)의 사례** (2번 방 R17: X-다수 블록 안 Lemma 1′ 창). 새 결과 아님 | 기존 | ❌ (중복) |
| AFFORD′: 격자·주기 색칠 | — | Kasel ALT-DEAD + main Cor. 3로 이미 죽음 (4번 방 LAT4는 재증명) | 기존 | 기존 |
| AFFORD′: GAP-AFFORD‴-SPLIT | 3번·4번·1번 | 최전선. 4번: 축 (a)~(d) 준수·Cor. 3 밖 비주기 족 **rot8irr**에서 Π 먼저 정확 SAT가 h=9~11 UNSAT(ROT4는 72/72 SAT), 정확 MUS = 구멍 뚫린 W₀ → **Conjecture W-H**(구멍 있는 Lopez Theorem I). h=12 UNSAT 없음(원인 조사 중). 3번: Sturmian·무작위 {3,4} 기반 Theorem C 족. 1번: W-H 증명기 공략 가능성 판단 | 유한 자료 + 추측 | ❌ |
| DOUBLING-BRIDGE | 2번 | 음의 판정 (Case 2에서 강제되지 않음, LF′) | 사람 증명, 자체 검토 | ❌ |

## 2. 방별 핵심 (링크는 각 STATUS)
- **1번 (GAP-RES)**: ODD-KILL on D(점근, PROVED-PROVER), g=1 선분 CERTIFIED(N₀ = 101,310), H-LAT 재정리, D 밖 띠 덮기 진행. 다음: 띠 완료와 정확 덮개 검사, GAP-N6a 범위 표.
- **2번 (검증 방)**: DOUBLING-BRIDGE 음의 판정. R15·R16 적대적 검증으로 Theorem C 오류 2개와 틈 1개, TC-L5 상수, EP 괄호를 발견(ERRATA E1~E10). R23·Q2 OK. 3번 방 전파 엔진의 "모순 없음"이 정확 판정과 어긋남을 발견. 다음: R28 검증.
- **3번 (ω 구조)**: 궤도 이론 완결, R18 순수 순서 모순, R27(W₀ = ThFG), R29(W₀(2N+8) = Lopez Theorem I), R28(det34 무조건 사멸). 다음: 비주기 {3,4} 기반 Theorem C 족(SPLIT 시험 족), 자라는 법 chart 분석.
- **4번 (증거 색칠)**: EP·P5·L5·TC-L5. 공급 고리 = GAP-AFFORD′ (Theorem C 족에서 순환)라는 판정. Lemma OCT, LAT4(재증명). 준격자 R18식 시험. 다음: SPLIT 축을 만족하는 준격자의 정확 MUS 메커니즘.

## 3. 기존 결과와의 관계
| 우리 결과 | 겹치는 기존 결과 | 판단 |
|---|---|---|
| Case 1 chart lemma | Kasel HSPLIT (notes/82) | 관찰 수준 (main에 이미 정정 표기) |
| R29 W₀(2N+8) | Lopez Theorem I (Lean) | 동일. 번역일 뿐 |
| R30 차트 따름정리 | main Lemma 1′ = Lopez Corollary I | 동일 |
| LAT4 (4번) | Kasel ALT-DEAD, main Cor. 3 | 재증명 |
| R8 Theorem A (3번) | main Cor. 3과 겹침 | 겹침, main 미공개 |
| R28 | main Cor. 3은 유계 예외만 다룸 | 무계지만 구조가 있는 예외(로그 호 구멍)로 넓힘 (새로움, 검토 대기) |
| ALT-ORBIT, Theorem C/D | Kasel lem:orbit, ROT4 등 | 3번 방 §20 대조표 작성 중 |

## 4. 철회·정정 목록
- 2번 방: CEGAR 11~12라운드 해석 철회 (도구 한계).
- 3번 방: Theorem C (a) 밀도, (b) 1−3ρ, (c) 상수 e^20→e^40과 일반 ε_t → 정정. R13 범위 축소, R19 "주기 전이" 막힘, R25 임계 비 3.069는 엔진 경계일 뿐.
- 3번 방 전파 엔진의 음성 진술(“모순 없음”) 전반: 정확 판정 아님 (2번 방 E10).
- 3번 방 R28 "감싸는 구멍 미포함" 오류, det34 계열 전체가 main Cor. 3의 사례 (2번 방 R17). PM이 밀었던 W₀ = ThFG / R26 경로는 중복이었음.
- 4번 방 rotlin/rotlog는 SPLIT 축 (b) 위반(축 밖) — R38 해석 정정.
- PM: W₀*(2N+7) 주장 거짓 (N ≡ 1 mod 8 반례). main 기존 결과(chart lemma Cor. 3)와 Kasel의 ALT 폐기를 확인하지 않고 지시함 → 매 라운드 "§0 선행 확인" 필수화.
- 4번 방: P5 단독형 존재 보조정리 거짓 (자체 반례), 단일 사용 UNSAT은 모순이 아니라 가격.

## 5. 열린 문제와 현재 배치 (Round: 1번 R3+보충 · 2번 R18 · 3번 R15 · 4번 R6)
1. GAP-AFFORD‴-SPLIT: 비주기 기반에서 순수 순서 모순이 높이와 함께 지속되는가, 그 메커니즘은? (3번·4번)
2. Cor. 3 밖 색칠 범위표(SCOPE_COR3), rot8irr 최전선 주장 독립 재검사. (2번)
2′. Conjecture W-H의 유한 지형과 정확 진술(4번) → 증명기 공략(1번).
3. ODD-KILL 띠 완료, GAP-N6a 범위 표 → 남은 하위 항목 배정. (1번)
4. 보류: λ=0을 감싸는 구멍, 논문 골격, Lean 진술, 전수 인증 25,352건(공개 직전).
