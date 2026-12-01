# room2-doubling LOG

## 2026-11-29 23:50 KST — 2번 방 결과 첫 커밋 (1–14라운드: LF/LF′, CEGAR 철회, 결합 솔버 분리, 회전 구멍 사다리)
- 한 일: ~/gapafford의 코드(code/), 라운드별 보고서와 NO_RETRY(docs/), 5MB 이하 결과 데이터(data/)를 옮기고, STATUS.md를 작성했습니다.
- 바뀐 등급: 11–12R CEGAR "긴장"은 RETRACTED입니다. 결합 대조군·한 팀 숲 셀·g=.5 창은 CERTIFIED(SAT 감사)입니다. d=2 두 팀 충돌, 유한 Theorem D 사다리, 꽉 찬 구간 장애물은 FINITE-UNSAT입니다.
- 남은 일: HOLE-INTERVAL 손 증명, Y1–X2 충돌의 매개변수 증명, 두 팀 d=3 셀 판정. 3번·4번 방의 정확한 정의를 받는 것도 남았습니다.

## 2026-11-30 00:40 KST — [R15] DOUBLING-BRIDGE 음의 판정으로 마무리, 적대적 검증 방으로 전환
- 한 일: docs/bridge_verdict_ko.md(Theorem C ε=1/10 색칠: 구멍 밖 국소 밀도 0.282~0.289 < 1/3, 구멍 선형 폭 ≤ 0.137 ≪ 0.56) 작성. review/REVIEW_room4.md(L5, TC-L5, EP)와 REVIEW_room3.md(Theorem C, D, CASE34, ALT-ORBIT) 작성. 계산 code/r15_*.py.
- 바뀐 등급: R2-15(판정) 추가, 검증 결과 R2-16~22 추가. 3번 방 Theorem C (a)(b)는 오류, (c)는 틈. 4번 방 EP의 괄호 속 주장은 오류(본 결과는 OK).
- 남은 일: Theorem C 정정안과 하류 영향 추적, (c)를 일반 ε_t로 보강, 다음 검증 대상(LB, GP, VC-long, Prop N, Prop P).

## 2026-11-30 01:59 KST — [R16] ERRATA 정리와 3번 방 핵심 사슬(R23·Q2·Lemma W·Theorem C (c)) 검증
- 한 일: review/ERRATA.md(E1~E10, 방별 한 줄 문구)와 review/REVIEW_room3_R23.md를 작성했습니다. Lemma W 정확 SAT 판정기(code/r16_lemmaW.py), Glucose 교차 확인(r16_crosscheck.py), R23 산술 검사(r16_r23_checks.py)를 새로 썼습니다.
- 바뀐 등급: R2-23~28을 추가했습니다. R23 환원 OK(경계 틈 E9), Q2 OK, Lemma W 반례 없음(정확 판정), 3번 방 엔진 음성 진술 반증(E10), Theorem C (c)는 ε=1/10 상수에서 증명됨.
- 남은 일: Lemma W2 구조 분석과 DRUP 인증, Lemma W 사람 증명 검증 대기, 보류 검증(LB/GP/VC-long, Prop N/P).

## 2026-11-30 10:25 KST — [R17] 3번 방 R28·R29·R30, 4번 방 OCT·LAT4 검증; det34 전부가 main Corollary 3의 사례임을 확인
- 한 일: main chart_lemma.md와 Lopez Challenge.lean을 대조했습니다. review/REVIEW_room3_R28.md, review/REVIEW_room4_OCT.md를 작성하고, code/r17_checks.py(K1~K5)와 정확 SAT 대조(Theorem I, [M,2M+5])를 돌렸습니다. ERRATA에 E11~E13을 추가하고 bridge_verdict §4에 맥락을 더했습니다.
- 바뀐 등급: R2-29~33 추가. R2-27(W2)은 Cor. 3 사례로 재표기. R28 'Not covered'는 오류 → det34 기반 색칠은 구멍과 무관하게 모두 사멸. LAT4는 Cor. 3(q=4) 재증명.
- 남은 일: Cor. 3 밖 색칠의 범위표(SCOPE_COR3), 보류 검증, rotlin/rotlog 정확 재판정.

## 2026-11-30 11:05 KST — [R18] SCOPE_COR3 판정표와 4번 방 SPLIT 최전선 독립 재검사; ROT4 사망(Corollary P), rot8irr는 Gadget F 정황
- 한 일: review/SCOPE_COR3.md와 review/REVIEW_room4_SPLIT.md를 작성했습니다. 계산은 code/r18_scope.py, r18_decide.py, r18_split_windows.py, r18_rot8_deep.py, r18_rot8_phase.py입니다. ERRATA E14~E16을 추가했습니다.
- 바뀐 등급: R2-34~38 추가. ROT4는 Corollary P로 사망(Gadget P 전제). rot8irr 비율 진술은 2^13까지로 정정. R41 최소 반사점 3개.
- 남은 일: rot8irr의 Gadget F 사정권 증명, 3번 방 Sturmian·무작위 족 판정, 보류 검증.

## 2026-11-30 16:30 KST — [R19] 1번 방 꼬리 판독 검토, Gadget P/F 출처 확인, SCOPE에 T4·T5 추가, Lopez A3 범위 판정
- 한 일: review/REVIEW_room1_TAIL.md, review/SCOPE_LOPEZ_A3.md를 새로 썼습니다. review/SCOPE_COR3.md를 고쳐 썼습니다(§0 출처, T4·T5, 3번 방 구현 행, θ 행). 계산은 code/r19_scope.py(→ data/r19_scope_H18.json), code/r19_room3_identity.py(→ data/r19_room3_identity.json)입니다. ERRATA에 E17~E20을 추가했습니다.
- 바뀐 등급: R2-39~43을 추가했습니다. 1번 방 판독은 결론 OK, 근거 정정입니다(무한히 많은 척도로는 불충분). T2·T3와 R2-35(ROT4)는 "출처 미확인 전제"로 낮췄습니다. T4·T5로 새로 죽는 색칠은 없습니다. 3번 방 sturm34·rand34는 값 단위로 일치하고 T1~T5 모두 밖입니다. Lopez A3 후보는 (ii) 조건부 제외이며 ‴-SPLIT 정의역 밖입니다.
- 남은 일: rot8irr Gadget F 손 증명(R20), 3번 방 족에서 창 정확 재판정, 보류 검증.

## 2026-11-30 18:40 KST — [R20] 4번 방 R47 "W-H ⇒ rot8b 무효" 검토: 함의 OK, W-H 매개변수에 N = 256 반례
- 한 일: review/REVIEW_room4_WH.md를 새로 썼습니다. 계산은 code/r20_rot8b.py(독립 재구현, 2^22 값 일치), r20_wh_geom.py(축·Cor. 3 q ≤ 64·차트 정규형·앵커·연속 모형), r20_wh_sat.py와 r20_wh_followup.py(정확 SAT 178건)입니다. SCOPE_COR3에 "모서리" 열, 표기 규칙, rot8b 행을 넣었습니다(r19_scope.py에 rot8b 추가). ERRATA에 E21~E23을 추가했습니다.
- 바뀐 등급: R2-44~46을 추가했습니다. rot8b 결론(W-H 조건부)은 유지됩니다. W-H(…, N₀ = 256)는 반례로 깨져서 N₀ = 512 또는 δ = 0.04로 고쳐야 합니다. #10 원인 설명은 오류이고, Cor. 3 검사는 q ≤ 64로 넓혀야 합니다.
- 남은 일: W-H′ 선형 여유 문턱 지도, Lopez hole theorem 검토(보류), 보류 검증.
