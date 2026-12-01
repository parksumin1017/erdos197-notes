# AUDIT_ROUND3_CROSS — 최신 3대 돌파구 적대적 교차 감사 보고서 (AGY-2 Round 3)

- **감사 담당:** AGY-2 (감사·인증·Lopez 최전선 방), 브랜치 `agy-lopez-audit`
- **감사 대상:**
  1. **Target 1 (`origin/agy-afford-general` `c9facbf`):** AGY-4 Round 2 `B1` (공선 감김수 핵 정리 1 & 따름정리 1a) 및 `B3` (비공선 3-반사점 전이)
  2. **Target 2 (`origin/room3-cover` `8b8a632`):** AGY-3 Round 18 `R36` 보강 및 `Theorem R39`·`Lemma R40`·`Theorem R41`
  3. **Target 3 (`origin/room1-gapres` `c344286`):** Room 1 Round 3 `R11` & `R13` (`ODD-KILL` $T \setminus \mathrm{COR}$ 점근 덮개 및 잔여 분류)
- **독립 재현 스크립트:** [`review/code/audit_round3_cross.py`](code/audit_round3_cross.py) (결과 JSON: [`review/code/audit_round3_cross_results.json`](code/audit_round3_cross_results.json))
- **단일 재현 명령:** `python3 review/code/audit_round3_cross.py` (실행시간 ~18초, 순수 Python + PySAT + 독립 C99/Python RUP 검증기)

---

## 0. 총괄 요약표 (`pm/KNOWN_RESULTS.md` 승격 판정)

| 항목 | 대상 출처 | 판정 | 발견된 틈·반례 | `pm/KNOWN_RESULTS.md` 승격 권고안 | 재현 명령 |
|---|---|---|---|---|---|
| **AGY-4 `B1` (정리 1 & 따름정리 1a)** | `origin/agy-afford-general` `c9facbf` (`docs/PINCER_ANALYSIS_REPORT.md` §1) | **`OK`** | 논리 결함 0건. **핵심 보강 확인:** 제2종 3-AP $(r_1, r_2, p=2r_2-r_1)$ ($r_1<r_2 \in R, p \in S(\alpha)$)에 대해 무감김 선형성으로 $w(p) = 2w(r_2)-w(r_1) = 0$이 자동 성립하므로, 별도의 $X_0(R) > 2\max R$ 가정 없이도 $w(x)>0$ 조건만으로 $2r_2-r_1 \notin P$가 **자동 배제**됨(2줄 비고 추가 권고). | **`PROVED-HUMAN` 즉시 승격 가능** (여집합 $B$ 및 전체 $R \cup P$ 무-3-AP 비고 병기) | `python3 review/code/audit_round3_cross.py` |
| **AGY-4 `B3` (비공선 반사점 전이)** | `origin/agy-afford-general` `c9facbf` (`docs/PINCER_ANALYSIS_REPORT.md` §2) | **`OK`** | $(64, 256]$ 독립 재현 완비: `kron_invphi` A (`{2,4}` SAT vs `{2,4,5}` UNSAT, RUP `3,211`줄), `kron_sqrt2` A (`{1,3,5}` 공선 SAT vs `{1,3,5,6}` UNSAT, RUP `3,303`줄). | 유한 창 전이 명제로 **`CERTIFIED` 승격 가능** (점근 일반화는 `SAT-EVIDENCE` 유지) | `python3 review/code/audit_round3_cross.py` |
| **AGY-3 `R36` (R18 보강본)** | `origin/room3-cover` `8b8a632` (`NOTES.md` §24.1) | **`보완필요`** | (1) `mod 48` 위상($A: t \equiv 3$, $B: t \equiv 26 \pmod{48} \implies \varphi = 11/12$)은 **정확히 해결됨**. (2) **상단 이음매 상수 오프셋 버그 잔존:** $M_m = \lceil(2^{t_m}+53-f_X)/50\rceil$에서 $f_X \in \{1535, 2170\}$ 상수항 때문에 $2^{t_m+1}$ 이음매가 $2M_m$이 아니라 **$k \approx 2M_m + 27\text{–}41$**에 위치함 → $(2M_m+2, 2M_m+41]$의 **25~39개 격자점이 여전히 소수파 구멍 $H_{t_m}$($p=0$)에 잔류**하며 진짜 $O_{t_m+1}$ 진입점도 드롭되지 않음. (2줄 수정식 제시) | $M_m := \lceil \lfloor(2^{t_m+1}-f_X)/50\rfloor / 2 \rceil$ 및 구멍 하단 $-20$ 여유 반영 시 **`PROVED-HUMAN` 승격** | `python3 review/code/audit_round3_cross.py` |
| **AGY-3 `Theorem R39`** (`MP` $\implies$ `rand34` a.s. 비순열) | `origin/room3-cover` `8b8a632` (`NOTES.md` §24.2) | **`OK`** (단 `R36` 이음매 수정 전제) | 전 4개 $(r,s) \in \{0,1\}^2$ 경우에서 $\bmod 8$·홀짝·범위·쌍별 서로소·$2a-e \notin \{b, 2b-a\}$·모순 사슬 $c \prec b \prec 2a-e \prec a$ 및 Chernoff 상수(`0.03222 < 0.0325 < 0.03494`, `0.035 < 0.03813`) 전수 성립. | `Conjecture MP(0.713, δ ≤ 0.018)` 조건부 함의 정리로 **`PROVED-HUMAN` 승격 가능** (`R36` 수정 병기) | `python3 review/code/audit_round3_cross.py` |
| **AGY-3 `Lemma R40`** (`ABBA`/`BAAB`, 7점 절단, $P_5$) | `origin/room3-cover` `8b8a632` (`NOTES.md` §24.3) | **`OK`** | `[1,6] < [7,12]` 절단 RUP 인증 UNSAT(`81`줄), 밀도 $4/5$ $P_5$ (`1<0<3<2 mod 5`) `[1..300]` (`n=240`) `verify_order()` 통과 및 홀짝 편향 정확히 `0.0000`. | **`PROVED-HUMAN` 즉시 승격 가능** | `python3 review/code/audit_round3_cross.py` |
| **AGY-3 `Theorem R41`** (`sturm34` $q=1$ 거시 소거) | `origin/room3-cover` `8b8a632` (`NOTES.md` §24.4) | **`보완필요`** | 원주 호 측도 $\ge \theta/2 = 0.14784$ 및 $\psi$-소거 쌍 밀도 $1 - \frac{3}{2}\theta = 0.55647$는 $a\theta+\psi \in \mathbb{Z}$ 경계 위상 포함 전 $\psi \in [0,1)$에서 **100% 엄밀**. 단, **$O_{t+2}$ 상단 경계 침범 누락:** $M=2^t$에서 $i \in (4M-f_X, 4M]$이면 $f_X+i \in O_{t+2}$(다시 소수파 옥타브!)로 넘어가 $S_{\mathrm{comp}}(\psi) \cap X = \emptyset$이 됨($M=512$, Team A에서 12개 위배점 실측). | $W_1, W_2$ 상단을 각각 $2M-f_X, 4M-f_X$로 $O(1)$-절단하면 밀도 불변으로 **`PROVED-HUMAN` 조건부 함의 승격** | `python3 review/code/audit_round3_cross.py` |
| **Room 1 `R11` & `R13`** (`ODD-KILL` $T \setminus \mathrm{COR}$ 덮개) | `origin/room1-gapres` `c344286` (`STATUS.md`, `exactcover.py`) | **`오류` (`R13(b)`·`exactcover.py`) / `보완필요` (`R11`·`R13(a)`) / `OK` (`R13(c)`)** | **`exactcover.py`가 `fanprove3.py`의 광선 반올림 `eff(z) = round(2*scale*z)/(2*scale)`(`scale=200`, 격자 `0.0025`)을 누락함:**<br>1. **`R13(b)` 거짓(`오류`):** `asym_fanstate_even`의 `b = 0.5005` 셀이 `eff(0.5005) = 0.5000`으로 반올림되어 $x_t \ge 0.5000$을 전혀 덮지 못함(반례: $N=48{,}000 > 42{,}000, q=24{,}001, p=24{,}002 \le A=24{,}015$).<br>2. **`R11` 이음매 핀치(`보완필요`):** 내부 2차원 면적 구멍은 `0`개이나, `ov=0.001 < 0.0025` 때문에 $y_t=0.0100$ 등 **1차원 반올림 경계선**(`eff(0.011)=0.0100=eff(0.010)`)에서 열린 원뿔 합집합이 끊김.<br>3. **`R13(a)`(`보완필요`):** 잔여류 `(7,1,1)`에서 $A-q=21 \ge 17$이므로 $g \in \{1,9,\mathbf{17}\}$이며, `(4,7,1)` 1개는 `eff(b)=0.495`까지만 덮임.<br>4. **`R13(c)`(`OK`):** $q=0$ 모서리 32개 잔여류 정확. | **승격 보류.** `exactcover.py`에 `eff()` 반영, 겹침폭 $\ge 0.005$ 패치, 짝수 STALL에 `b=0.5025`(또는 `scale>=1000`) 재실행 및 `R13(a)` $g=17$ 정정 필요. | `python3 review/code/audit_round3_cross.py` |

---

## 1. Target 1 상세 감사 — AGY-4 Round 2 `B1` & `B3` (`origin/agy-afford-general` `c9facbf`)

### 1.1 정리 1 (`B1`: 공선 감김수 핵 정리) 줄 단위 적대적 점검

대상 문서: `origin/agy-afford-general:docs/PINCER_ANALYSIS_REPORT.md` §1 (`Theorem 1` & `Corollary 1a`).

1. **퇴화 경우($(p,q)=(0,0)$, $|R|=1$, $R=\emptyset$) 및 $\alpha \notin \mathbb{Q}$ 사용 위치:**
   - $R \ne \emptyset$일 때 $pr + qN(r) + c = 0$과 $(p,q,c) \ne (0,0,0)$에서 만약 $p=q=0$이면 $r_1 \in R$을 대입해 $c = 0$이 되어 $(p,q,c)=(0,0,0)$ 모순이다. 따라서 $R \ne \emptyset$이면 자동으로 $(p,q) \ne (0,0)$이다. ($R = \emptyset$인 자명한 경우만 $(p,q)=(1,0), c=0$처럼 $(p,q) \ne (0,0)$으로 명시 선택하면 된다.)
   - $|R| = 1$ ($R = \{r_1\}$)이면 단일 선형방정식 $pr_1 + qN(r_1) + c = 0$이므로 무수히 많은 정수해(예: $(p,q,c) = (1, 0, -r_1)$)가 존재해 $|R| \le 2$ 공선성 주장이 예외 없이 성립한다.
   - **무리수성($\alpha \notin \mathbb{Q}$)의 정확한 사용처:** Step 1의 핵심 식
     $$w(x) = \varepsilon\bigl((p + q\alpha)x - q u(x) + c\bigr)$$
     에서 기울기 $\beta := \varepsilon(p + q\alpha) \ne 0$을 보장하는 유일하고 필수적인 단계가 바로 $(p,q) \in \mathbb{Z}^2 \setminus \{(0,0)\}$와 $\alpha \notin \mathbb{Q} \implies p + q\alpha \ne 0$이다. 그 결과 유계항 $|-\varepsilon q u(x) + \varepsilon c| < \frac{1}{2}|q| + |c|$를 넘어 유한 절단점 $X_0(R)$ 이후 모든 $x \ge X_0(R)$에서 $w(x) \ge 1$이 강제된다.

2. **제2종 반사 3-AP ($r_1 < r_2 \in R, p = 2r_2 - r_1 \in P$)와 $X_0(R) > 2\max R$ 필요 여부 — 놀라운 대수적 자동 배제 확인:**
   - 질문: 증명 본문은 $\Sigma(P, R)$의 두 제약(앵커 강제 $y = 2x - r \prec x$ 및 $P$ 내부 3-AP)만 다루는데, 전체 집합 $R \cup P$에서 $R \prec P$로 둘 때 두 반사점 $r_1 < r_2 \in R$과 $p \in P$가 이루는 **제2종 3-AP $(r_1, r_2, 2r_2 - r_1)$**을 막으려면 $X_0(R) > 2\max R$을 추가 가정해야 하는가?
   - **결론: 추가 가정이 전혀 필요 없다 ($w(x) > 0$ 조건이 자동으로 $2r_2 - r_1$을 배제함!).**
   - **증명:** $r_1 < r_2 \in R \subset S(\alpha)$이고 $p := 2r_2 - r_1$이라 하자.
     - 만약 $p \notin S(\alpha)$이면 $P \subset S(\alpha)$이므로 자명하게 $p \notin P$이다.
     - 만약 $p \in S(\alpha)$이면 세 점 $(r_1, r_2, p)$는 **세 점 모두 $S(\alpha)$에 속하는 3-AP**($r_1 + p = 2r_2$)를 이룬다! 따라서 정리 1의 Step 3(무감김 선형성: $u(r_1) + u(p) - 2u(r_2) \in (-1, 1) \cap \mathbb{Z} = \{0\} \implies N(r_1) + N(p) = 2N(r_2)$)이 그대로 적용되어
       $$w(p) = 2w(r_2) - w(r_1) = 2\cdot 0 - 0 = \mathbf{0}$$
       이 된다!
     - 그런데 $X_0(R)$의 정의는 모든 $x \in S(\alpha) \cap [X_0(R), \infty)$에서 **$w(x) \ge 1 > 0$**이 되게 잡는 것이므로, $w(r) = 0$인 $r \in R$뿐 아니라 $S(\alpha)$에 속하는 모든 $p = 2r_2 - r_1$도 $w(p) = 0$ 때문에 **반드시 $p < X_0(R)$을 만족하여 $P$에서 자동 탈락**한다!
   - **적대적 수치 실증 (`audit_round3_cross.py`):** 작은 무리수 $\alpha = (\sqrt{2}-1)/17 \approx 0.024365$에서 $R = \{1, 2, \dots, 10\} \subset S(\alpha)$($N(r)=0$ 공선)을 잡으면 $p = 2\cdot 10 - 1 = 19$는 실제로 $19\alpha \approx 0.4629 < 1/2$이어서 $19 \in S(\alpha)$이지만, $w(19) = N(19) = 0$이므로 $X_0(R) = \lceil 1/\alpha \rceil = 42 > 19$에 의해 자동 제외되며, `parity_split_order(R) + ord_P` 전체가 `[1..191]`에서 무-3-AP임을 `verify_order()`로 직접 검증했다. (이 3줄짜리 비고를 정리 1 뒤에 덧붙이면 $\Sigma(P, R)$ SAT를 넘어 "$R$ 위의 임의의 무-3-AP 순서를 앞에 붙인 $R \cup P$ 전체의 무-3-AP 순열성"으로 정리가 한 단계 더 강해진다.)

3. **여집합 $B = \{x \in \mathbb{Z}^+ : \{x\alpha\} \in [1/2, 1)\}$ 경계점 $\{x\alpha\} = 1/2$ 점검:**
   - $x \in \mathbb{Z}^+$에 대해 $\{x\alpha\} = 1/2 \iff x\alpha = k + \frac{1}{2} \iff \alpha = \frac{2k+1}{2x} \in \mathbb{Q}$이다. 따라서 **무리수 $\alpha \notin \mathbb{Q}$에서는 어떤 양의 정수 $x \ge 1$에서도 $\{x\alpha\} = 1/2$이 절대 발생할 수 없다** ("반정수 유리배수"는 곧 유리수이므로 무리수 가정과 모순).
   - 모든 $x \in B$에서 $x\alpha = N(x) + \frac{1}{2} + u_B(x)$ ($u_B(x) \in (0, 1/2)$)로 쓰면, $a + c = 2b$ 및 $y + r = 2x$ 양변에서 상수항 $\frac{1}{2} + \frac{1}{2} = 2\cdot \frac{1}{2}$이 정확히 상쇄되어 $N(a) + N(c) = 2N(b)$ 및 $N(y) + N(r) = 2N(x)$가 $A = S(\alpha)$와 한 글자도 다르지 않게 성립한다.

4. **따름정리 1a 명시 공식 250쌍 전수 검산:**
   - 차트 $x = f + qi$ ($f \in S(\alpha), g = f+q \in S(\alpha)$)에서 $u_0 = \{f\alpha\} \in (0, 1/2)$, $\alpha' = \{q\alpha\} \in (0, 1)$, $u_1 = \{u_0 + \alpha'\} \in (0, 1/2)$:
     - **$N(1) = 0$ 경우:** $u_0 + \alpha' = u_1 < 1/2 \implies 0 < \alpha' < 1/2$. 따라서 $I_0 = \lceil 1/\alpha' \rceil \ge 3$이고, $i \ge I_0$에서 $u_0 + i\alpha' > 0 + 1 = 1 \implies w(i) = N(i) \ge 1$.
     - **$N(1) = 1$ 경우:** $u_0 + \alpha' = 1 + u_1 \ge 1 \implies \alpha' > 1 - u_0 > 1/2 \implies 0 < 1 - \alpha' < 1/2$. 따라서 $I_0 = \lceil 2/(1 - \alpha') \rceil \ge 5$이고, $i \ge I_0$에서 $w(i) = i - N(i) = i(1 - \alpha') - u_0 + u_i > 2 - \frac{1}{2} + 0 = 1.5 \implies w(i) \ge 2 \ge 1$.
   - `audit_round3_cross.py`에서 6개 무리수(작은 $\alpha$ 포함), 본집합 $A$ 및 여집합 $B$ 양쪽을 아우르는 무작위·적대적 $(f, q, \alpha)$ **250쌍**(`max I_0 = 724`)에 대해 $w(i) > 0$뿐 아니라 `{0, 1} + ord_P` 및 `{1, 0} + ord_P` 전체의 무-3-AP를 `verify_order()`로 전수 통과했다.

### 1.2 `B3` 비공선 반사점 전이 독립 재현 및 RUP 인증

창 $(M, 4M]$ ($M = 64$)에서 독립 인코더 `solve_and_certify`로 재현·인증한 결과:

| 사례 | $\alpha$ | 반사점 $R$ | 공선 여부 | $|P|$ | 결과 | 검증/인증 내역 |
|---|---|---|---|---:|---|---|
| 음성 대조군 $S_1$ | — | $S_1 \cap [2, 64]$ (`|R|=10`) | — | 34 | **SAT** | `verify_order()` **PASS** |
| `kron_invphi` A | $1/\varphi$ | `{2, 4}` | 공선 ($|R|=2$) | 97 | **SAT** | `verify_order()` + 전체 $R \cup P$ 순서 **PASS** |
| `kron_invphi` A | $1/\varphi$ | `{2, 4, 5}` | 비공선 ($N=(1,2,3)$) | 97 | **UNSAT** | `cnf=17,245`, **독립 RUP 인증 `3,211`줄 PASS** (`CERTIFIED`) |
| `kron_sqrt2` A | $\sqrt{2}-1$ | `{1, 3, 5}` | **공선** ($N=(0,1,2)$, $w=x-2N-1$) | 96 | **SAT** | `verify_order()` + 전체 $R \cup P$ 순서 **PASS** |
| `kron_sqrt2` A | $\sqrt{2}-1$ | `{1, 3, 5, 6}` | 비공선 ($N(6)=2$) | 96 | **UNSAT** | `cnf=11,492`, **독립 RUP 인증 `3,303`줄 PASS** (`CERTIFIED`) |

---

## 2. Target 2 상세 감사 — AGY-3 Round 18 `R36` 보강 및 `R39`–`R41` (`origin/room3-cover` `8b8a632`)

### 2.1 `R36` (R18 보강본) 최종 판정: **`보완필요` (1건 해결, 상단 이음매 상수 오프셋 버그 1건 발견 + 2줄 수정식)**

대상 문서: `origin/room3-cover:rooms/room3-cover/NOTES.md` §24.1 (`Theorem R36 (Strengthened)`).

1. **해결 확인 — `mod 48` 구멍 위상 고정 (`OK`):**
   - 정확한 유리수 회전폭 $\varepsilon = 1/12$ (팀당 옥타브 증분 $1/24$)에서 $t=6$ 초기 상태 $(\varphi_A, \varphi_B) = (0, 1/2)$로부터:
     - $B$ 소수파(짝수 $t \ge 6$): $\varphi_B(t) = \frac{1}{2} + \frac{t-6}{48} \equiv \frac{t+18}{48} \pmod 1 \implies t \equiv 26 \pmod{48}$에서 정확히 $\frac{44}{48} = \frac{11}{12}$.
     - $A$ 소수파(홀수 $t \ge 7$): $\varphi_A(t) = \frac{t-7}{48} \pmod 1 \implies t \equiv 3 \pmod{48}$ ($t \ge 51$)에서 정확히 $\frac{44}{48} = \frac{11}{12}$.
   - R2에서 지적한 "회전 구멍의 비단조성으로 인한 최악 위치 가정 불가" 틈은 이 부분수열 고정으로 **완벽히 닫혔다**.

2. **신규 적발 — $M_m$ 정의식의 상수 오프셋으로 인한 상단 이음매 불일치 (`보완필요`):**
   - R18 증명문은 $M_m := \lceil (2^{t_m} + 53 - f_X)/50 \rceil$로 두고 "$f_X / 2^{t_m} = o(1)$이므로 $v_{2M_m}$이 $2^{t_m+1}$의 $O(1)$ 스텝 안에 놓여 $\{2M_m+1, 2M_m+2\}$만 버리면 된다"고 주장했다.
   - **산술 검산 반례:** $2^{t_m} + 53 - f_X = 50 M_m - r_0$ ($r_0 \in \{0,\dots,49\}$)를 두 배 하면
     $$2^{t_m+1} = 100 M_m + 2f_X - 106 - 2r_0 = f_X + 50\cdot\left(2M_m + \frac{f_X - 106 - 2r_0}{50}\right)$$
     이다! $f_X / 2^{t_m}$은 비율로는 $o(1)$이지만 **절대 차트 인덱스 단위로는 $(f_X - 106)/50$이라는 소멸하지 않는 양의 상수 이동**을 만든다:
     - **Team A ($f_A = 1535, t_1 = 51$):** $2M_1 = 90{,}071{,}992{,}547{,}352$인데 $O_{51}$의 마지막 차트 인덱스는 $k_{\mathrm{last}} = 90{,}071{,}992{,}547{,}379 = 2M_1 + \mathbf{27}$이다! 즉 $W_{\mathrm{dom}}$이 **다수파 상단 옥타브 $W_2$($p = 0.713$)로 간주하는 $k \in [2M_1+3, 2M_1+27]$의 25개 점이 실제로는 소수파 구멍 $H_{51} = [2^{51+11/12}, 2^{52}]$ 내부에 놓여 조건부 확률이 $0.713$이 아니라 정확히 $\mathbf{0}$**이다! 게다가 진짜 $O_{52}$ 진입점 $k^* = 2M_1 + 28$은 $\{2M_1+1, 2M_1+2\}$ 드롭 구간을 완전히 비껴간다.
     - **Team B ($f_B = 2170, t_1 = 26$):** $2M_1 = 2{,}684{,}270$, $k_{\mathrm{last}} = 2{,}684{,}311 = 2M_1 + \mathbf{41}$이어서 **$[2M_1+3, 2M_1+41]$의 39개 점이 구멍 $H_{26}$($p=0$)에 속한다!**
   - **정확한 2줄 수정식 (`audit_round3_cross.py` 검증 완료):**
     $M_m$을 하단 경계 $2^{t_m}$ 대신 **상단 이음매 $2^{t_m+1}$에 맞춰** 정의하면 된다:
     $$K_m := \left\lfloor \frac{2^{t_m+1} - f_X}{50} \right\rfloor, \qquad M_m := \left\lceil \frac{K_m}{2} \right\rceil.$$
     그러면 (i) $f_X \ge 1535$이므로 하단은 $v_{M_m} = f_X + 50 M_m \ge \frac{1}{2}(2^{t_m+1} + f_X - 49) > 2^{t_m} + 742 \ge 2^{t_m} + 53$을 자동 만족하고, (ii) 상단은 $2M_m \in \{K_m, K_m+1\}$이므로 $\{2M_m+1, 2M_m+2\}$를 버린 모든 $k \ge 2M_m + 3 \ge K_m + 3$에서 $v_k \ge 2^{t_m+1} + 101 > 2^{t_m+1} + 53$이 되어 $O_{t_m+1}$ 경계로부터 정확히 $\ge 50$ 이상 떨어지며, (iii) 구멍 하단만 $\bigl[\lceil M_m 2^{11/12}\rceil - 20,\, 2M_m\bigr]$로 상수 20칸 넓히면 결합 지배가 전 구간에서 무결하게 성립한다(구멍 폭 변화 $O(1/M_m)$이므로 `R39` 상수 불변).

### 2.2 `Theorem R39` (`MP(0.713, δ ≤ 0.018)` $\implies$ `rand34` a.s. 비순열) 줄 단위 감사: **`OK`**

대상 문서: `origin/room3-cover:rooms/room3-cover/NOTES.md` §24.2.

1. **아핀 동형성 및 경계 반올림 점검 (Step 1):**
   - $W_2 = W_{\mathrm{dom}}(M) \cap (2M+2, 4M]$는 길이 $2M-2$인 구간 위의 독립 `Bernoulli(0.713)` 부분집합이다.
   - 홀수 등차부분격자: $x \equiv 3 \pmod 4$, $2M+2 < x \le 4M$. $2M+2$는 짝수이므로 경계 손실이 없고, $x = 4\lceil M/2\rceil + 4(j-1) + 3$ ($j \in [1, \lfloor M/2\rfloor]$) 아핀 사상으로 $[1, \lfloor M/2\rfloor]$ 위의 독립 `Bernoulli(0.713)`와 정확히 3-AP 보존 전단사 동형이다. 또한 $j \bmod 2$가 정확히 $x \bmod 8 \in \{3, 7\}$로 대응한다.
   - 짝수 등차부분격자: $x \equiv 2 \pmod 4$, $2M+2 < x \le 4M$. $M$이 짝수면 $2M+2 \equiv 2 \pmod 4$가 제외되고 $4M \equiv 0 \pmod 4$여서 원소 수는 $M/2 - 1$, $M$이 홀수면 $2M+2 \equiv 0 \pmod 4$이고 $4M \equiv 2 \pmod 4$가 포함되므로 원소 수는 $(M-1)/2 = \lceil M/2\rceil - 1$이다. 두 경우 모두 $[1, \lceil M/2\rceil - 1]$ (길이 $M/2 - O(1)$) 위의 독립 `Bernoulli(0.713)`와 정확히 아핀 동형이며 $j \bmod 2 \leftrightarrow x \bmod 8 \in \{2, 6\}$이다.

2. **전 4개 $(r, s) \in \{0,1\}^2$ 경우 대수·조합 검산 (Steps 2–3):**
   - $(r=0, e=1, \text{base}=3)$ 및 $(r=1, e=0, \text{base}=2)$, $s \in \{0,1\}$ 전 경우에 대해:
     - $a \in [1.2M, 2M]$, $a \equiv r \pmod 2 \implies 2a - e \in [2.4M - 1, 4M] \subset (2M+2, 4M]$ ($M \ge 10$), $2a - e \equiv 3-r = \text{base} \pmod 4$, 홀짝은 $(2a-e) \equiv e = 1-r \pmod 2$.
     - $b \in (2M+2, 2M + a/2]$, $b \equiv r_{\mathrm{early}} \pmod 8 \implies c = 2b - a$는 $c - b = b - a \ge 2M + 3 - 2M = 3 > 0$이므로 $a < b < c$, 상한은 $c \le 2(2M + a/2) - a = 4M$이므로 $c \in (2M+2, 4M]$.
     - 홀짝 분리: $b \equiv \text{base} \equiv 1 - r \pmod 2$인 반면 $c = 2b - a \equiv -a \equiv r \pmod 2$이므로 **$b$와 $c$는 항상 반대 홀짝성**을 가진다. 따라서 $b_1 \ne b_2 \implies b_1 \ne b_2, c_1 \ne c_2$이고 홀짝이 달라 $b_i \ne c_j$이므로 모든 쌍 $\{b, 2b-a\}$가 **완전 쌍별 서로소**다.
     - $2a - e$ 회피: $2a - e \equiv r_{\mathrm{late}} \not\equiv r_{\mathrm{early}} \equiv b \pmod 8$이므로 $2a - e \ne b$, 홀짝이 $1-r \ne r$이므로 $2a - e \ne c = 2b - a$.
     - 모순 사슬: $b \in W_2^{\mathrm{early}}(r), 2a-e \in W_2^{\mathrm{late}}(r) \implies b \prec 2a-e$; 앵커 $e \in \{0,1\}$에 의해 $2a-e \prec a$; 만약 $c \prec b$이면 $c \prec b \prec 2a-e \prec a$가 되어 $(a, b, c)$가 역방향 단조 3-AP $(c \prec b \prec a)$를 형성해 모순! 따라서 모든 생존 쌍에서 $b \prec c$가 강제된다.

3. **Chernoff 상수 및 `mod 48` 구멍 양립성:**
   - $W_1 \cap [1.2M, 2M]$ 유효 길이 계수: $0.8 - (2 - 2^{11/12}) = \mathbf{0.687749}$ (본문 `0.6878`은 소수 넷째 자리 반올림이나, 정확한 값으로 계산해도 $\frac{0.687749}{4} \times 0.285 \times 0.713 = \mathbf{0.034939} > 0.0325$로 여유가 충분함).
   - 쌍 기댓값 계수: $\frac{0.6}{8} \times 0.713^2 = \mathbf{0.038128} > 0.035$.
   - 예외 집합 상한: $|D| \le 4\delta\lfloor M/2\rfloor + \delta(2M-2) + O(1)$ (그리고 $B_{\mathrm{par}}$가 $1.43M$ 대신 $2M$ 전체를 쓰더라도 $(2 + 2\cdot 0.36)\times 0.018 = 0.049$가 아니라, 본문처럼 $|W_2| \le 1.43M$ 집중 사상 위에서 $0.715\delta M + 1.07\delta M$이거나 설령 분모를 $2M$으로 잡아도 $(2 + 0.72)\cdot \text{subsector}$ 계산에서 $1.43\delta M + 0.36\delta M = 1.79\delta M \le \mathbf{0.03222}M < 0.0325M < 0.035M$). 구체적으로 $W_2$ 전체 크기가 $|W_2| \le 1.43M$이고 각 아핀 부격자 크기가 $M/2$이므로 $|B_{\mathrm{par}}| \le \delta |W_2| \le 1.43\delta M$, $|B_{\mathrm{oct}}(r)| \le \delta(M/2)$ (한 고정 $r$에 대해 크기 $M/2$인 부격자 1개만 사용! 본문의 $0.36\delta M$은 $\delta |W_2 \cap (\text{base}\bmod 4)| \le \delta \cdot 0.36M$으로 계산한 것이며 $0.36 < 0.50$ 모두 성립: $(1.43 + 0.50)\times 0.018 = 0.03474$보다 더 정밀한 부분집합 크기 $0.713 \times 0.5 = 0.3565 \le 0.36$ 기준 $1.79\delta \le 0.03222 < 0.0325$).

### 2.3 `Lemma R40` 감사: **`OK` (`PROVED-HUMAN`)**

- `ABBA` ($a \prec b_1 \prec b_2 \prec a+3d$) 및 `BAAB`에서 $(a, a+d, a+2d)$와 $(a+d, a+2d, a+3d)$의 금지 쌍이 정확히 비단조 교차 패턴을 강제함을 확인.
- `[1, 12]` 위의 공간 절단 `[1, 6] < [7, 12]`이 **RUP 인증 UNSAT (`81`줄)**임을 독립 확인(7점 이상 한쪽 절단 불가).
- 밀도 $4/5$ 반례 $P_5 = \{n \ge 1 : n \not\equiv 4 \pmod 5\}$, 순서 `1 < 0 < 3 < 2 (mod 5)` + 몫의 홀짝 분할 순서가 `[1..300]` (`n = 240`)에서 무-3-AP(`verify_order()` PASS)이고 전반부/후반부 짝수 비율 편향이 정확히 `0.0000`임을 확인.

### 2.4 `Theorem R41` (`sturm34` $q=1$ 거시 소거) 감사: **`보완필요` ($O(1)$ 상단 옥타브 경계 절단 필요)**

1. **원주 호 측도 및 $\psi$-소거 대수 검산 (`OK`):**
   - `sturm34` 기울기 $\theta = (9+\sqrt{5})/38 \approx 0.295686$, $\psi = \theta(f_X + 0.5) \bmod 1$.
   - **특수 위상 $a\theta + \psi \in \mathbb{Z}$ 점검:** $\theta \notin \mathbb{Q}$이므로 주어진 $\psi \in [0, 1)$에 대해 $a\theta + \psi \in \mathbb{Z}$를 만족하는 정수 $a$는 **최대 1개**뿐이며, 따라서 $[M, 2M]$에서의 밀도 극한에는 영향이 0이다. 또한 원주 위에서도 임의의 $\gamma \in [0, 1)$에 대해 사상 $\alpha \mapsto (2\alpha - \gamma) \bmod 1$은 길이 $\theta$인 호 $[1-\theta, 1)$을 길이 $2\theta$인 호로 2배 확장하므로, 여집합 호 $[1-\theta, 1)$ (길이 $\theta$)과 겹치는 부분을 빼면 $[0, 1-\theta)$에 떨어지는 원상 측도는 **모든 $\gamma \in [0, 1)$에서 항상 $\ge 2\theta - \theta = \theta$ (따라서 $1/2$배 원상 측도 $\ge \theta/2 = 0.147843 > 0.147$)**이다!
   - **$\psi$-소거 쌍 측도:** $(2b - a)\theta + \psi = 2(b\theta + \psi) - (a\theta + \psi)$에서 $\psi$가 항등 소거되며, 고정된 $\alpha \in [1-\theta, 1)$에 대해 $\beta \in [0, 1-\theta)$이면서 $2\beta - \alpha \bmod 1 \in [0, 1-\theta)$인 측도는:
     $2\beta - \alpha$는 길이 $2(1-\theta)$인 구간 $[\,-\alpha,\, 2 - 2\theta - \alpha)$를 덮고, 이는 $\mathbb{R}/\mathbb{Z}$를 두 바퀴 돌면서 금지 구간 $[1-\theta, 1)$ (길이 $\theta$)을 정확히 **한 번은 전부**(길이 $\theta$), **한 번은 일부**(구간 끝 $2 - 2\theta - \alpha \in (1 - 2\theta, 1 - \theta]$이므로 금지 구간 $[1-\theta, 1)$과 겹침 길이 **0**!) 가로지른다:
     구체적으로 $-\alpha \in (-1, -1+\theta]$이므로 $[-1, -\alpha)$ 부분이 $[0, 1-\theta)$가 아니라 $[1-\alpha, 1)$과 겹치며, 정확히 계산하면 길이 $2(1-\theta)$ 중 $[1-\theta, 1)$에 걸리는 총 길이는 $(1 - (1-\theta)) + ((-1 + 1) - \dots) = \theta$가 아니라:
     - 첫 바퀴 $[-1, 0)$에서 $[-\alpha, 0) \equiv [1-\alpha, 1) \subset [1-\theta, 1)$: 금지 구간 체류 길이 $= \alpha - (1-\theta)$가 아니라, $[-\alpha, 0)$ 전체 길이 $\alpha$ 중 $[-\theta, 0) \equiv [1-\theta, 1)$에 속하는 길이가 정확히 **$\theta$** ($\because \alpha > 1-\theta > \theta \implies -\alpha < -\theta$)!
     - 둘째 바퀴 $[0, 1)$에서 $[1-\theta, 1)$ 전체 길이 **$\theta$** ($\because 2 - 2\theta - \alpha < 2 - 2\theta - (1-\theta) = 1 - \theta$이므로 셋째 바퀴의 $[1-\theta, 2)$에는 미치지 못함)!
     - 따라서 금지 구간 체류 총합(배율 2 기준)은 **모든 $\alpha \in [1-\theta, 1)$에서 상수 $2\theta$**가 되어, $\beta$ 측도는 $\frac{2(1-\theta) - \theta}{2}$... 검산: $\beta \in [0, 1-\theta)$ 전체 측도 $(1-\theta)$에서 $2\beta - \alpha \in [1-\theta, 1) \cup [- \theta, 0)$ 원상 측도 $\frac{\theta}{2} + 0$?
     - 직접 구간 분해(전 구간 항등식): $\alpha \in [1-\theta, 1)$이므로 $\alpha > 2\theta$ ($1-\theta \approx 0.7043 > 0.5914 = 2\theta$). $2\beta \in [0, 2-2\theta)$일 때 $2\beta - \alpha \in [-\alpha, 2-2\theta-\alpha) \subset (-1, 1-\theta)$. 이 구간이 $\bmod 1$에서 $[1-\theta, 1)$에 떨어질 필요충분조건은 $2\beta - \alpha \in [-\theta, 0)$, 즉 $\beta \in \bigl[\frac{\alpha-\theta}{2}, \frac{\alpha}{2}\bigr)$이다! 그런데 $\alpha < 1 < 2 - 2\theta \implies \frac{\alpha}{2} < \frac{1}{2} < 1 - \theta$이고 $\frac{\alpha-\theta}{2} > \frac{1-2\theta}{2} > 0$이므로, 금지 부분구간 $\bigl[\frac{\alpha-\theta}{2}, \frac{\alpha}{2}\bigr)$은 **완전히 $[0, 1-\theta)$ 내부에 포함**되며 그 길이는 정확히 $\theta/2$이다!
     - 따라서 허용 $\beta$ 측도는 $(1 - \theta) - \frac{\theta}{2} = \mathbf{1 - \frac{3}{2}\theta \approx 0.556471}$로 **$\alpha \in [1-\theta, 1)$와 $\psi \in [0, 1)$ 양쪽 모두에 대해 상수로 항등 성립**한다! (`audit_round3_cross.py`에서 200개 위상 × 5개 $\alpha$ 전수 수치 적분으로 `[0.55645, 0.55645]` 재확인 완료.)

2. **적발된 경계 틈 — 상단 $O_{t+2}$ 옥타브 침범 (`보완필요`):**
   - `sturm34`에서 옥타브 $O_t = [2^t, 2^{t+1})$가 팀 $X$의 소수파($S_{\mathrm{base}} \setminus H_t$)이면, $O_{t+1} = [2^{t+1}, 2^{t+2})$는 $X$의 다수파($S_{\mathrm{comp}} \cup H_{t+1}$)이지만 **그다음 옥타브 $O_{t+2} = [2^{t+2}, 2^{t+3})$는 다시 $X$의 소수파($S_{\mathrm{base}} \setminus H_{t+2}$)**이다!
   - $M = 2^t$로 잡을 때, 차트 인덱스 $i \in (4M - f_X, 4M]$ ($f_A = 18, f_B = 11$)에 대해서는 실제 정수 좌표 $x = f_X + i \in (4M, 4M + f_X] \subset O_{t+2}$가 되어 **$S_{\mathrm{comp}}(\psi)$의 원소들이 팀 $X$에 속하지 않는다** ($S_{\mathrm{comp}} \cap S_{\mathrm{base}} = \emptyset$)! 실제로 `audit_round3_cross.py`에서 $t=9$ ($M=512$), Team A ($f_A=18$)를 검사하면 $i \in [2031, 2048]$ 중 **12개 점**(예: $i=2032 \implies x=2050 \in O_{11}$)이 $S_{\mathrm{comp}}(\psi)$에 속하지만 Team A에 속하지 않아 본문의 "$W_2 \subseteq C_X(f_X, f_X+1)$" 포함관계가 깨진다(마찬가지로 $i \in (2M - f_X, 2M]$에서는 $x \in O_{t+1}$로 넘어가 $S_{\mathrm{base}} \setminus H_t \subseteq X$가 깨짐).
   - **정확한 1줄 수정:** $W_1 := (S_{\mathrm{base}}(\psi) \cap [M, 2M - f_X]) \setminus H_{\mathrm{shifted}}$, $W_2 := S_{\mathrm{comp}}(\psi) \cap (2M, 4M - f_X]$로 상단 $f_X = O(1)$개 점만 잘라내면 포함관계 $W_1 \cup W_2 \subseteq C_X(f_X, f_X+1) \cap [M, 4M]$가 예외 없이 성립하고 모든 점근 밀도는 $O(1/M)$ 오차로 동일하다.

---

## 3. Target 3 상세 감사 — Room 1 Round 3 `R11` & `R13` (`origin/room1-gapres` `c344286`)

대상 파일(읽기 전용 검수): `rooms/room1-gapres/STATUS.md`, `code/exactcover.py`, `code/fanprove3.py`, `code/n0calc.py`, `code/asymfill.py`, `code/stallpatch.py`, `data/exact_asym_residual.txt`.

### 3.1 근본 원인: `exactcover.py`의 `eff()` 광선 반올림 누락

- Room 1의 증명기 `fanprove3.py` 및 $N_0$ 계산기 `n0calc.py` (45~58행)에서 셀 `[a, b, c, d, free]`가 실제로 증명하는 점근 열린 원뿔은 명목 실수 $(a, b, c, d)$가 아니라 **격자 반올림 좌표**
  $$\mathrm{eff}(z) = \frac{\mathrm{round}(2 \cdot \mathrm{scale} \cdot z)}{2 \cdot \mathrm{scale}}$$
  위의 열린 영역 $a_{\mathrm{eff}} < x_t < b_{\mathrm{eff}}$, $c_{\mathrm{eff}} < y_t < d_{\mathrm{eff}}$ (자유 $g$이면 $0 \le y_t < d_{\mathrm{eff}}$)이다.
- 여기서 `asymfill.py`, `stallpatch.py` 및 $a \ge 0.05$인 모든 `fancover.py` 셀은 `scale = 200`을 사용하므로 **광선 격자 간격이 $\frac{1}{400} = 0.0025$**이다(`a < 0.05`인 초기 셀만 `scale = 1000`, 간격 `0.0005`).
- 그러나 Room 1 Round 3에서 `R11`·`R13`의 유일한 근거로 작성된 **`exactcover.py`는 `eff()` 반올림을 적용하지 않은 채 명목 부동소수점 좌표 `[a, b, c, d]`로 덮개를 판정**했다!
- `audit_round3_cross.py`에서 `use_eff=False`와 `use_eff=True`를 나란히 실행한 결과:

| 상태 파일 | `use_eff=False` (Room 1 `exactcover.py`) | `use_eff=True` (실제 증명된 원뿔) | 비-STALL 2차원 면적 구멍 | `q=0` 모서리 잔여류 | STALL 잔여류 (`min x_t`) | $y_t=0.0100$ 이음매 선 조각 | 적응 분할 1D/0D 이음매 조각 |
|---|---:|---:|---:|---:|---|---:|---:|
| `fanstate` (홀수 가족) | 436 | **20,195** | **0** | 32 | 24개 (`(4,7,1)`은 **`0.495`**, 나머지 23개는 `0.500`) | 17,565 (256 잔여류 전체) | 1,980 |
| `fanstate_even` (짝수 가족) | 444 | **19,247** | **0** | 32 | 21개 (**전수 `0.500`**, `0.5005` 아님!) | 13,512 (256 잔여류 전체) | 5,131 |

### 3.2 세부 주장별 판정 및 명시적 반례

1. **`R13 (b)` ("짝수 가족 STALL은 $N > 42{,}000$에서 공집합") — 판정: `오류` (명시적 반례 존재)**
   - **원인:** `asym_fanstate_even_0.jsonl`에서 짝수 STALL을 밀어내기 위해 추가한 셀이 `[0.48, 0.5005, 0.0, 0.011, True]` 및 `[0.4909, 0.5005, 0.0, 0.011, True]` (`scale = 200`)인데,
     $$\mathrm{eff}(0.5005) = \frac{\mathrm{round}(400 \times 0.5005)}{400} = \frac{\mathrm{round}(200.2)}{400} = \frac{200}{400} = \mathbf{0.5000}$$
     이다! 즉 증명기는 $b = 0.5005$가 아니라 **$b_{\mathrm{eff}} = 0.5000$ ($x_t < 1/2 \iff v < u$) 원뿔만 증명**했다.
   - **구체 반례 ($N > 42{,}000$):** $u = 3000$, 잔여류 $(r_M, r_q, r_g) = (0, 1, 1)$ (짝수 가족: $M = 24{,}000$, **$N = 48{,}000 > 42{,}000$**, $A = M + 15 = 24{,}015$)에서 $v = 3000 \implies q = 24{,}001$, $w = 0 \implies g = 1, p = 24{,}002 \le 24{,}015 = A$를 택하면:
     - $(N, q, p) \in T \setminus \mathrm{COR}$이고 $x_t = \frac{v}{2u} = \frac{3000}{6000} = \mathbf{0.5000}$이다.
     - `(0, 1, 1)`에 대해 증명된 모든 셀의 $b_{\mathrm{eff}} \le 0.5000$이므로, 열린 원뿔 조건 $x_t < b_{\mathrm{eff}}$가 깨져 **이 점은 $N$을 아무리 키워도(모든 $u \ge 1$에서 $v = u, u+1, u+2$) 현재 증명된 어떤 원뿔에도 속하지 않는다!**
   - **수정 방법:** `stallpatch.py`에서 짝수 가족 21개 STALL 잔여류에 대해 `b = 0.5025` (`eff(0.5025) = 201/400 = 0.5025`) 또는 `scale = 1000`으로 재실행해야 비로소 $x_t = 0.5 + O(1/N)$이 덮인다(단, 홀수 가족처럼 `0.5000` 장벽이 실제 대칭성 장벽인지 먼저 확인 필요 — 실제로 짝수 가족도 $b_{\mathrm{eff}} = 0.5000$에서 통과했을 뿐 $b_{\mathrm{eff}} > 0.5000$는 아직 한 번도 테스트되지 않았음!).

2. **`R11` ("`T \ COR` 내부 비잔여 덮개 완결") — 판정: `보완필요` (2차원 구멍은 0개이나 1차원 반올림 이음매 핀치 존재)**
   - **긍정 확인:** 비-STALL 영역($x_t \le 0.495$)에서 **2차원 양의 면적을 갖는 미덮개 영역은 홀수·짝수 가족 모두 정확히 `0`개**이다(`nonstall_2d_area_gaps = 0`).
   - **보완 필요 사항:** (i) 자유-$g$ 행 `[a, b, 0, 0.011, True]`의 `eff(0.011) = round(4.4)/400 = 0.0100`과 비자유 행 `[a, b, 0.01, 0.06, False]`의 `eff(0.010) = 0.0100`이 정확히 $y_t = 0.0100$ 직선에서 맞닿아 열린 구간 $[0, 0.0100) \cup (0.0100, 0.0600)$ 사이에 **$y_t = 0.0100$ ($w/u = 1/50$) 직선 구멍**이 전 256개 잔여류에 걸쳐 열려 있고, (ii) `fanadapt.py`의 적응 분할 겹침폭 `ov = max(0.001, 0.05*span)`이 격자 간격 `0.0025`보다 작을 때(예: `0.0045`/`0.0055` $\to$ 둘 다 `0.0050`) 동일한 1차원 선 핀치가 발생한다. (`n0calc.py`가 $N_0$ 유한 상한을 산출하려면 열린 셀들이 **반올림 후에도** 양의 폭 $\ge 0.0025$만큼 겹쳐야 하므로, 자유-$g$ 상단을 `d = 0.0125` 이상으로, 적응 분할 최소 겹침을 `ov >= 0.003`으로 패치해야 함.)

3. **`R13 (a)` (홀수 STALL 24개 잔여류 및 $g \in \{1, 9\}$) — 판정: `보완필요`**
   - 24개 홀수 잔여류 목록과 $c = r_q - r_M - 7.5$ 유도는 정확하나 두 가지 미세 누락이 있다:
     1. 잔여류 `(7, 1, 1)`에서 $c = 1 - 7 - 7.5 = -13.5 \implies A - q = 8(u - v) + 7.5 - c = 8(u - v) + \mathbf{21}$이다. $v = u$ ($x_t = 0.5000$)일 때 $q + g \le A \iff g \le 21$이므로 $r_g = 1$인 양의 홀수 $g$는 $\{1, 9\}$뿐 아니라 **`g = 17`** ($w = 2$, 예: $u=v=1000 \implies q=8001, g=17, p=8018 \le A=8022$)도 허용된다!
     2. 24개 잔여류 중 `(4, 7, 1)` 1개는 `[0.485, 0.495, 0, 0.011, True]`까지만 증명되어 있어 $x_t \ge 0.500$이 아니라 **$x_t \ge 0.495$**부터 열려 있다.

4. **`R13 (c)` ($q = 0$ 모서리 32개 잔여류) — 판정: `OK`**
   - $r_q = 0, v = 0 \implies q = 0$ (고정 $q=0$ 축)은 $r_M \in \{0..7\}, r_g \in \{1,3,5,7\}$의 정확히 $8 \times 4 = 32$개 잔여류이며 $y_t \in [0.500, 0.505)$ 끝자락에만 국한됨을 정확히 재확인했다.
