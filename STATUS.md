# AGY-4 STATUS — 모서리 밖 일반 GAP-AFFORD′ 및 '집게(Pincer)' 장벽 공략

- **브랜치:** `agy-afford-general` (`main` fc6c74f 기반; `main`·타 방 브랜치 직접 푸시 금지, 타 방 폴더 읽기 전용)
- **갱신일:** 2026-11-30 (Round 3 완료)
- **역할 분리 확인:** 분산 먼지 `Bernoulli(p)`·`W_dom(M)`·`sturm34`($q=1$) 확률/컨테이너/푸리에 경로는 AGY-3 전담(`origin/room3-cover:rooms/room3-cover/STATUS.md` §6); 이 방(AGY-4)은 모서리 밖 균형 50/50 체제, `Conjecture K3` 2D 격자 공략, `Seam-Break`, 호 폭 $1/2$ 임계 전담.
- **선행 확인 완료:** `origin/pm:pm/KNOWN_RESULTS.md`·`PROGRESS_full.md`, `origin/main:case2_frontier.md`·`ladder_prover.md`, `origin/room3-cover:rooms/room3-cover/STATUS.md`, `origin/agy-lopez-audit:review/AUDIT_ROUND_CROSS.md`.
- **보고서:**
  - Round 1: [`docs/OUTSIDE_CORNER_REPORT.md`](docs/OUTSIDE_CORNER_REPORT.md) (모서리 밖 33족 탐색, `notes/46 §5` 휴리스틱 (b)(c) 경계)
  - Round 2: [`docs/PINCER_ANALYSIS_REPORT.md`](docs/PINCER_ANALYSIS_REPORT.md) (집게 양축 해부, 정리 1 공선 감김수 핵 정리, `meso_sqrt` MUS, 적대적 틈새 탐색)
  - Round 3: [`docs/K3_AND_SEAM_BREAK_REPORT.md`](docs/K3_AND_SEAM_BREAK_REPORT.md) (`Conjecture K3` 적대적 경계·법-5 지평선·2D 기호 장벽 정리 2, `Seam-Break` 영결함 정리 3, 호 폭 $1/2$ 임계 따름정리 1b)

---

## 1. 핵심 요약 (Round 1 + Round 2 + Round 3 통합)

1. **Round 1–2 요약:** 균형 50/50 모서리 밖 세계에서 모든 2-앵커 고정 차트 도구가 반원 크로네커 $S(\alpha) = \{x : \{x\alpha\}<1/2\}$에 원리적으로 무력함을 **정리 1(공선 감김수 핵 정리, `PROVED-HUMAN`)**로 증명했고, 반대로 비공선 3-반사점 2-옥타브(`Π_B + [M, 4M]`)가 11개 적대적 균형 50/50 족과 `kron_*` 전체를 생존자 0건으로 닫는 **척도 전이 이분법**을 확립했다(AGY-2 교차 감사 `AUDIT_ROUND_CROSS.md` §3.4에서 8/8 RUP/순서 독립 인증 완료).
2. **Round 3 돌파구 1 — `Conjecture K3` 적대적 검증, 법-5 디오판토스 지평선, 및 2D 기호 사다리 장벽 정리:**
   - **비단위·짝수 행렬식 $D \in \{1..8\}$ & $M \le 512$ (`MACHINE-EXACT`, `exp11`):** 39개 비공선 3-반사점 전수(`same_x_par`·`Z2_even_diff`·짝수 $D=2,4,6,8$ 포함)가 $M \gtrsim (20\text{--}50)D$에서 **예외 없이 UNSAT**로 전환됨을 확인했고, $D=1$ 4족은 **단 3개 반사점만으로 $M = 128..512$ 전 구간 28/28 정확 UNSAT**를 유지했다(음성 대조군 $D=0$·$S_1$ 32/32 SAT).
   - **정리 K3-Rat5 (`PROVED-HUMAN` + `[6,2000]` 비-SAT 검산):** **유리수** $\alpha = 1/5$ (`mod5_012`)와 $R = \{1,2,5\}$ ($D=1$!)는 명시적 3-계층 순서로 $[6,\infty)$ 전체에서 **$\omega$-SAT**임을 증명했다(반면 $q \in \{7,8,9,11\}$의 법-$q$ 서로 다른 유리 반원 띠 26종은 **26/26 UNSAT**). 이로써 (i) `Conjecture K3`에서 **$\alpha \notin \mathbb{Q}$ 무리수 가정의 필수성**과 (ii) 준-유리 무리수 $\alpha_\varepsilon = 1/5 + \varepsilon\sqrt{2}$에서 **$M_0(\alpha_\varepsilon, \{1,2,5\}) \ge \frac{1}{40\sqrt{2}\varepsilon} \to \infty$ (디오판토스 비균일성)**를 동시에 증명·실측 검증했다.
   - **정리 2 — 유계-섬유 2D 기호 추상화 장벽 (`PROVED-HUMAN`, `exp11b`):** 표준 유니모듈러 좌표 $(u_1, u_2)$에서 실제 2D MUS의 3-AP 주방향은 $M$이 커질수록 **연분수 수렴분수 벡터 사다리**(예: `kron_invphi`의 피보나치 벡터 $(1,2)\to(2,3)\to(3,5)\to(5,8)\to(8,13)$)를 따라 회전하는 반면, 유한 개의 고정 격자 방향만 쓰는 2D `Zigzag + Flood + Quarter` 기호 증명기는 선분 길이가 $\lfloor \frac{1}{2|q\alpha-p|}\rfloor = O_\alpha(1)$로 유계여서 서로 다른 척도 기울기 $\lambda_w \ne \lambda_c$를 결합하지 못하고 **항상 명시적 `Lemma 4a` 핵 모델 $\Psi(\lambda, c_x, c_y)$를 허용해 SAT**가 됨을 증명했다(5개 기호 인스턴스 `Thm2_witness=OK`).
3. **Round 3 돌파구 2 — `seam_shift_half` 미스터리 해명 및 영결함 특이 위상 이동 정리 (`PROVED-HUMAN`, 정리 3, `exp12`):**
   - `exp9` `seam_shift_half`($S=256, k_{\text{lo}}=12$)에서 A팀은 경계 병합으로 **길이 15 초과 덩어리 `[248,262]`**($>13$)가 생겨 즉시 죽었고, B팀은 작은 위상 이동만 겪어 $M \le 120$에서 버텼으나 **`M = 140, 160`에서는 2-앵커로도 UNSAT**, **비공선 3-반사점(`(13,14,38)`)으로는 `M=64..180` 9/9 즉시 UNSAT**로 사살됨을 확인했다.
   - 주기 $2k$ 균형 덩어리에서 정수 이동 $s \in \{-1, 0, +1\} \pmod{2k}$ ($\Delta\phi \in \{0, \pm \frac{1}{2k}\}$)는 이산 여백 $\frac{1}{2k}$ 덕분에 모든 경계 교차 식에서 결함이 0이 되어 **영구히 2-앵커 SAT(`정리 3`, `PROVED-HUMAN`)**인 반면, $|s| \ge 2$ 및 무리수 크로네커 단절은 2-앵커 UNSAT로 죽고, **비공선 3-반사점은 영결함 특이 이동을 포함한 전 위상 $\Delta\phi = 0..15/16$을 100% (`4/4 UNSAT`) 사살**한다.
4. **Round 3 돌파구 3 — 호 폭 $L = 1/2$ 임계 따름정리 (`PROVED-HUMAN`, 따름정리 1b, `exp12b`):**
   - 크로네커 절단 $S(\alpha, L)$에서 $L \le 1/2 \iff (-2L,2L)\cap\mathbb{Z}=\{0\}$이므로 **2-채색 $L_A+L_B=1$에서 양 팀 동시 2-앵커 면역은 $L_A=L_B=1/2$에서만 유일하게 성립**함을 증명하고, $L \le 0.50$ 전 구간 SAT vs $L = 0.505$ 결함 점화·$L \ge 0.51\text{--}0.52$ 정확 UNSAT 상전이를 실측했다.

---

## 2. 누적 핵심 결과표 (Round 1: A1~A7, Round 2: B1~B6, Round 3: C1~C6)

| 번호 | 항목 | 등급 | 핵심 수치 / 결론 | 근거 파일 |
|---|---|---|---|---|
| A1~A7 | 모서리 밖 33족 탐색, 휴리스틱 `(b)(c)` 경계, Round 1 집게 발견 | `PROVED-HUMAN` + `MACHINE-EXACT` | 명제 1~3 회피 족; `(c)` 반증; 크로네커 vs `meso_sqrt` 쌍대 집게 | `exp0`~`exp7` |
| B1~B6 | 정리 1(공선 감김수 핵), `Π_B` 스케일링, `meso_sqrt` MUS, 적대적 11족 탐색 | `PROVED-HUMAN` + `MACHINE-EXACT` | $|R|\le 2$ 공선 $\implies$ $S(\alpha)$ 무조건 SAT; 결합 집게(`Π_B + [M,4M]`) 생존자 0건 | `exp8`~`exp10` |
| **C1** | **`Conjecture K3` 비단위·짝수 $D \in \{1..8\}$ 및 $M \le 512$ 검증** | `MACHINE-EXACT` | $D=1..8$ 39종(`same_x_par`·`Z2_even_diff` 포함) 전수 UNSAT 전환; $D=1$ 4족 $M=128..512$ `28/28` UNSAT; $c^*(M) \downarrow 2.50$ | `exp11` (11A,11B,11C) |
| **C2** | **정리 K3-Rat5 (법-5 유리 반례 및 $M_0(\alpha, R)$ 디오판토스 비균일성)** | **`PROVED-HUMAN` + `MACHINE-EXACT`** | 유리수 $S(1/5), R=\{1,2,5\}$ ($D=1$) 3-계층 순서로 $[6,\infty)$ $\omega$-SAT (`[6,2000]` 검산); $\alpha_\varepsilon = 1/5+\varepsilon\sqrt{2}$에서 $4M < X_{\text{drift}}$ SAT $\to$ 직후 UNSAT; $q \in \{7,8,9,11\}$ 26/26 UNSAT | `exp11` (11B), `exp11b` (§3) |
| **C3** | **2D 유니모듈러 MUS 해부 & 정리 2 (유계-섬유 기호 추상화 장벽)** | **`PROVED-HUMAN` + `MACHINE-EXACT`** | 실제 2D MUS는 수렴분수 벡터 $(F_n, F_{n+1})$을 따라 회전; 고정 방향 2D `Zigzag+Flood+Quarter`는 유계 선분 길이 때문에 항상 $\Psi(\lambda,c_x,c_y)$ SAT 증인 허용 | `exp11b` (§1,§2) |
| **C4** | **`seam_shift_half` B팀 생존 미스터리 해명** | `MACHINE-EXACT` | A팀은 길이 15 병합 초과 덩어리 `[248,262]`로 즉시 사망, B팀은 $M=140,160$에서 2-앵커 UNSAT 및 3-반사점 `(13,14,38)`에서 `9/9` 즉시 UNSAT | `exp12` (12A) |
| **C5** | **정리 3 (주기적 영결함 특이 위상 이동) & $\Delta\phi$ 전수 스윕 (`Seam-Break`)** | **`PROVED-HUMAN` + `MACHINE-EXACT`** | 주기 $2k$의 $s \in \{-1,0,+1\}$은 결함 0으로 영구 2-앵커 SAT(`18/18` 검산), $|s|\ge 2$ 및 무리수 단절은 2-앵커 UNSAT; 3-반사점은 전 위상 `100%` (`4/4`) 사살 | `exp12` (12B,12C) |
| **C6** | **따름정리 1b (호 폭 $L = 1/2$ 임계 정리 및 상전이)** | **`PROVED-HUMAN` + `MACHINE-EXACT`** | $L \le 0.50$ 결함 `0`·전 구간 SAT vs $L = 0.505$ 결함 발생·$L \ge 0.51\text{--}0.52$ 정확 2-앵커 UNSAT; 양 팀 동시 2-앵커 면역은 $L_A=L_B=1/2$뿐 | `exp12b` |

---

## 3. 교차 감사 반영·대조군·정합성 점검
- **AGY-2 교차 감사(`origin/agy-lopez-audit:review/AUDIT_ROUND_CROSS.md` §3) 반영 기록:**
  1. AGY-2가 독립 인코더·독립 RUP 검증기로 본 방의 쌍대 집게 표(`kron_021` vs `meso_sqrt`, 8건)를 **8/8 CERTIFIED 재현**함.
  2. Round 1 `OUTSIDE_CORNER_REPORT.md` 명제 2(3)의 블록 경계 접합 상계는 $2^{\max(\rho,1-\rho)(1/m(t-1)+1/m(t))} \le 2^{2\max(\rho,1-\rho)/m(t-1)}$로 정정하며(극한 $\to 1$ 및 결론 불변), 명제 3(`decay_sparse`)은 무리 흔들림의 $t=19, d=13$ 공명을 피하기 위해 AGY-2가 제시한 결정적 LCM 보폭 $s_t = M_t \lfloor 2^{t/2}/M_t\rfloor$, $x_j = 2^t + 1 + j(s_t + 1)$ 정의로 정식 채택함.
- **전 실험 음성 대조군 오탐 0건:** `D=0` 공선 3-점(`exp11`, `exp11b`), $L \le 0.50$(`exp12b`), 영결함 이동 $s \in \{-1,0,+1\}$(`exp12`), 순열 가능 집합 $S_1, S_2$(`exp10`, `exp11`, `exp12b`) 전수 PASS. `verify_all.py`로 전 16개 JSON 무결성 확인 완료.
- **5MB 초과 파일 없음 / 비밀정보 없음 / 타 방 폴더 미수정.**

---

## 4. 막다른 길·원리적 장벽 (중복 시도 금지)
1. **고정 방향 2D `ladder2/3` 기호 사다리 추상화로 무리수 `Conjecture K3`를 증명하려는 경로 (`정리 2`, `PROVED-HUMAN` 장벽):** 유한 개 고정 격자 방향의 `Zigzag + Flood + Quarter`(및 임의의 1D 유계 구간 보조정리)는 무리수 띠 $\mathcal{L}_\alpha$에서 선분 길이가 $O_\alpha(1)$로 막혀 항상 기호 SAT($\Psi$ 증인 존재)다. 시드를 더 늘리거나 $v \ge 4$로 올려도 원리적으로 UNSAT가 될 수 없다.
2. **$(D, \max R)$에만 의존하는 균일 임계 $M_0(D, \max R)$ 추구 (`정리 K3-Rat5`, `PROVED-HUMAN` 반증):** $\alpha \to p/5$일 때 $M_0(\alpha, R) \to \infty$이므로, 어떤 `K3` 증명도 $\alpha$의 무리수성(특히 법-5 비공명 / 연분수 수렴분수 단계 $q_n > 5$)을 명시적으로 사용해야 한다.
3. **순수 2-앵커만으로 주기 $2k$의 $\pm 1$칸 경계 위상 이동($\Delta\phi = \pm \frac{1}{2k}$)을 죽이려는 경로 (`정리 3`, `PROVED-HUMAN` SAT):** 반드시 비공선 3-반사점과 결합해야 죽는다.

---

## 5. 다음 라운드 제안 (우선순위순)
1. **연분수 재규격화(Ostrowski 척도 귀납)를 통한 `Conjecture K3` 해석적/기호 증명 경로 탐색:** 정리 2의 고정-방향 장벽을 우회하는 유일한 자연스러운 길은 척도 $M \asymp q_{n+1}$에 맞춰 기저 벡터를 **수렴분수 쌍 $\vec{e}_1 = (q_n, p_n), \vec{e}_2 = (q_{n-1}, p_{n-1})$으로 동적 교체**하는 것이다(이 기저에서는 $\vec{e}_1$-선분 길이가 $\approx q_{n+1}/2 \to \infty$로 자란다!). 특히 $q \ge 7$ 유리 반원 띠 $S(p/q)$가 26/26 전수 UNSAT(`exp11b` §3)임을 이용해, 충분히 큰 수렴분수 $q_n \ge 7$ ($4M < q_{n+1}/2$)에서 무리수 $S(\alpha) \cap (M, 4M]$이 유리 띠 $S(p_n/q_n) \cap (M, 4M]$과 일치함을 통한 **"유리 수렴분수 전이 정리($q \ge 7$)"** 성립 여부를 검증하라! *(성립 시 모든 무리수 $\alpha$에 대해 무한히 많은 창 $M_n$에서 `Conjecture K3` UNSAT가 단숨에 증명되어 모든 반원 크로네커 2-채색의 $\omega$-비순열성이 완결된다!)*
2. **`q >= 7` 유리 반원 띠 $S(p/q)$의 비공선 3-반사점 UNSAT 대수/기호 증명:** 1번 경로의 핵심 입력인 "기약분수 $p/q$ ($q \ge 7$)에서 임의의 비공선 3-반사점 $R \subset S(p/q)$에 대해 $(M, 4M]$이 큰 $M$에서 UNSAT인가"를 $q = 7, 8, 9, 11, 13$ 전 반사점 삼중쌍에 대해 전수 검증하고, 유리수 $\alpha = p/q$에서는 주기 방향 $(q, p)$ 선분 길이가 $\Theta(M) \to \infty$로 자라므로 `ladder2` 기호 증명기가 직접 닫는지 시험하라!
3. **비특이 경계 단절(`Conjecture SB`, $|s| \ge 2$)의 1D/2D `ladder2` 기호 증명 가능성 점검:** 주기 $2k$ ($k=8,12$)에서 $|s| \ge 2$ 단절은 유리 주기 방향 $(2k, 1)$의 반직선 2개가 경계 $S = 2k \cdot u$에서 맞물리는 구조이므로 `ladder2`로 $u \ge u_0$ 매개변수 UNSAT 증명이 닫히는지 시험하라.
