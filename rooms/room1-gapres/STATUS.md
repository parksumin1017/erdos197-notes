# room1-gapres STATUS
- 방/세션: 1번 방 (#197 GAP-RES) / 갱신: 2026-11-29 23:55 KST / 기준 main 커밋: fc6c74f392b48754a91ba31283149ea88984cd0c

## 1. 한 줄 요약
Kasel의 이중 팬 이론 ThFG(q, p; N)에서 홀수 간격 쌍이 모두 죽는다는 ODD-KILL을, 목표 영역 D 전체에서 매개변수 증명기로 증명했다. 단 "N이 충분히 클 때(문턱값 약 10⁴~10⁵)"에 한해서다. 문턱값을 없애는 'N ≥ N₁' 모드로 다시 까는 작업은 진행 중이고, high wing 쐐기와 N ∈ [141, 400)이 남아 있다.

## 2. 결과 표
| ID | 진술 (가정·범위 포함, 정확히) | 등급 | 근거 파일 | 재현 명령 |
|---|---|---|---|---|
| R1 | **ODD-KILL on D (점근).** 두 계열(N = 2M+15, N = 2M)과 256개 잉여류 (M mod 8, q mod 8, g mod 8, g 홀수) 모두에 대해 성립한다. D = {0.001 < q/N < 0.47, 0 ≤ g/N < 0.47 − q/N} \ COR (COR = {7q + 10g ≤ 2N})이고, D에 비율이 속하는 모든 쌍 (q, p = q + g)은 N ≥ N₀(점) 에서 ThFG(q, p; N)이 UNSAT이다. N₀는 그 점을 덮는 칸의 문턱값 S로 정해지며 칸 중앙 약 2~5×10⁴, 칸 가장자리 약 1.8~3.4×10⁵이다(겹침 폭에 반비례). 균일한 N₀는 유한하지만 계산하지 않았다. 덮개 검사는 열린 직사각형 합집합에 대한 정확 검사로, 빈틈 0이다. | PROVED-PROVER | data/fanstate.0, data/fanstate.1, data/fanstate_even.0, data/fanstate_even.1, code/exactcover.py, code/ladder3.py, code/fanprove3.py, docs/dyadic_descent.md | `python3 code/exactcover.py fanstate` 및 `... fanstate_even` (주: 스크립트에 경로 /home/claude/ca/e197가 하드코딩됨. 실행 전 code/·data/를 한 폴더에 두고 경로를 바꿔야 함) |
| R2 | **H-LAT on D (점근).** D에서 살아 있는 쌍은 8 \| g이다. R1에 Kasel의 Lemma PURE(반분 동형)를 세 번 적용해 얻는다. 범위는 R1과 같다. | PROVED-PROVER (Kasel Lemma PURE에 조건부) | code/hlatcover.py, docs/hlat_note.md, data/hlat_map.txt | `python3 code/hlatcover.py` |
| R3 | **2진 하강 정리.** 인증 영역에서 살아 있는 쌍은 2^{v₂(g)} > N/(N₀+2)를 만족한다. | PROVED-PROVER (R1, R2 및 PURE에 조건부) | docs/dyadic_descent.md | 문서 내 유도 |
| R4 | 날카로운 법칙 N/2^{v₂(g)} < 15. | CONJECTURE (M = 48, 64, 96에서 EMPIRICAL) | data/alive48.json, data/alive64.json, data/alive96.json, code/alive8.py | `python3 code/alive8.py` |
| R5 | **증명서 표본 검증 (점근 모드).** 기존 묶음 968건 중 964건 OK(거부 0, 시간 초과 4). 이번 추가분 25,352건 중 1,683건을 재생성·검사해 1,683건 OK(거부 0)였고, 전수 검증은 결정에 따라 중단했다. 띠 모서리 6/6 OK. RUP 단계는 code/rupc.c(rup_check.py를 C로 옮긴 것)로 돌렸고, 파이썬 검사기와의 교차검증은 손상 증명서 36/36, 무작위 CNF 400/400(수락 94, 거부 306)에서 판정이 일치했다. | CERTIFIED (검사한 칸·잉여류 사례에 한함) | data/certall_0.jsonl, data/certall_1.jsonl, data/certbatch0.log, data/certbatch1.log, data/certband_sample.log, data/rupc_crossval.log, data/rupc_fuzz.log, data/sample_certificate_t1.json.gz, code/certcheck.py, code/certgen.py, code/cert3.py, code/rupc.c | `RUPC=1 python3 code/certall.py 0 2`, `python3 code/rupc_crossval.py`, `python3 code/rupc_fuzz.py` (`gcc -O2 -o rupc code/rupc.c` 선행) |
| R6 | **유한 N 모드 'N ≥ N₁'.** 영역 {t ∈ cone, u(t) ≥ u₁}에서는 일차 부등식을 '모든 방향의 선형부 ≥ 0, 그리고 u = u₁ 꼭짓점에서 ≥ 0'으로 정확히 판정한다. 그래서 증명 한 번이 N ≥ 400(짝수 계열)/415(홀수 계열) 전체를 보장한다. 범위는 D* = {x ≥ 0, x + y < 0.54} \ COR(작은 N에서 p ≤ A = M+15이므로 상한 0.54)이고, 계열마다 초기 칸 48개 중 11개를 마쳐 증명 약 6,600건을 얻었다. 실패는 모두 쐐기 x ≤ 0.15, y ≥ 0.325에 있다. | PROVED-PROVER (부분, 마친 칸에 한함) | data/adapt_fanstate_0.jsonl, data/adapt_fanstate_even_0.jsonl, code/boundedregion.py, code/adaptfill.py | `python3 code/adaptfill.py fanstate 0 1` |
| R7 | R6 모드의 표본 증명서 336건 OK(거부 0). 독립 검사기에 같은 판정을 넣었고, 하한을 낮춰 주장하도록 조작한 증명서는 거부한다. M = 48의 실제 살아 있는 순서에 대입한 모형 검사(5 사례)에서 위반 0이다. | CERTIFIED (표본) / EMPIRICAL (모형 검사) | data/adapt_*.jsonl("certsample" 행), code/modelcheck_bounded.py, data/modelcheck_smart.log | `python3 code/modelcheck_bounded.py 48 8 48 nf 0.05,0.09,0.41,0.45` |
| R8 | **작은 N 전수 확인.** 홀수 계열 N = 15..139와 짝수 계열 N = 4..140에서, COR 밖의 모든 홀수 간격 쌍(0 ≤ q < p ≤ A = M+15, 총 79,717쌍)을 SAT로 판정했다. 홀수 간격인데도 살아 있는 쌍이 N ≤ 27(홀수 계열), N ≤ 42(짝수 계열)에 존재하며, 모두 p ≥ 0.76N이고 실제 순서로 직접 검증했다. N = 29..139(홀수 계열), 44..140(짝수 계열)에는 하나도 없다. | FINITE-UNSAT (UNSAT 쪽은 미인증, 살아 있는 쪽은 모형으로 검증) | data/smalln_odd_0_62.jsonl, data/smalln_even_1_70.jsonl, data/smalln_summary.txt, code/smalln.py | `python3 code/smalln.py odd 0 62`, `python3 code/smalln.py even 1 70` |
| R9 | p > N/2 쪽: M = 48, 56에서 0.43N ≤ p ≤ 0.65N인 홀수 간격 쌍은 모두 UNSAT이다. | FINITE-UNSAT | (실행 기록은 docs/dyadic_descent.md 서술; 별도 데이터 파일 없음) | code/fan.py의 `sat_fan` 루프 |
| R10 | 탑 정리 d = 3..7과 Prop W([M, 2M+5]는 M ≢ 2 mod 8일 때 불가능, 예외 M = 8, 16, 24). | 기존 세션 결과, 등급은 docs/case2_frontier.md 표기를 따름 | data/t3*.txt~t7*.txt, docs/case2_frontier.md | 문서 참조 |

크기 제외 파일: 없음(5MB 초과 파일 없음). 중간 상태 파일(holefill_*.jsonl은 state 파일에 병합됨, exact_unc_*.json, 작업 로그, *.bak)과 캐시(__pycache__), 바이너리(rupc 등)는 넣지 않았다. 참고로 sha256(fanstate.0) 앞 16자리는 a0253c28ec70c191이다.

## 3. 정의와 가정
- 이중 팬 이론 ThFG(q, p; N): 창 O = [1, N] 위의 전순서로 단조 3항 등차수열이 없어야 한다. 팬 단위 (2a + r) ≺ a (r ∈ {p, q}, a ≥ 1, 2a + r ≤ N). 공격자 범위 0 ≤ q < p ≤ A.
- 홀수 계열 N = 2M + 15, 짝수 계열 N = 2M, A = M + 15 (Kasel notes/66 §5 "F(N, A)" 형태). g = p − q.
- 잉여류: M = 8u + r_M, q = 8v + r_q, g = 8w + r_g (r_g 홀수), 매개변수 t = (u, v, w).
- 비율 좌표: x = q/N, y = g/N. 칸 = (x, y) 직사각형. "자유 g" 칸은 0 ≤ g < dN(상수 g 포함), "자유 q" 칸은 0 ≤ q < bN.
- 점근 모드: 칸 원뿔의 모든 비자유 광선 계수가 S 이상이면 UNSAT이다. S는 증명서에서 독립 검사기가 다시 계산한다.
- 유한 N 모드: 영역 {t ∈ cone, u ≥ u₁}. u₁ = 25는 N ≥ 400(짝수) / 415(홀수)에 해당한다.
- D(이 방, 점근 결과), D*(이 방, 확장 영역, x + y < 0.54). 다른 방에서 "열린 영역"을 2p ≤ N − 7 등으로 정의했다면 상한이 다를 수 있다. 이 방 상한은 A/N = 1/2 + 15/N을 덮기 위해 0.54로 잡았다.
- "덮개 %": 격자 요약(hlatcover.py, 0.01 격자점 중 모든 잉여류가 덮인 비율)과 정확 검사(exactcover.py, 조각 단위)는 다른 척도다. 100%라는 주장은 정확 검사 기준이다.
- Kasel의 Lemma PURE, COR(Theorem S1), ODD-KILL/H-LAT 정의는 notes/77, notes/84를 따른다. 밀도, ω 개념은 이 방에서 쓰지 않았다.

## 4. 철회·막다른 길
- Case 1을 독립 정리로 주장했던 것은 철회했다(RETRACTED). Kasel의 Cor. HSPLIT와 비둘기집 논법에서 곧바로 따라 나오기 때문이다.
- 무작위 집합 실험은 Lopez의 Theorem RS를 그대로 되풀이한 것이었다. 다시 하지 말 것.
- "D 100%"를 모든 N에 대한 진술로 읽으면 안 된다. 문턱값이 약 10⁴~10⁵이다(§8 Q1).
- 증명서 25,352건 전수 검증은 13시간 규모라 표본(1,683건, 전부 OK)에서 중단했다.
- 증명서 생성기(cert3.py)를 개선 이전 사본으로 쓰면 새 증명이 재현되지 않는다. 점 선택(SMART)을 이식한 판을 쓸 것.
- 0.12 이상의 큰 칸은 유한 N 모드에서 성공률이 급락한다(0.18: 1/12). 시도하지 말 것.
- N < 415 전체를 단순 SAT로 덮는 것은 134만 쌍이라 불가능하다. 증분 방식으로도 대략 N⁵ 이상으로 늘어난다.

## 5. 지금 실행 중인 작업
- 작업: 유한 N 모드 적응형 채우기 `adaptfill.py`(두 계열, 각 1 프로세스, 칸 단위로 이어하기 가능).
- 예상 종료: 쐐기 칸이 느려 10시간 이상. 세션이 끝나면 멈출 수 있다.
- 결과가 나오면: R6의 범위가 넓어진다(PROVED-PROVER, N ≥ 400/415). 쐐기가 풀리고 N ∈ [141, 400)이 메워지면 R1이 "N ≥ 141에서 D* 전체"로 바뀌고, R8과 합쳐 "N ≥ 44(짝수)/29(홀수)에서 D* 전체"라는 모든 N 진술 후보가 된다.

## 6. 다음 태스크 제안 (우선순위순, 최대 3개)
1. **high wing 쐐기(x ≤ 0.15, y ≥ 0.325)를 유한 N 모드에서 증명하기.**
   - 목표: 씨앗 점 구성(g 분수 배, p 기준 씨앗)과 칸 모양(대각 칸)을 바꿔 0.04 칸 성공률을 50%에서 90% 이상으로 올린다.
   - 산출물: 쐐기를 덮는 칸 목록과 표본 증명서.
   - 중단 기준: 씨앗 변형 3종을 시험해도 0.025 칸에서 60% 미만이면 중단한다.
   - 자기 평가: 모든 N ≥ 400에 대한 매개변수 진술로 이어진다.
2. **N ∈ [141, 400) 메우기.**
   - 목표: N 범위를 묶은 다면체 모드로 칸 0.02~0.04를 깔고, 남는 작은 칸만 해당 N의 해당 잉여류 쌍을 SAT로 확인한다.
   - 산출물: 구간별 칸 목록과 SAT 기록.
   - 중단 기준: 남는 SAT 쌍이 10⁶을 넘으면 중단한다.
   - 자기 평가: 유한 구간이지만, 1과 R8을 합치면 모든 N 진술을 완성하는 마지막 조각이다.
3. **D* 나머지 칸 완료와 정확 덮개 검사.**
   - 목표: adaptfill을 끝까지 돌리고 exactcover(DOMAIN=star)로 빈틈 0을 확인한 뒤 표본 증명서를 늘린다.
   - 산출물: 새 state와 검사 로그.
   - 중단 기준: 실패가 쐐기 밖에서 생기면 1번으로 되돌린다.
   - 자기 평가: 매개변수 전체(N ≥ 400/415)에 대한 진술로 이어진다.

## 7. 다른 방과의 접점
- 받아야 할 것:
  - Case 2 조립을 맡은 방에서 GAP-RES가 실제로 필요로 하는 N 범위와 영역(특히 p의 상한 A, q = 0 포함 여부)을 확정받아야 한다.
  - Lean 변환 방이 있다면 rupc 대신 신뢰할 RUP/DRAT 검사기 정책을 받아야 한다.
- 줄 수 있는 것:
  - 매개변수 증명기(ladder3, fanprove3)와 유한 N 모드(boundedregion), 독립 검사기(certcheck)와 C RUP 검사기.
  - 작은 N 전수 데이터(R8), 그리고 홀수 간격 쌍이 작은 창에서 실제로 살아 있다는 사실(ODD-KILL은 N ≤ 42에서 거짓).

## 8. PM 질문 답변

**Q1. D 100%의 정확한 진술.**
- 진술: 두 계열과 256개 잉여류 모두에 대해, 비율 (q/N, g/N)이 D에 속하고 g가 홀수인 모든 쌍은 N ≥ N₀에서 ThFG가 UNSAT이다(R1). D = {0.001 < q/N < 0.47, 0 ≤ g/N < 0.47 − q/N}에서 COR {7q + 10g ≤ 2N}을 뺀 영역이다.
- 가정: Kasel의 이론 정의, 그리고 증명기 구현의 건전성(표본 증명서 검사로 뒷받침).
- 오차항: 각 칸의 증명은 비자유 광선 계수가 S 이상인 이동된 원뿔에서만 성립한다. 그래서 N₀는 점마다 다르고, 칸 경계에 가까울수록 커진다(대략 16 · 4 · S · scale · w/(2δ), δ는 칸 경계까지의 비율 거리). 표본에서 N₀는 칸 중앙 2~5×10⁴, 가장자리 1.8~3.4×10⁵였다. 덮개가 유한하므로 균일한 N₀가 존재하지만 계산하지 않았다.
- D 밖: q < 0.001N과 p ≥ 0.47N은 포함되지 않는다.
- main의 82.5%와의 차이: main(fc6c74f)은 Lemma PURE로 H-LAT 영역을 처음 계산했을 때의 격자 요약값이다. 그 뒤 로컬 커밋 7개(푸시 안 함)에 걸쳐 띠 닫기로 84.7%, 두 띠와 high wing으로 100%(격자), 이음새 패치로 정확 검사 빈틈 0이 됐다. 82.5%는 격자 척도이고 100%는 정확 검사 척도라는 차이도 있다.

**Q2. Case 2 조립에서 GAP-N6a/GAP-RES는 "모든 N"인가 "충분히 큰 N"인가.**
- 판독: 충분히 큰 척도, 즉 유한 개 예외를 허용하는 꼬리 성질로 쓰인다.
- 근거 1, notes/50-assembly.md §0: Case 1과 Case 2가 "infinitely many" 블록이나 "presence diverges"로 나뉜다.
- 근거 2, 같은 문서 N1/T-PIN 행: "fixed pair + infinitely many disjoint UNSAT windows ⟹ not permutable".
- 근거 3, §2b: "GAP-J-schema large-M = GAP-N6a verbatim". 작은 M은 별도로 Theorem J-BOOT가 맡는다(§2c, 12 ≤ M ≤ 32는 무조건).
- 근거 4, §2d: 요구 정리가 "infinite disjoint system of forced fresh payments ... forever"를 만든다.
- 근거 5, 같은 문서 GAP-N6a 행: "CI(m) core fires for ALL m (bal ≥ 16; const ≥ 48)". 명시된 하한이 있는 꼬리 형태다.
- 단, notes/84 §0은 GAP-RES를 "uniformly in the window length"로 서술한다. 소비처가 필요로 하는 것은 꼬리이고, 분류 자체는 균일하게 서술된다는 것이 내 판독이다.
- 결론: 조립에 필요한 것이 "어떤 M₀ 이상에서"라면 N ≈ 500~10⁴ 중간 구간 작업은 논리적으로 필수가 아니다. 유한한 N₀가 존재한다는 사실(R1)로 충분하다. 다만 Kasel 문서가 쓰는 J-BOOT 같은 경계 상수(M ≥ 12, 48 등)와 이어 붙이려면 명시적 N₀가 필요할 수 있다. 그 경우 R6과 R8로 이음매를 만들 수 있다. 조립 방의 확인이 필요하다.

**Q3. 문턱값 N₀ ≈ 3,000~11,000의 출처와 낮출 여지.**
- 출처:
  - 이 값은 부등식별로 직접 계산한 문턱값이다. 각 부등식 f = c₀ + c·t ≥ 0에 대해 u₀ = −c₀ · scale / minᵢ(c·Rᵢ)이다.
  - c₀ < 0은 명명된 점들의 상수 오프셋(창 끝 상수 15, 앵커 −q, −p, 씨앗 ±2, 잉여 r ≤ 7의 조합)에서 나온다.
  - minᵢ(c·Rᵢ)가 작은 것은 칸 모서리 광선이 어떤 비교식의 영점선에 가까울 때다(기하학적).
  - 점근 증명서 방식(이동된 원뿔)은 여기에 칸 겹침 폭 w/(2δ) 배를 더 곱하므로 가장자리 문턱값이 10⁵대가 된다.
  - 또 작은 N에서는 A/N = 1/2 + 15/N이라 영역 상한이 O(1/N)만큼 움직인다(0.54 상한의 이유).
- 낮출 여지: 있다. 실제로 R6의 유한 N 모드가 문턱값을 없앴다. 영역을 {u ≥ u₁}로 잡으면 꼭짓점 판정만 하면 되고, N ≥ 400에서 무작위 표본 16건 중 15건이 0.08 칸으로 증명된다. N ∈ [144, 400]으로 묶으면 칸 0.04에서 9/12, 0.02에서 10/12였다. 남은 장애는 high wing 쐐기다. 해석적으로 S를 크게 낮추는 것은 상수 오프셋이 본질적이라 어렵다고 본다.

**Q4. BB(6) 작업 혼입 여부.**
- 이 방의 작업 폴더(/home/claude/ca/e197)와 저장소에는 BB(6) 자료가 없다. 검색해서 확인했다. data에서 걸린 "bb6"은 sha 해시 안의 우연한 부분 문자열이다.
- 같은 작업 공간의 별도 폴더 /home/claude/bb/에 11월 27일자 BB(6) holdout 70273 작업(가속 시뮬레이터, 보고서 bb6_70273_report.md)이 있는데, 이번 커밋에서는 제외했다. 채팅방 이름은 그 이전 작업에서 남은 것으로 보인다.
