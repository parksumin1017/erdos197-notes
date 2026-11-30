# AGY-4 STATUS — 모서리 밖 일반 GAP-AFFORD′ 및 '집게(Pincer)' 장벽 공략

- **브랜치:** `agy-afford-general` (`main` fc6c74f 기반; `main`·타 방 브랜치 직접 푸시 금지, 타 방 폴더 읽기 전용)
- **갱신일:** 2026-11-30 (Round 2 완료)
- **역할 분리 확인:** 분산 먼지 `Bernoulli(p)`·`W_dom(M)`·`sturm34`($q=1$) 확률/엔트로피 경로는 AGY-3 전담; 이 방(AGY-4)은 모서리 밖 균형 50/50 체제와 '집게(Pincer)' 장벽 양축 공략 전담.
- **선행 확인 완료:** `origin/pm:pm/KNOWN_RESULTS.md`·`PROGRESS_full.md`, `origin/main:case2_frontier.md`, `origin/agy-lopez-audit:review/AUDIT_LOPEZ_HOLE.md`, `origin/room3-cover:rooms/room3-cover/STATUS.md` §6, `origin/room2-doubling:review/SCOPE_LOPEZ_A3.md`·`SCOPE_COR3.md`, `origin/room4-cex:STATUS.md`·`REPORT.md` §17.
- **보고서:**
  - Round 1: [`docs/OUTSIDE_CORNER_REPORT.md`](docs/OUTSIDE_CORNER_REPORT.md) (모서리 밖 33족 탐색, `notes/46 §5` 휴리스틱 (b)(c) 경계)
  - Round 2: [`docs/PINCER_ANALYSIS_REPORT.md`](docs/PINCER_ANALYSIS_REPORT.md) (집게 양축 해부, 공선 감김수 핵 정리, `meso_sqrt` MUS, 적대적 틈새 탐색)

---

## 1. 한 줄 요약 (Round 1 + Round 2 통합)

1. **Round 1 요약:** 모서리 축 `(b)`(≥ 1/4)·`(c)`(간격 ≥ 3) 밖에서 `T1~T5`와 `Corollary 3`을 무조건 회피하는 족들(명제 1~3)을 제시하고, `notes/46 §5` 휴리스틱 `(b)`는 동역학적으로 느슨하며 `(c)`는 오히려 회피자에게 역효과임을 밝혔다. 균형 50/50 모서리 밖 최전선이 **1축(`Π_B`)**과 **2축(2-앵커 `[M,4M]`/`[M,8M]`)**의 집게에 걸려 있음을 발견했다.
2. **Round 2 핵심 돌파구 — 공선 감김수 핵 정리 (`PROVED-HUMAN` + 비-SAT 4-옥타브 직접 검증):**
   - 임의의 무리수 $\alpha \in (0,1)$의 반원 크로네커 집합 $S(\alpha) = \{x \in \mathbb{Z}^+ : \{x\alpha\} < 1/2\}$(및 여집합 $B$)와 임의의 유한 반사점 집합 $R \subset S(\alpha)$에 대해, 점집합 $\{(r, N(r)) : r \in R\} \subset \mathbb{Z}^2$ ($N(x) = \lfloor x\alpha \rfloor$)가 **공선(collinear)**이면(특히 **모든 $|R| \le 2$** 및 공선 3-점 `{1,3,5}` in `kron_sqrt2`, 단일 덩어리 `{1..15}` in `kron_0032`), `Lemma 4a`의 양의 정수 핵 $w(x) = px + qN(x) + c > 0$이 존재해 **$R$을 먼저 둔 어떤 큰 유한 창 $P \subset S(\alpha) \cap [X_0(R), \infty)$도 무조건 SAT**임을 8줄 손 증명으로 증명했다.
   - **결정적 함의:** **어떤 2-앵커 고정 차트 도구(`T1~T5`, `W-H`, `Theorem T3`, `Conjecture T∞`, `case2_frontier §6` 구간-사슬 포함)도 $S(\alpha)$를 영원히 죽일 수 없다.** 일반 `GAP-AFFORD′`의 해법은 **본질적으로 $\ge 3$개의 비공선 반사점**을 필요로 한다.
3. **Round 2 집게 양축 판정 (`MACHINE-EXACT`, 음성 대조군 $S_1, S_2$ 오탐 0건):**
   - **집게 1축 ($M$-스케일링, 임무 1):**
     - **단일 옥타브 $(M, 2M]$:** 임계 반사점 상한 $B^*(\alpha)$ 이상(`kron_invphi`·`kron_sqrt2` $B \ge 64$, `kron_021` $B \ge 96$)에서는 **Branch (A) 성립** — 고정 $B$로 $M = 512$ ($M/B = 8\text{--}10.7$)까지 양 팀 **100% UNSAT 유지** (`n_refs`는 7~11개 상수로 포화, 위상 $\{-r\alpha \bmod 1\}$이 $(1/2, 1]$을 촘촘히 덮어 바닥 띠 $(M, M+B/2]$ 전 위상을 역행 강제).
     - **2-옥타브 $(M, 4M]$ (더 날카로운 판본):** **단 $B = 8$ (또는 최초의 비공선 3-반사점 `|R|=3`!)만으로 $M = 32 \dots 160$ ($M/B = 20$) 전 구간 `252/252` UNSAT!** (`kron_invphi` `{2,4,5}`, `kron_021` `{1,2,5}`, `kron_sqrt2` `{1,3,5}` SAT → `{1,3,5,6}` UNSAT로 공선성 판정과 100% 일치!)
   - **집게 2축 (`meso_sqrt`·`meso_2t` 정확 MUS, 임무 2):** **가설 (ii)(옥타브 경계 위상 불일치 코어) 확정.** MUS는 6~12개 짧은 덩어리(`maxR = 1.07~1.17`, 교차-덩어리 AP 75~96%)에 걸쳐 **100% 옥타브 경계 $2^t$를 가로지르며**, 5-모드 통제 절제에서 **같은 $k$를 유지한 채 경계 위상만 리셋(`seam_reset_same_k`)해도 `0/4 SAT` → `4/4 UNSAT`로 즉시 붕괴**함을 증명.
   - **적대적 틈새 탐색 (임무 3):** 계단형(`meso_stair_L3/L4`), 초저속 표류(`kron_chirp` $c=0.005\dots 0.05$), 2-주파수(`kron_2freq_sum`, `kron_torus_sin`), 비반전 연속 중간척도(`meso_pow04_cont`, `meso_t2_cont`, `meso_noflip_sqrt`) 등 **11개 적대적 균형 50/50 족 전부 `T1~T5=0`이나, 결합 집게(`Π_B + [M, 4M]`)에서 생존자 0건** (`meso_noflip_sqrt`만 단일 옥타브 `Π128`/`Π256`을 양 팀 통과했으나 2-앵커 및 결합 집게에서 전멸).

---

## 2. 누적 핵심 결과표 (Round 1: A1~A7, Round 2: B1~B6)

| 번호 | 항목 | 등급 | 핵심 수치 / 결론 | 근거 파일 |
|---|---|---|---|---|
| A1~A3 | 모서리 밖 `T1~T5`·`Cor.3` 무조건 회피 족 (Beatty/Kronecker, `shrink_arc`, `decay_sparse`) | `PROVED-HUMAN` + `MACHINE-EXACT` ($H=18,20$) | 21/26 + 추가 18족 `T1~T5(t≥10)=0`; $H=20$ `maxR32_hi ≤ 1.049` | `exp0`, `exp1`, `exp5` |
| A4~A5 | `notes/46 §5` 휴리스틱 `(b)`·`(c)` 정밀 경계 | `MACHINE-EXACT` | `(b)`는 2-옥타브 기준 느슨($\rho \le 0.42$ 100% UNSAT); `(c)`는 반증(간격 1 균형 50/50이 더 강함) | `exp2a`, `exp2bc`, `exp4` |
| A6~A7 | Round 1 집게 발견 (크로네커 vs `meso_sqrt`) | `MACHINE-EXACT` + MUS | 반원 크로네커 2-앵커 `[M,8M]` 0/8 vs `Π128` UNSAT; `meso_sqrt` `Π128` SAT vs 2-앵커 8/8 UNSAT | `exp5`, `exp6`, `exp7` |
| **B1** | **공선 감김수 핵 정리 (반원 크로네커 $S(\alpha)$ 2-앵커 절대 면역)** | **`PROVED-HUMAN` + 비-SAT 검증** | $\{(r, N(r))\}$ 공선 $\implies$ `Lemma 4a` 양의 핵 존재 $\implies$ $\Sigma(P, R)$ 무조건 SAT; 6개 사례 4-옥타브(`[64,1024]`, 28,681 AP) 비-SAT 구성 순서 `verify_order=OK` | `exp8b` |
| **B2** | 단일 옥타브 `Π_B` $M$-스케일링 (Branch A 확정) | `MACHINE-EXACT` + MUS | $B \ge B^*(\alpha)$ (`invphi`/`sqrt2` 64, `021` 96)에서 $M \le 512$ 전 구간 양 팀 UNSAT; `n_refs` 7~11개 포화, 위상 산란 간격 $\le 0.086$ | `exp8` (8A) |
| **B3** | **2-옥타브 `Π_B` 및 비공선 3-반사점 전이** | `MACHINE-EXACT` + MUS | `kron_invphi/sqrt2/021` 2-옥타브 `(M,4M]`에서 $B=8$ `252/252` UNSAT($M/B \le 20$); 최초 비공선 3-점(`{2,4,5}`, `{1,2,5}`, `{1,3,5,6}`)에서 즉시 `7/7 SAT → 7/7 UNSAT` | `exp8` (8B), `exp8b` |
| **B4** | 공명 차트 $\{q\alpha\}\approx 0$ 및 큰 $M$ 2-앵커 확인 | `MACHINE-EXACT` | 공명 $q=13\dots 169$에서도 `[64,256]` 100% SAT(B1과 일치); `[256,1024]`(`|P|=384`)도 SAT | `exp8` (8C, 8D) |
| **B5** | `meso_sqrt`·`meso_2t` 2-앵커 `[M,4M]` 정확 MUS & 5-모드 경계 절제 | `MACHINE-EXACT` + MUS | 6~12개 짧은 덩어리(`maxR ≤ 1.17`), 100% 경계 가로지름; 같은 $k$ 위상 리셋(`seam_reset_same_k`)만으로 `0/4 SAT → 4/4 UNSAT` | `exp9` |
| **B6** | 적대적 틈새 탐색 11족 + 음성 대조군 $S_1, S_2$ | `MACHINE-EXACT` | $S_1, S_2$ 전 하네스 0 오탐; 11개 적대적 균형 50/50 족 모두 `T1~T5=0`이나 결합 집게(`Π_B + [M,4M]`) 생존자 **0건** | `exp10` |

---

## 3. 대조군·정합성·제약 점검
- **SAT 인코더 검증:** `validate_sat_solver()` 통과 (`{2,3,4,6}`, `[8,22]`/`[8,21]`, $N=121$ 끝점-0, $S_1$); 모든 SAT 증인 `verify_order()` 독립 검증 완료.
- **음성 대조군 ($S_1, S_2$):** `exp10`의 모든 신규 하네스(`2-anchor [M,4M]/[M,8M]`, `Π128 O8/O9`, `Π256 O9`, 결합 집게 `Π64/Π32/Π128`)에서 **100% SAT (오탐 0건)**. *(참고: `exp8` 첫 실행의 `control_S1` 11/12 중 1건 UNSAT는 $B=128 > M=64$ 창 겹침 버그로 확인되어 `M >= B` 가드를 추가함; 비겹침 11/11 및 2-옥타브 12/12 전부 SAT.)*
- **5MB 초과 파일 없음 / 비밀정보 없음 / 타 방 폴더 미수정.**

---

## 4. 막다른 길·주의 사항
- **모든 2-앵커 고정 차트 접근법은 $S(\alpha)$에서 원리적으로 막혀 있다 (`PROVED-HUMAN`, B1).** 2-앵커 도구(`T1~T5`, `W-H`, 탑, 구간-사슬)를 아무리 정교하게 확장해도 반원 크로네커 족을 닫을 수 없다.
- **단일 옥타브 `Π_B`($B \le 256$)만으로는 `meso_noflip_sqrt`($k(t) \sim 2^{t/2}$, 비반전)를 닫을 수 없다**(실험 10: $O_8, O_9$ 양 팀 `Π128`·`Π256` 모두 SAT).
- **유한 척도 한계:** B2·B3·B5·B6의 UNSAT 판정은 유한 척도($M \le 512$, $|P| \le 265$)의 `MACHINE-EXACT`이며, 3-반사점 2-옥타브 사살의 $M \to \infty$ 매개변수 증명은 아직 미완이다.

---

## 5. 다음 라운드 제안 (우선순위순)
1. **비공선 3-반사점 2-옥타브 사살 정리 (`Conjecture K3`) 매개변수 증명 시도:** 반원 크로네커 $S(\alpha)$ 위에서 비공선 3-반사점 $R = \{r_0, r_1, r_2\}$($\det \ne 0$)이 $(M, 4M]$에서 $M \to \infty$ UNSAT를 강제하는 이유(B3에서 `M/B = 20`까지 100% UNSAT)를 기호/사다리 추상화 또는 감김수 차분 불변량으로 증명 시도.
2. **위상 단절 2-옥타브 보조정리 (`Seam-Break Lemma`) 정식화:** 임무 2(`seam_reset_same_k`)가 보인 "동일 주기 $k$라도 옥타브 경계 $2^t$에서 위상이 어긋나면 2-앵커 `[M, 4M]`이 즉시 UNSAT" 현상의 최소 매개변수 조건을 추출해, 계단형(`meso_stair`)·중간척도(`meso_sqrt`, `meso_noflip_sqrt`)를 일괄 사살하는 정리로 정식화.
3. **척도 전이 이분법(Scale-Transition Dichotomy) 조립 초안:** (i) 어떤 $L$개 옥타브에서도 위상 단절/성장 없음 $\implies$ 반원 크로네커 근사 $\implies$ 비공선 3-반사점 2-옥타브 사살(1번), (ii) 무한히 자주 위상 단절/성장 발생 $\implies$ 2-앵커 경계-불일치 사살(2번)으로 균형 50/50 모서리 밖 전체를 가르는 논리 골격 점검.
