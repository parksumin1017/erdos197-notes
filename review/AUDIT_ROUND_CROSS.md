# AUDIT_ROUND_CROSS — 미감사 최신 핵심 정리 3건 적대적 교차 감사 (AGY-2)

- **작성:** AGY-2 (감사·형식화·Lopez 최전선 방), 브랜치 `agy-lopez-audit`
- **독립 재현 스크립트:** [`review/code/audit_round_cross.py`](code/audit_round_cross.py) (실행 결과: [`review/code/audit_round_cross_results.json`](code/audit_round_cross_results.json))
- **독립 검증 도구:** CaDiCaL 1.5.3 lazy transitivity + 독립 순방향 RUP 검증기([`common_audit.py`](code/common_audit.py) / [`rup_check_fast.c`](code/rup_check_fast.c), SAT 위조 증명 거부 자가시험 포함) + 독립 선형순서 검증기 `verify_order()` + 정확 유리수 행렬 산술(`fractions.Fraction`).
- **타 방 원문 참조(읽기 전용):** `origin/room4-cex:rooms/room4-cex/{STATUS.md, lemma_drafts.md, code/r4_alt.py, code/r6_*.py}`, `origin/room3-cover:rooms/room3-cover/{STATUS.md, NOTES.md §23, export/theoremC.py, code/e60_*, code/e61_*}`, `origin/agy-afford-general:{STATUS.md, docs/OUTSIDE_CORNER_REPORT.md, scripts/outside_corner/*}`.

---

## 0. 종합 교차 감사 결과표

| 항목 | 대상 브랜치 / 출처 | 원 주장 등급 | 감사 판정 | 발견된 틈·반례 요약 | 감사 후 확정 등급 | 재현 명령 |
|---|---|---|---|---|---|---|
| **1A. `R44` (`rot8b`의 `Cor. 3` 밖)** | `origin/room4-cex` (`lemma_drafts.md` §3.0, `r6_cor3check.py`) | `MACHINE-EXACT` ($h\le 22, q\in\{4,8\}$) | **OK (일반화 증명 가능)** | `r6_cor3check.py`는 $h\le 22, q\in\{4,8\}$만 유한 확인했으나, `rot8b`의 7개 내부 완전체 셀 구조로 **모든 $q\ge 1, r\bmod q$에서 예외 수 $\ge \lfloor(2^{1/8}-1)2^h/\operatorname{lcm}(q,4)\rfloor - 3 = \Omega_q(2^h)\to\infty$**가 모든 $h$에 대해 엄밀 성립함 확인. | **`PROVED-HUMAN`** (전 $h$, 전 $q$) | `python3 review/code/audit_round_cross.py` |
| **1B. `Theorem R47` (`W-H` 조건부 `rot8b` 비순열성)** | `origin/room4-cex` (`lemma_drafts.md` §3.3–3.4) | `PROVED-HUMAN` (modulo `W-H`) | **보완필요** (경계 서술 2건, 결론·핵심 논증은 건전) | (1) $r\in\{1,2,3\}$의 차트 상은 $(N,2N]$이 아니라 **$[N, 2N-1]$**($u=2N$ 결손 → `W-H`의 상단 완전 포함 요구를 만족하려면 $N'=2^{h-2}-1$ 평행축소를 명시해야 함). (2) $h=9$($N=128$)에서 이산 반올림으로 구멍 폭 `0.1308 > 0.13` 발생($h\ge 10$ 즉 $N\ge 256$에서는 $\le 0.1280 < 0.13$). 반례·위상 예외·`tiny_bottom` 침범은 0건, 최선 2개 clear 클래스의 여유는 실제로 $\ge 1/16 = 0.0625$($\gg 0.03$). | **`PROVED-HUMAN`** (modulo `W-H`, $N'=2^{h-2}-1$ 및 $h\ge 10$ 보정 후) | `python3 review/code/audit_round_cross.py` |
| **2A. `Theorem R36` (`rand34` → `W_dom(M)` 환원)** | `origin/room3-cover` (`NOTES.md` §23.1, `e60_rand34_prob.py`) | `PROVED-HUMAN` (modulo `W_dom` 확률 하계) | **보완필요** (증명 틈 2건 발견, 깔끔한 수정 경로 존재) | (1) **상단 옥타브 $O_{t+1}$ 진입 첫 점 틈:** $O_{t+1}$ 진입 직후 유일 차트 점 $v_{k^*}\in[2^{t+1}+1, 2^{t+1}+50]$는 $U_{t+1}\in\{0,1,2\}$로부터 거리 $<50$이므로 다수팀 포함 확률이 **`0.6667`($=2/3 < 0.713$)**까지 하락(55개 오프셋 중 18개에서 `0.713` 위반). 단, 바로 다음 점 $v_{k^*+1}=v_{k^*}+50$부터는 항상 정확히 50보이므로 **단일 진입점 1개만** $W_{\text{dom}}(M)$에서 제거/하향($2/3$)하면 닫힘. (2) **회전 구멍 "최악 위치" 미증명:** 구멍 위치에 대한 단조성은 미증명; 정확한 $\varepsilon=1/12$ 기준 고정 잔여류 $t\equiv t_0\pmod{48}$(소유자 블록 주기 24) 선택으로 단조성 가정을 완전 제거 가능(코드의 근사 문자열 `'0.083333'`은 24주기당 $4\times 10^{-6}$ 표류). | **`PROVED-HUMAN`** (modulo `W_dom` 확률 하계, 위 2건 보정 조건) | `python3 review/code/audit_round_cross.py` |
| **2B. `Theorem R38a` (`sturm34` 유리 보폭 7개 패턴 무한 순서)** | `origin/room3-cover` (`NOTES.md` §23.3, `e61_sturm34_param.py`) | `PROVED-HUMAN` | **OK** | 7개 주기 패턴 전부(`mod3_01`, `mod4_01`, `mod4_012`, `mod4_013`, `mod5_012`, `mod5_014`, `mod5_013`)의 $v_2$+LSB-역순서 대수 증명 완결 확인(짝·홀 혼합 AP, $x=2$ 경계, 앵커 0/1 누락 없음) + **$X=500$ 전수 `verify_order()` 7/7 PASS** + 음성 대조군 `[2,24]` `CERTIFIED` UNSAT. $\gamma=1/4, 3/4$에서 유효 $\psi_0$($0,1\in P$) 전수 포괄 확인. | **`PROVED-HUMAN`** | `python3 review/code/audit_round_cross.py` |
| **3A. AGY-4 명제 1 (무리수 Beatty/Sturmian/Kronecker 회피)** | `origin/agy-afford-general` (`OUTSIDE_CORNER_REPORT.md` §1.2) | `PROVED-HUMAN` | **OK** | 무리수 $\alpha$, 고정 $d\ge 1 \implies \{d\alpha\}\notin\mathbb{Q}$; 구간 $I$와 여집합 모두 공집합 아닌 열린 호 포함 → 무리 회전 최소성·콤팩트성으로 균일 유계 런 $L_A(d), L_B(d)<\infty$ 성립. `Cor. 3` 및 `T1~T5` 점근 회피 무결. | **`PROVED-HUMAN`** | `python3 review/code/audit_round_cross.py` |
| **3B. AGY-4 명제 2 (`shrink_arc` 회피)** | `origin/agy-afford-general` (`OUTSIDE_CORNER_REPORT.md` §1.2, `common_colourings.py`) | `PROVED-HUMAN` | **보완필요** (미세 경계 지수 오기 1건) | 블록 경계 $2^t$ 접합 시 $O_{t-1}$ 끝 호(폭 $\le M/m(t-1)$)와 $O_t$ 첫 호(폭 $\le M/m(t)$)가 합쳐지면 비율 상계는 $2^{2M/m(t)}$가 아니라 **$2^{M/m(t-1)+M/m(t)} \le 2^{2M/m(t-1)}$**($M=\max(\rho,1-\rho)$). 일반 위상에서 $2^{2M/m(t)}$를 초과 가능하나(구현의 $\phi_t=\{t\varphi\}$는 $t\le 5000$에서 0건), $m(t)\to\infty$이면 여전히 $\to 1$로 결론은 유지. | **`PROVED-HUMAN`** ($m(t-1)$ 보정 후) | `python3 review/code/audit_round_cross.py` |
| **3C. AGY-4 명제 3 (`decay_sparse` 회피)** | `origin/agy-afford-general` (`OUTSIDE_CORNER_REPORT.md` §1.2, `common_colourings.py`) | `PROVED-HUMAN` | **보완필요** (구현-정리 괴리 + **실제 공명 반례 발견**) | (1) 구현 `q2_decay_sparse`는 $k(t)=16t$ 사용(정리는 $\lfloor 2^{t/2}\rfloor$). (2) **적대적 감사에서 실제 공명 결함 발견:** 구현의 "무리 흔들림" `jitter = ((j*PHI + t*sqrt(2))%1)*0.6*step`가 **$t=19$($O_{19}$), $d=13, r=1$에서 304개 점 중 0개 적중**(`counts=[38, 0, 38, 27, 10, 39, 4, 35, 33, 4, 38, 14, 24]`)을 일으켜 **블록 전체 비율 `2.0000` 단색 런(`524291..1048568`)**을 생성! 정리의 "무리 흔들림 → 균등 도달" 문구도 미증명 비형식 표현임. **1줄 결정적 수정:** $L_t=\lfloor\frac{1}{4}\ln(2^{t/2})\rfloor$, $M_t=\operatorname{lcm}(1\dots L_t)\mid s_t$, $x_j=2^t+1+j(s_t+1)$로 대체하면 모든 고정 $d$에 대해 공명 없이 비율 $1+O(d/2^{t/2})\to 1$ 엄밀 증명 가능. | **`PROVED-HUMAN`** (결정적 `lcm`-보폭으로 교체 후; 현 원문은 미완) | `python3 review/code/audit_round_cross.py` |
| **3D. AGY-4 핵심 집게(Pincer) SAT 재현 (`kron_021` & `meso_sqrt`)** | `origin/agy-afford-general` (`OUTSIDE_CORNER_REPORT.md` §4, `exp6`/`exp7`) | `SAT-EVIDENCE` | **OK (RUP 인증 격상)** | AGY-4의 `_PooledOrderSolver`가 아닌 독립 lazy solver + RUP 검증기 + `verify_order()`로 양 팀 전수 재현 성공: `kron_021` A·B는 `Π128(O8)` **CERTIFIED UNSAT**(RUP 15,715 / 31,424줄) · 2-앵커 `[80,320]` **SAT(검증완료)**; `meso_sqrt` A·B는 정확 쌍대로 `Π128(O8)` **SAT(검증완료)** · 2-앵커 `[80,320]` **CERTIFIED UNSAT**(RUP 88,721 / 159,715줄). | **`CERTIFIED`** (표본 유한 인스턴스) / **`SAT-EVIDENCE`** (무한 성향) | `python3 review/code/audit_round_cross.py` |

---

## 1. 상세 감사 기록 — Target 1: Room 4 `R44` & `R47` (`origin/room4-cex`)

### 1.1 `R44`: `rot8b`는 모든 $h$, 모든 법 $q \ge 1$에서 `Cor. 3` 밖 (`OK`, `PROVED-HUMAN` 승격 가능)
- **원 주장 및 틈 확인:** `r6_cor3check.py`는 $q \in \{4, 8\}$, $h \le 22$에서만 최소 예외 수를 계산했다.
- **모든 $h \ge 6$ 및 모든 법 $q \ge 1$에 대한 엄밀 증명:**
  `r4_alt.py`의 `rot8b`는 블록 $O_h = (2^h, 2^{h+1}]$을 $K \in \{8, 9\}$개의 $\log_2$-폭 $1/8$ 셀(첫·끝 부분셀, 내부 완전체 셀 최소 7개)로 분할한다. $h \ge 6$이면 모든 완전체 내부 셀의 정수 길이는 $\ge (2^{1/8}-1)2^h \approx 0.0905\cdot 2^h > 5.79 > 4$이므로 `cell(x+4) > cur`는 각 경계에서 정확히 1회만 발동하고, `cur`는 경계마다 정확히 1 증가해 7개 완전체 내부 셀의 소수 잉여류는 연속 7개 값 $c_0-1, \dots, c_0-7 \pmod 4$를 밟는다.
  - 따라서 모든 잉여류 $c \in \{0,1,2,3\} \pmod 4$는 매 블록 $O_h$에서 **최소 1개의 완전체 내부 셀**에서 소수 팀에 전속되고, **최소 5개의 완전체 내부 셀**에서 다수 팀에 전속된다.
  - 임의의 법 $q \ge 1$과 $r \bmod q$에 대해 $L = \operatorname{lcm}(q, 4)$라 두면, $(r \bmod q)$는 해당 완전체 내부 셀 안에서 최소 $\lfloor(2^{1/8}-1)2^h / L\rfloor - 3 = \Omega_q(2^h) \to \infty$개의 소수 원소와 다수 원소를 모두 가진다.
  - **독립 검산 ($O_{18}$, $q \in \{1,2,3,4,5,6,7,8,12,16,32\}$):** 모든 $q$에서 실제 최소 예외 수가 해석 하계를 여유 있게 상회(`q=4`: 14,324 $\ge$ 5,928; `q=8`: 7,162 $\ge$ 2,962; `q=3`: 21,845 $\ge$ 1,974; `q=16`: 3,581 $\ge$ 1,479; `q=32`: 1,790 $\ge$ 738).

### 1.2 `Theorem R47`: `Conjecture W-H(8, 20, 0.03, 0.13, 0.36)` 조건부 `rot8b` 비순열성 (`보완필요`)
- **검증 통과 항목:**
  1. **앵커 $z \in [8, 20]$ 존재성:** `rot8b` 양 팀·전 4개 잉여류(8/8)에서 직접 확인:
     `A_r0:[14,18,19,20]`, `A_r1:[17,18,19]`, `A_r2:[11,16,17]`, `A_r3:[15,19,20]`, `B_r0:[11,12,16]`, `B_r1:[10,11,14,15]`, `B_r2:[9,13,14,19]`, `B_r3:[8,11,12,13,17]`.
  2. **비둘기집·여유 상수·근정수 황금위상 점검:** $h = 9\dots 10000$ 전수 해석 점검에서 $8\theta_h$가 정수에 $10^{-4}$ 이내로 접근하는 13개 근정수 위상($h=323, 646, 969, \dots$)을 포함해 모든 $h$에서 clear 클래스는 최소 2개 존재하며, **최선 2개 clear 클래스의 경계 여유는 항상 $\ge 1/16 - O(2^{-h}) = 0.0625 - O(2^{-h}) \gg 0.03$**이다(실측 $h=9\dots 18$: 최선 2개 최소 여유 `0.0715`, 전체 clear 클래스 최소 여유 `0.0339`, 구멍 개수 $\le 2$, 구멍 간격 $\ge 0.3724 > 0.36$).
  3. **`tiny_bottom` 단일 결손 침범 없음:** `r6_clear.py`가 따로 추적했던 단일 건너뜀(`b-a <= 0.01`)이 clear 클래스의 $(N', N'\cdot 2^{0.03})$ 또는 $(2N'\cdot 2^{-0.03}, 2N']$ 내부에 침범한 사례는 $h=9\dots 18$에서 **0건**(`tiny_inside_clear_margin = []`).
  4. **독립 SAT + RUP 재현 및 음성 대조군:**
     - `h=9, r=0, B, z=11` (clear): **CERTIFIED UNSAT** (`n=96`, RUP 56,213줄)
     - `h=9, r=2, B, z=9` (spoiled, 음성 대조군): **SAT + `verify_order()` PASS** (`n=95`)
     - `h=10, r=0, A, z=14` (clear): **CERTIFIED UNSAT** (`n=197`, RUP 251,925줄)
     - `h=10, r=1, A, z=17` (spoiled, 음성 대조군): **SAT + `verify_order()` PASS** (`n=192`)
- **발견된 서술 틈 2건 (보완 필요):**
  1. **차트 끝점 불일치 ($r \in \{1, 2, 3\}$):** $v = 4u + r \in (2^h, 2^{h+1}]$ ($N = 2^{h-2}$)의 차트 상은 $r=0$일 때만 $(N, 2N]$이고, $r \in \{1, 2, 3\}$일 때는 **$[N, 2N - 1]$**로서 $u = 2N$이 빠진다. `W-H`는 상단 $(2N \cdot 2^{-\delta}, 2N]$의 **완전 포함**을 요구하므로(끝점 1개 누락에 민감), 원문의 "$N \approx 2^h/4$ (up to the boundary values)"만으로는 불충분하다. **수정:** $r \in \{1,2,3\}$에서는 $N' := 2^{h-2} - 1$로 택해 $(N', 2N'] = [N, 2N-2] \subseteq [N, 2N-1]$을 완전 포함시키면 $O(2^{-h})$ 이동만 생기며 엄밀히 닫힌다.
  2. **소척도 폭 초과 ($h = 9$):** $N'=127$($h=9$)에서 단일 셀의 이산 덮개 폭이 `0.1308 > 0.13`으로 `w = 0.13`을 미세하게 초과한다. $h \ge 10$ ($N' \ge 255$, 즉 `W-H`의 $N_0 = 256$ 영역)에서는 최대 폭 `0.1280 <= 0.13`으로 모든 가설이 성립하므로, 증명에서 "$h \ge h_0$ (이산 반올림 오차 $\le 0.005$가 흡수되는 충분한 높이)"를 명시해야 한다.

---

## 2. 상세 감사 기록 — Target 2: AGY-3 `R36` & `R38a` (`origin/room3-cover`)

### 2.1 `Theorem R36`: `rand34` → `W_dom(M)` 환원 (`보완필요`)
- **검증 통과 항목:**
  - 4-상태 갱신 마르코프 연쇄 $P$의 정확 유리수 거듭제곱 재검산: $(P^{50})_{s,0} \in [0.285072, 0.286285]$ (`NOTES.md` §23.1과 소수 6자리 완전 일치).
  - 결정적 구멍 앵커 쌍 $(1535, 1585) \subseteq A$ ($O_{10}$) 및 $(2170, 2220) \subseteq B$ ($O_{11}$) 확인.
- **적대적 감사에서 발견된 증명 틈 2건:**
  1. **상단 옥타브 $O_{t+1}$ 진입 직후 경계점의 조건부 확률 하락:**
     `NOTES.md` §23.1은 "블록 첫 두 점을 버려 $v_1 \ge 2^t + 53$으로 만들면 $O_t$ 안에서 항상 거리 $\ge 50$"이라 서술했지만, 2-옥타브 창 $[M, 4M]$이 소수 블록 $O_t$에서 다수 블록 $O_{t+1} = (2^{t+1}, 2^{t+2}]$로 넘어갈 때 **$O_{t+1}$은 독립 초기 오프셋 $U_{t+1} \sim \operatorname{Unif}\{0, 1, 2\}$로 리셋**된다.
     - 오프셋 $d = v - (2^{t+1} + 1) \in \{0, \dots, 54\}$에 대해 정확 확률 $p(d) = \frac{1}{3}\sum_{u\in\{0,1,2\}, u\le d} (P^{d-u})_{0,0}$를 계산한 결과, **55개 오프셋 중 18개에서 다수팀 포함 확률 $1 - p(d) < 0.713$ 위반**이 발생하며, 특히 $d \in \{0, 1, 2, 4, 5, 8\}$에서 **$1 - p(d) = 2/3 \approx 0.666667 < 0.713$**까지 하락한다(소수 블록 진입 시에도 15개 오프셋에서 $p(d) < 0.285$, 최저 $1/6$ at $d=3$).
     - **정확한 구조 진단 및 깔끔한 수정:** $v_{k^*} \in [2^{t+1}+1, 2^{t+1}+50]$는 구간 길이가 50이고 보폭이 $q=50$이므로 **정확히 1개 점**뿐이며, 바로 다음 점 $v_{k^*+1} = v_{k^*} + 50$은 과거 상태 $\mathcal{F}_{v_{k^*}}$로부터 **정확히 50보 뒤**이므로 조건부 확률이 즉시 $(P^{50})_{s,0} \in [0.285072, 0.286285]$로 복귀한다! 따라서 $W_{\text{dom}}(M)$ 정의에서 옥타브 경계 $2M$ 직후의 **단일 진입점 1개만 확률 $2/3$으로 낮추거나 결정적으로 삭제**하면 순차 단조 결합이 100% 엄밀하게 복원된다.
  2. **회전 구멍 "최악 위치(worst-case position)" 미증명 가정 + 부동소수 표류:**
     원문은 구멍을 $[2M\cdot 2^{-1/12}, 2M]$으로 옮긴 모형이 모든 구멍 위치의 확률 하계라고 암묵 가정했으나, $\mathbb{P}(\Sigma(W)\text{ UNSAT})$가 구멍 위치에 대해 상단에서 최소화된다는 정리는 증명되지 않았다.
     - **깔끔한 수정:** 정확한 $\varepsilon = 1/12$ (보폭 $\varepsilon/2 = 1/24$)를 쓰면 소유자 블록 기준 주기 24(전체 블록 $t$ 기준 주기 **48**)로 구멍 위치가 정확히 반복되므로, 보렐-칸텔리 부분수열을 **고정 잔여류 $t \equiv t_0 \pmod{48}$**로 제한하면 구멍이 단일 고정 위치 $[\phi_0, \phi_0 + 1/12)$에 고정되어 "최악 위치" 가정이 완전히 불필요해진다. (주의: 코드의 `'const:0.083333'`은 24주기당 $24 \times 0.083333/2 = 0.999996$으로 표류하므로, 정리 서술에서는 정확한 유리수 $\varepsilon = 1/12$를 명시해야 한다.)

### 2.2 `Theorem R38a`: `sturm34` 유리 보폭 7개 패턴 무한 순서 (`OK`, `PROVED-HUMAN`)
- **4줄 $v_2$ 순서 증명 (`mod4_012` / `mod4_013`) 전수 대수 감사:**
  - `mod4_012` ($x \ge 2, x \not\equiv 3 \pmod 4$): 짝수 계층($-v_2(x)$, 동률 LSB-역순서) $\prec$ $1\bmod 4$ 계층($-v_2(x-1)$, 동률 LSB-역순서).
    - $x=2$ 경계: $2x=4 \prec 2$ ($v_2(4)=2 > 1$), $2x-1=3 \notin P$ (공허).
    - 짝·홀 혼합 3-AP $(a,b,c)$: $a,c$ 짝수·$b$ 홀수 $\implies b$가 후행 계층(최후); $a,c \equiv 1 \pmod 4 \implies a+c \equiv 2 \pmod 4 \implies b$ 홀수 $\implies 3\bmod 4\notin P$이므로 $b \equiv 1\pmod 4$이며 $a-1 \ge 4 > 0$인 양의 짝수 3-AP $(a-1,b-1,c-1)$로 환원; 반대 홀짝 $a,c$는 합이 홀수여서 불가능.
  - `mod4_013` ($x \ge 2, x \not\equiv 2 \pmod 4$): 홀수 계층($x \ge 3$, $x-1 \ge 2 > 0$, $-v_2(x-1)$) $\prec$ $0\bmod 4$ 계층($-v_2(x)$). $x=2 \notin P$, 모든 앵커·3-AP 대칭 성립.
  - 나머지 5개 패턴(`mod3_01`, `mod4_01`, `mod5_014`, `mod5_013`, `mod5_012`의 $x=2$ 단독 $u=0$ 처리 및 `mod5_013` 올림 항등식 $2(2k_b+1)=4k_b+2$) 모두 빈틈 없음 확인.
- **독립 전수 검산 ($X = 500$):** 7개 패턴 전부에 대해 생성된 선형순서가 `[2, 500]` 위의 **모든 3-AP와 모든 앵커 0/1 제약**을 통과함을 `verify_order()`로 확인(7/7 PASS). 음성 대조군 `[2, 24]`(3 mod 4 추가)은 **CERTIFIED UNSAT**.
- **유효 $\psi_0$ ($0, 1 \in P$) 포괄 점검:** $\gamma \in \{1/4, 3/4\}$에서 가능한 유효 잔여 집합은 정확히 `{(0,1), (0,1,2), (0,1,3)}`뿐으로 `R38a`의 "모든 유효 $\psi_0$ 포괄" 주장이 정확히 성립함을 확인($\gamma=1/3, 1/5, 2/5$에서는 밀도 1 또는 4/5인 UNSAT 위상 구간도 공존하지만, 특이 패턴이 양의 측도 위상 구간에서 실현되므로 균일 상한 $X_0$ 부재 따름정리는 100% 성립).

---

## 3. 상세 감사 기록 — Target 3: AGY-4 명제 1–3 및 집게 SAT (`origin/agy-afford-general`)

### 3.1 명제 1 (무리수 Beatty / Sturmian / Kronecker): **OK (`PROVED-HUMAN`)**
- 명제 진술이 $I \subset [0, 1)$을 **구간**($0 < |I| < 1$)으로 명시하므로, $I$와 $[0,1)\setminus I$가 모두 공집합 아닌 열린 호를 포함한다. $\alpha \notin \mathbb{Q}, d \ge 1 \implies \theta_d = \{d\alpha\} \notin \mathbb{Q}$이므로 원환 $\mathbb{T}$ 위 무리 회전의 최소성·콤팩트성에 의해 임의의 초기 위상에서 양 집합의 연속 체류 길이가 상수 $L_A(d), L_B(d) < \infty$로 균일 유계다. 누락 가정 없음.

### 3.2 명제 2 (`shrink_arc`): **보완필요 (블록 경계 접합 지수 미세 오기)**
- 블록 $O_{t-1}$에서는 $m = m(t-1)$, 블록 $O_t$에서는 $m = m(t)$이므로, 경계 $2^t$를 가로지르는 단색 런(예: $O_{t-1}$ 끝 $B$-호와 $O_t$ 첫 $B$-호 접합)의 최대 $\log_2$-폭은 $M/m(t-1) + M/m(t)$ ($M = \max(\rho, 1-\rho)$)이다.
- 따라서 명제 2 (3)의 상계 $2^{2\max(\rho,1-\rho)/m(t)}$는 일반 위상에서 성립하지 않으며 **$2^{\max(\rho,1-\rho)(1/m(t-1)+1/m(t))} \le 2^{2\max(\rho,1-\rho)/m(t-1)}$**로 수정해야 한다(단조 증가 $m(t)\to\infty$ 가정 하에 여전히 $\to 1$이므로 정리의 결론과 모든 따름명제는 불변; 구현 `col_shrinking_arc`의 황금 위상 $\phi_t=\{t\varphi\}$ 자체는 $t\le 5000$에서 우연히 $2^{2M/t}$ 초과 0건).

### 3.3 명제 3 (`decay_sparse`): **보완필요 (구현-정리 괴리 + 실제 공명 반례 발견)**
1. **구현-정리 괴리:** 보고서 본문도 괄호로 인정했듯, 구현 `col_decaying_sparse`는 $k(t) = 16t$를 쓰는 반면 명제는 $k(t) = \lfloor 2^{t/2}\rfloor$를 가정한다.
2. **적대적 감사에서 발견한 실제 공명 반례 (`t = 19, d = 13, r = 1`):**
   구현의 무리 흔들림 `pos = lo + int(j*step + ((j*PHI + t*sqrt(2))%1)*0.6*step)`를 $H=20$까지 전수 검사한 결과, **$O_{19}$ ($k=304$, `step = 1724.6316`)에서 법 `d = 13`의 잉여류 분포가 `[38, 0, 38, 27, 10, 39, 4, 35, 33, 4, 38, 14, 24]`로 붕괴하며 `r = 1 (mod 13)`에 단 1개의 소수 점도 배치되지 않았다!**
   - 결과적으로 팀 $B$는 $O_{19} \cap (1 \bmod 13)$에서 **`524,291`부터 `1,048,568`까지 블록 전체(곱셈 비율 `2.0000`)가 완전 단색**이 되어 `T1`·`Cor. 3` 임계에 직접 걸린다(무작위 균등이면 확률 $(12/13)^{304} \approx 2.7 \times 10^{-11}$, 즉 `step`·`0.6*step`·`PHI` 사이의 결정적 법-13 공명).
   - 명제 3 원문도 "무리 흔들림(모든 고정 잉여류 $r\bmod d$에 균등 도달)"을 구체 공식·증명 없이 서술했으므로 그대로는 `PROVED-HUMAN`으로 승격 불가하다.
3. **1줄 결정적 수정 (완전 증명 가능):**
   무리 흔들림 대신 $L_t := \lfloor \frac{1}{4}\ln(2^{t/2}) \rfloor \to \infty$, $M_t := \operatorname{lcm}(1, 2, \dots, L_t) = e^{(1+o(1))L_t} \ll 2^{t/4}$, $s_t := M_t \lfloor 2^{t/2}/M_t \rfloor$로 두고
   $$x_j := 2^t + 1 + j(s_t + 1) \qquad \big(0 \le j < \lfloor 2^t / (s_t + 1) \rfloor\big)$$
   으로 배치하면, 모든 고정 $d$에 대해 $L_t \ge d$인 순간부터 $d \mid s_t \implies x_j \equiv 2^t + 1 + j \pmod d$가 되어 **모든 잉여류 $r \bmod d$가 정확히 매 $d$보마다 1회씩 적중**한다(독립 검산 $t=20, k=1000, d\le 6$: 최대 공백 비율 `1.00097 ~ 1.00584`, 공명 0).

### 3.4 핵심 집게(Pincer) SAT 표본 독립 재현: **OK (`CERTIFIED` 유한 인스턴스)**
AGY-4의 `_PooledOrderSolver`를 일절 쓰지 않고, AGY-2의 독립 lazy-transitivity 인코더(`Cadical153`) + 독립 RUP 검증기(`rup_check`) + 독립 `verify_order()`로 `kron_021`과 `meso_sqrt`의 양 팀(총 8개 인스턴스)을 전수 재현했다.

| 색칠 족 | 팀 | `Π128` on $O_8 = (256, 512]$ | 2-앵커 `[80, 320]` (`anchors=(0,1)`) |
|---|---|---|---|
| **`kron_021`** | **A** | **CERTIFIED UNSAT** (`n=129`, RUP 15,715줄) | **SAT + `verify_order()` PASS** (`a=1, n=121`) |
| **`kron_021`** | **B** | **CERTIFIED UNSAT** (`n=127`, RUP 31,424줄) | **SAT + `verify_order()` PASS** (`a=3, n=122`) |
| **`meso_sqrt`** | **A** | **SAT + `verify_order()` PASS** (`n=132`) | **CERTIFIED UNSAT** (`a=12, n=119`, RUP 88,721줄) |
| **`meso_sqrt`** | **B** | **SAT + `verify_order()` PASS** (`n=124`) | **CERTIFIED UNSAT** (`a=8, n=124`, RUP 159,715줄) |

AGY-4 보고서 표 3의 쌍대 집게 현상(`kron_021`은 `Π128`에 죽고 2-앵커 생존; `meso_sqrt`는 2-앵커에 죽고 `Π128` 생존)은 독립 인코더와 독립 RUP/선형순서 검증기로 **100% 재현·인증**되었다.
