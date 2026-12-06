# room3-cover LOG

## 2026-11-29 22:33 KST — 3번 방 첫 커밋: LP 한계 정리, ALT-ORBIT·덮개 법칙 사람 증명, 회전 구멍 색칠 다리 시험
- 한 일: ~/gapafford_lp 의 코드(code/ 41개), NOTES.md(§1–§15), 작업 폴더 README.md, 결과 데이터(data/ 48개, 308 KB)를 rooms/room3-cover/ 로 옮기고 STATUS.md 작성.
- 바뀐 등급: 첫 기록 — PROVED-HUMAN 13건(R1–R3, R7–R16 중), FINITE-UNSAT 3건(R5, R18, R20), EMPIRICAL 1건(R4), CONJECTURE 3건(R6, R17, R19), RETRACTED 2건(§4).
- 남은 일: R19(회전 구멍 색칠의 모든 높이 사멸) 규모 균일 증명서, R17 엄밀화, 2·4번 방 정의 대조.

## 2026-11-30 00:05 KST — Round 11: R18 을 Theorem C 가정 안(ε = 1/10, 1/12)에서 재시험, 증명서 구조 추출, R19 → Lemma W 환원
- 한 일: PM 보충에 따라 ε_t = 1/10·1/12 고정 색칠로 R18 창 전부 재시험(56건 모두 모순, 블록 밀도 기록); 구멍 위치 40곳 스캔(960건 모두 모순); ε=1/10 최소 코어 6개 추출(최소 33값·81단계 유도를 NOTES §16.2 에 사람이 읽는 골격으로); 최소 반사점·접두·호 폭 표; 강체성 계산; ℕ 대조(DEGS 와 일치)와 축척 창 보조정리 Lemma W 시험(6,080건 실패 0); 4번 방 Lemma EP 와의 관계 정리; export/theoremC.py·README.md 내보내기.
- 바뀐 등급: R18 진술을 가정 안 자료로 교체(가정 밖 ε=6/t 자료는 표시만 남김); R13 밀도 절 정정(ε ≤ 1/12 필요); R19 CONJECTURE 유지 + "현재 방법(주기 전이)으로는 막힘"; 신규 R21 Lemma W (CONJECTURE, 유한 증거), R22 강체성·구멍 위치 무관, R23 Lemma W ⇒ R19 (사람 증명 초안). RETRACTED: e29 주기 전이 결과(공허, 커밋 전 철회).
- 남은 일: Lemma W 사람 증명; 잔여 클래스가 없는 기반(rand345)으로 확장; EP+AP 장부 없는 통합.

## 2026-11-30 01:00 KST — R18 순수성 감사 (PM 메모, 4번 방 0ccdba8 대조)
- 한 일: 4번 방 STATUS R24–R29·§8 읽기 전용 확인; R18 엔진 규칙 명시; 저장된 유도 13개 전 단계 독립 재검사(e41, 실패 0); ε=1/10 코어 6개를 엔진 없이 CP-SAT 위치 모형으로 INFEASIBLE 확인, "Π 먼저"를 빼면 FEASIBLE(e42); NOTES §16.7.
- 바뀐 등급: 없음. R18 진술에 "순수 순서(단일 사용·WMD·장부 없음)" 명시.
- 남은 일: Lemma W 사람 증명(§6-1).

## 2026-11-30 03:10 KST — Round 12: 2번 방 검토 반영, Lemma W 선행 결과 대조·증명 시도·경계, docs/lemmaW.md
- 한 일: 2번 방 REVIEW_room3.md(77f5832) 반영 — Theorem C (a)(b)(c)·Theorem A interior 정정(NOTES §12–§13); Kasel Z(M)·DEGS·Geneson 과 Lemma W 대조(NOTES §17.0); 경로 (a) Z(M) 환원과 (b) 반분 하강 시도(둘 다 방법에서 막힘, 반분 보조정리는 증명); R23 을 쌍 {0,1} 하나짜리 W₀ 으로 축소하고 실제 색칠에서 확인(e46); W₀ 960건·경계 시험(e45, e47); 독립 검사기 lemmaW_check.py; 자기완결 문서 docs/lemmaW.md.
- 바뀐 등급: R13 진술 범위 축소(정규성 (R) 추가, ε=1/10·1/12 고정 증명 명시); R21 을 W₀ 중심으로 재진술(CONJECTURE 유지); R23 은 W₀ 만 필요하고 Σε·(R)·밀도 불필요로 강화(PROVED-HUMAN, 외부 검토 전); 신규 R24 반분 보조정리(PROVED-HUMAN), R25 W 의 경계(EMPIRICAL).
- 남은 일: W₀ 구조적 증명(자기상사 배치 I, 2I, 1.5I, 3I), 고정 N 인증 형식, (보류) 일반 기반 확장.

## 2026-11-30 05:00 KST — Round 13: W₀ = ThFG 확인, R26 (회전 구멍 det34 색칠, 1번 방 R1 에 조건부), 구멍 ThFG 명세
- 한 일: 1번 방 room1-gapres(44f241f) STATUS R1·code/fan.py 읽기 전용 확인; W₀ ≡ ThFG(N−1,N;T−N) 를 정확 SAT 2개 + sat_fan 으로 248건 대조(불일치 0)하고 정확 경계(T=2N+7) 재현; R25 정정; 구멍 회피 창으로 회전 구멍 족을 R1 에 환원(NOTES §18.2, docs §9), 실제 색칠 19건 정확 SAT UNSAT; 임의 위치 구멍용 ThFG_H 명세(STATUS §7); export/theoremC.py 에 초기 위상 인자 추가.
- 바뀐 등급: R25 를 엔진 기준 진술로 정정(정확 경계는 FINITE-UNSAT); 신규 R26 (PROVED-HUMAN, 1번 방 R1 에 조건부), R27 W₀ = ThFG (PROVED-HUMAN + 기계 대조). W₀ 손 구조 증명은 보류.
- 남은 일: R26 의 L₀ 명시(1번 방 칸 확인), ThFG_H 결과 대기, (보류) 일반 기반.

## 2026-11-30 07:00 KST — Round 14: W₀ = Lopez Theorem I (창 2N+8), PM 의 W₀*(2N+7) 반증, R28 무조건
- 한 일: 정확 SAT 경계 N = 2..128 전수(e50) — T_min − 2N ∈ {5..8}, (N,2N+7] SAT 인 N 목록이 Lopez §6·1번 방 Prop W 와 일치; 정확 MUS(e51) N 에 선형; Lopez et al. 저장소(abd9764, Lean) 읽기 전용 확인 — W₀(N, 2N+8) = Theorem I; 문헌(Sharma 2009 홀짝 끝 정리, Kasel 사다리 보조정리); R28(차트 q=7 + 클래스 run) 증명과 고정 위상 색칠 정확 SAT(e52); Q7 일반형(R30, main/chart_lemma.md Lemma 1′ 과 동일).
- 바뀐 등급: 신규 R28 (PROVED-HUMAN, 외부 Lean 정리 의존), R29 (PROVED 외부 Lean + 경계 자료), R30 (기존 결과 인용); R21 구멍 없는 경우 PROVED; R26 은 R28 로 무조건화. 철회: PM 의 W₀*(2N+7).
- 남은 일: λ=0 을 감싸는 구멍, R28 형식화 준비, (보류) 일반 기반.

## 2026-11-30 11:30 KST — Round 15: 비주기 {3,4} Theorem C 족, 정확 SAT, 자라는 법 chart, det34 줄의 Cor. 3 포섭 정정
- 한 일: main chart_lemma (Cor. 3), Kasel notes/82 §5·83 §0·89 Cor. 3·97 §4, pm/KNOWN_RESULTS.md(db3e111) 대조; NOTES §20 신규성 표와 범위(교대는 SPLIT 축 아님) 명시; theoremC.py 에 sturm34·rand34 기반; SPLIT 축·Cor. 3 노출 점검(e53); 정확 SAT R18 형 창(e54, Glucose + 즉시 추이성, 대조 det34·ROT4); 정확 MUS(e56); Theorem I 차트 설명 여부(e57); 자라는 법 분석(e55, NOTES §21.4).
- 바뀐 등급: R28 을 "main Cor. 3 의 사례" 로 정정(감싸는 구멍 미포함 진술 철회); 신규 R31 (FINITE + 궤도 없음), R32 (FINITE-UNSAT, h ≤ 12), R33 (장애 논증).
- 남은 일: R32 의 q 고정·높이 증가 지속성, MUS 구조 분해와 무작위 대조. 보류: 감싸는 구멍(사실상 해소), 논문 골격, Lean.

## 2026-11-30 18:30 KST — Round 16: R32 을 main case2_frontier·T3 와 대조, 고정 차트 지속성, 탑·로그 밀도, 무작위 대조
- 한 일: pm/KNOWN_RESULTS.md(4ee8263) §C′, main case2_frontier.md 전체, ladder_prover.md(T3, Prop W) 읽기; NOTES §22 첫머리에 분류; 앵커 두 개 고정 차트(q 47–50)로 h = 10–14 정확 판정(e58 persist), 쌍 ≤ 64 ∀-쌍 시험(e58 forall), 차트 안 탑 폭과 로그 밀도(e59), 비구조 무작위 대조(bernalt, bern50).
- 바뀐 등급: 신규 R34 (FINITE, 구조 무관한 전환), R35 (계산); ROT4 대조군 철회; R32 신호를 "밀도 일반 현상" 으로 재해석.
- 남은 일: rand34 확률적 사멸 환원, sturm34 결정적 판본. 보류 유지.

## 2026-11-30 21:00 KST — Round 17: rand34 확률 환원·명시적 가젯 족 장애(R36–R37), sturm34 유리 보폭 특이점·균등분포(R38)
- 한 일: origin/pm(2b81b9f) KNOWN_RESULTS 확인; rand34 의 결정적 구멍 앵커 쌍(q=50, A=(1535,1585), B=(2170,2220)) + {3,4} 갱신 마르코프 혼합(ρ=0.87855, P^50 오차 6.42×10⁻⁴) + 확률적 지배 + 2차 Borel–Cantelli 환원 증명(e60 mixing); 지배 모형 dom_mM_hole·bernalt·bern50(각 30회) 및 실제 rand34(20씨앗) 정확 SAT UNSAT 확률 측정(e60 bernalt, rand34); 최소 가젯(M=4..48)과 무작위 창 MUS 13건의 정확 유리수 ker_dim=0 및 비율 59–86% 확인(e60 mus); 순수 앵커-0 반증자 B_N·3/2 펌프 분석으로 성장비 이진 사슬 족도 rand34 에서 임계 이하(40/49<1)임을 증명; sturm34 의 정확 동치식(불일치 0) + 유리 보폭 γ ∈ {1/3,1/4,1/5,2/5,3/5,2/3,3/4,4/5} 7개 패턴의 명시적 무한 유효 순서 증명 및 실제 sturm34 SAT 증인 쌍(X₀=200) 구성(e61 singularities); γ→1/5, 1/4 발산 곡선·S_base(X=300 전부 SAT)·q=1 균등분포 슬라이딩 창 시험(e61).
- 바뀐 등급: 신규 R36 (PROVED-HUMAN 환원 + FINITE 확률 표), R37 (PROVED-HUMAN 장애 + FINITE MUS/강체성, §6-1 중단 기준 기록), R38 (PROVED-HUMAN 특이점 장애 + FINITE 증인/균등분포 표).
- 남은 일: 교대 베르누이 모형 `dom_mM_hole` 에 대한 전역 무작위-순서 세기/컨테이너 하한(명시적 족 아님), 또는 긴 구간 없는 조밀 집합용 매개변수 증명기 확장. 보류 유지.

## 2026-11-30 23:30 KST — Round 18: R36 틈 봉합, 3-AP-free 엔트로피·거시 홀짝 강성·컨테이너 사멸 정리(R39–R40), sturm34 합류(R41)
- 한 일: origin/pm·agy-afford-general(`OUTSIDE_CORNER_REPORT` §2.2)·room1-gapres(Lopez `Theorem RS` 구분) 점검; 임무 0 `R36` 미세 틈 2건(주기 48 단일 잔여류 구멍 정렬 + 상단 옥타브 이음매 `{2M+1, 2M+2}` 드롭) 봉합 및 `e62 r36_fix` 재검증(M=48 28/30 UNSAT); 임무 1 정확 비트마스크 DP 로 `[1..n]`(n≤24)·`Bern(p)`(p=0.35..1.0)·`[M,4M]` 앵커 소거비 계측(`e62 dp_entropy`), 표본 및 적대적 최악 SAT 로 `min_eo_dev`/`cut_exc`/`m4_exc`/`z1`/`z2` 및 보편 전이 척도 $p^2 L \approx 18\text{–}25$ 규명(`e62 rigidity`), 합사건 비용 0 인 5줄 컨테이너 사멸 정리 Theorem R39 증명 및 `W_dom` 밀도 검증(`e62 r39_check`), 4점 `ABBA`·7점 공간 분할 금지 패턴과 순수 밀도 반례 $P_5$(밀도 0.80, `eo_bias=0`) 증명(Lemma R40); 임무 2 `sturm34 q=1` 국소 점별 결손 Zigzag 실패(`0/8`, `e63 local_hole`), 전역 `S_comp` 잠김(`L=80,96` `min_eo_dev=0.50`) 및 level-2 의 $4\theta \approx 2/11$ 근접 공명 발견(`e63 global_mp`), Weyl 균등분포 하한으로 `sturm34` 를 동일 $\mathsf{MP}(\delta \le 0.014)$ 로 합류(Theorem R41, `e63 r39_sturm`).
- 바뀐 등급: `R36` 보강(틈 2건 봉합); 신규 `R39` (PROVED-HUMAN 환원 + FINITE/EMPIRICAL 계측), `R40` (PROVED-HUMAN 컷 패턴 + 밀도 반례; 컨테이너 안정성은 OPEN), `R41` (PROVED-HUMAN `sturm34` 합류 + FINITE 국소 실패/전역 잠김).
- 남은 일: 의사무작위(`Bern(p)`) 및 무리 회전(`sturm34`) 조밀 집합에 대한 순수 3-AP-free 거시 홀짝 분리 $\mathsf{MP}(\delta)$ ($\delta \le 0.014$) 증명(하이퍼그래프 컨테이너 + 결정적 컷 안정성 또는 해석적/푸리에 경로). 보류 유지.

## 2026-12-01 05:10 KST — Round 19: Z_m 비순환 분할 완전 분류(R42), 소수 교대 컷·2진 샌드위치 정리(R43), 3-블록 샌드위치 소거(R44), L≤160 예외 스케일링(R45)
- 한 일: origin/pm·agy-lopez-audit(`AUDIT_ROUND_CROSS` §2: `R38a` OK, `R36` 오프셋 버퍼 `[2M+1, 2M+45]` 정밀화)·agy-afford-general 확인; 컷 `ABA`/`BAB` 허용성 정정 및 4차 Gowers $U^3$ 항등식 유도; 모든 $m \ge 2$ 에 대해 $\mathbb{Z}_m$ 의 $(G_A,G_B)$-비순환 분할을 2-진 분할 트리 컷 역상으로 완전 분류(개수 $\frac{2}{3}(4^{v_2(m)}-1)$, 홀수 $m$ 전부 0, 균형 비순환은 홀짝뿐; Theorem R42, `e64 zm_classify`); 소수 교대 컷 $A_q$ 의 `ABBA=0, 7점=0`·내주 $\operatorname{ord}_q(2)$ 장벽 및 $A B^{m-1} A$ 2진 샌드위치 정리(SAT $\iff m=2^k$, $[1,L]$ 에서 $A_q$ 가 정확히 $L=3q$ 에서 UNSAT) 증명(Theorem R43); 보편 3-블록 샌드위치 이분법·교차 mod-4 홀수 중점 소거 증명 및 `p=0.50, L=80` 증인(`0/9` 중점 결손)·순수 샌드위치 전멸(`0/44`) 확인(Theorem R44, `e64 sandwich`); 증분 `Cadical153`+음부호 `ITotalizer` 로 6개 집합족 $L=64..160$ 의 푸리에/하이퍼그래프 간선 수 및 $r_{\mathrm{all}}, r_{\mathrm{int}}$ 정확 측정(`r_int ∈ {1..4}` 상수로 비율 $O(1/L)\to 0$) + 내부 절단 `R39` (`[2.25M, 3.75M]`) 검증(R45, `e64 scale_rstar`).
- 바뀐 등급: `R36`·`R38a` 교차 감사 반영; 신규 `R42` (PROVED-HUMAN), `R43` (PROVED-HUMAN), `R44` (PROVED-HUMAN + FINITE), `R45` (FINITE $L\le 160$ + PROVED-HUMAN 내부 절단 R39; 일반 다조각 혼합 배제는 OPEN).
- 남은 일: 내부 구간 $\mathsf{MP}_{\mathrm{int}}(\delta_{\mathrm{int}} \le 0.010)$ 의 일반 다조각 혼합(3-구역 공간 혼합 결손 변형) 배제 및 결정적 Sturmian 전이. 보류 유지.




## 2026-12-01 KST — Round 20 (Claude 재인수): 감사 수정 R36·R41, 균등성 가정판 MP(R46), 순환 들어올리기(R47), 결정적 균등 vs Bohr 수치(R48)
- 한 일: origin/pm KNOWN_RESULTS(6fe0b12) §F, agy-lopez-audit `AUDIT_ROUND3_CROSS` §2 확인; R36 M_m 공식 정수 정확 재계산(옛 공식 위반 A 24–26·B 37–39 → 고친 공식 0, 너비 w=4) 및 고친 모형 SAT 재실행(e65); R41 상단 O(1) 절단 소속 검사(18/11 → 0, e65); 잔여류판 MP 반례(소수 q>K Bohr 호 들어올리기, 정확 검증) 및 푸리에판 MP_unif 진술·증명 경로 4조각 정리; 순환 들어올리기 보조정리와 q≤199 정확 SAT 표(e67); QR·이차 Weyl·Bern·Kronecker 반원·Bohr 구멍·P5 의 L≤160 정확 r*(e66 rstar), 홀수 Z_m 균형 컷 ABBA 최소값 담금질(e66 zp).
- 바뀐 등급: R36·R41 감사 수정 반영(결론 불변); R42–R45 를 미감사로 표시; 신규 R46 (PROVED-HUMAN 반례 + OPEN 진술), R47 (PROVED-HUMAN 보조정리 + FINITE), R48 (FINITE/EMPIRICAL). sturm34 는 4번 방으로 넘김.
- 남은 일: MP_unif 약한 판의 S3/S4(홀수군 ABBA 하한 → 순서 가능 T 의 편향 하한), S1 세기형 제거 보조정리. 보류: 3구역 혼합 유한 배제.

## 2026-12-06 KST — Round 21: Beatty 분할 지형 (R49)
- 한 일: origin/pm KNOWN_RESULTS §G·§H, pm/scripts/wythoff.py 확인; 새 풀이기 e68(Decimal a, 지연 추이성 CEGAR, 20분 상한)로 PM 수치(φ, (3,4)) 재현 후 표본 a 9개 × Π₂/Π₃ × c ∈ {2.5,3,4} × M ∈ {16..256} 격자 54칸, b≈2 두 값에서 M = k/(b−2) (k ≤ 64) 깊은 조사.
- 바뀐 등급: 신규 R49 (FINITE). R46–R48 보류 표시.
- 결과: 생존 후보 없음; 일반 a 는 M₀ ≤ 256, b→2 에서 M₀ ≈ (16–36)/(b−2), 생존 순서는 순수 홀짝 분리.
- 남은 일: b=2+1/√800 로 법칙 확인, 큰 연분수 계수 a. 보류: MP 계열, 증명(4번 방).
