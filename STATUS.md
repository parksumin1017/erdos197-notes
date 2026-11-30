# AGY-4 STATUS — 모서리 밖 일반 GAP-AFFORD′ 및 구조적 반례 탐색

- **브랜치:** `agy-afford-general` (`main` fc6c74f 기반 새 분기; `main` 직접 푸시 금지, 타 방 폴더 읽기 전용)
- **갱신일:** 2026-11-30
- **선행 확인 완료:** `origin/pm:pm/KNOWN_RESULTS.md`(§A′), `origin/room2-doubling:review/SCOPE_LOPEZ_A3.md`·`SCOPE_COR3.md`, `origin/room4-cex:STATUS.md`·`REPORT.md` §17.
- **상세 보고서:** [`docs/OUTSIDE_CORNER_REPORT.md`](docs/OUTSIDE_CORNER_REPORT.md)

---

## 1. 한 줄 요약
`GAP-AFFORD‴-SPLIT` 모서리 축 `(b)`(창 확산 ≥ 1/4)·`(c)`(소수 간격 ≥ 3)을 의도적으로 위반하는 **33개 모서리 밖 후보**를 체계적으로 구성·검증했다.
1. `T1~T5`와 `Corollary 3`만으로는 모서리 밖 세 사분면 모두에 **무조건 회피 족**(무리수 Beatty/Sturmian, 수축 호 `shrink_arc`, 0-밀도 수렴 소수 `decay_sparse`)이 존재한다(`PROVED-HUMAN` 명제 1~3 + `H=18, 20` 검증).
2. **`notes/46 §5` 휴리스틱 판정 (`MACHINE-EXACT`):**
   - **축 `(b)` (≥ 1/4):** `T1~T5`로 강제되지는 않으나, 2-옥타브 SAT 동역학 기준으로는 방향이 맞고 오히려 느슨하다(분산 먼지 $\rho \le 0.42$ 전 구간 100% UNSAT, 거시 다중 구멍도 총 폭 $0.35\text{--}0.40$까지 UNSAT).
   - **축 `(c)` (간격 ≥ 3):** **구조적으로 반증(역효과).** 간격 ≥ 3은 다수 밀도를 $\ge 2/3$로 강제해 회피자를 자멸시키며, `(c)`를 깬 균형 50/50 **반원 크로네커·미세 덩어리 족(`kron_*`, `clump2~16`)**은 `T1~T5`, Room 4 `Π-WH`(`q4h10 = 0/4`), 2-앵커 2·3-옥타브(`[M,4M] 0/6`, `[M,8M] 0/8`)를 **양 팀 모두 100% 통과**해 모서리 안 `sturm34`·`rot8b`와 Lopez $\theta$보다 2-앵커 기준으로 더 강하다.
3. **반례는 미발견 — '집게(Pincer)' 장벽 발견:** 고정 주기 반원 크로네커($\gamma=0$)는 **단일 옥타브 다중 반사점 `Π = X ∩ [1, B]`**($B \gtrsim 4P$, 정확 MUS: 38~42점, **고유 반사점 10개**)에 깨지며($\theta$ 클래스 0과 정확 쌍대), 반대로 `Π128`을 피하는 중간 척도 덩어리 `meso_sqrt`($k(t)\sim 2^{t/2}$)·`meso_2t`는 **2-앵커 `[M, 4M]`/`[M, 8M]`**에 양 팀 전멸한다.

---

## 2. 핵심 결과 요약표

| 번호 | 항목 | 등급 | 핵심 수치 / 결론 | 근거 파일 |
|---|---|---|---|---|
| A1 | 무리수 Beatty·Sturmian·반원 크로네커의 `Cor.3`·`T1~T5` 회피 | `PROVED-HUMAN` + `MACHINE-EXACT` ($H=18,20$) | 고정 $d$ 런 길이 $O_d(1)$ → 비율 $\to 1$; $H=20$에서 `maxR32_hi ≤ 1.019` | `exp0`, `exp1`, `exp5` |
| A2 | 수축 호 `shrink_arc`($m(t)=t$)의 `Cor.3`·`T1~T5`·전 고정깊이 탑 회피 | `PROVED-HUMAN` + `MACHINE-EXACT` ($H=18,20$) | 간격 1 런 $\Theta(2^t/t) \to \infty$, 최대 비율 $\le 2^{2\max(\rho,1-\rho)/t} \to 1$ (`T1~T5 = 0`) | `exp0`, `exp1`, `exp5` |
| A3 | 0-밀도 수렴 소수 `decay_sparse`의 `Cor.3`·`T1~T5` 회피 | `PROVED-HUMAN` + `MACHINE-EXACT` ($H=18$) | `min_w = 0.0021`, `T1~T5 = 0` (`T1~T5`는 양의 밀도조차 강제 불가; 단 SAT에서는 다수팀 즉시 사살) | `exp1`, `exp3` |
| A4 | 휴리스틱 `(b)` 정밀 경계 (단일 창 2A / 2-옥타브 2B / `W-H` 2C) | `MACHINE-EXACT` | 2B $(N,4N]$: Sturmian $\rho\le 0.42$·무작위 $\rho\le 0.40$ **100% UNSAT**; 2C `N=256` 구멍 문턱 1-구멍 0.25 → 2-구멍 0.35 → 4-구멍 0.40 | `exp2a`, `exp2bc` |
| A5 | 휴리스틱 `(c)` 밀도 통제 절제 ($\rho=0.30, 0.50$) | `MACHINE-EXACT` | $\rho=0.30$에서 `d30_clump2`(간격 1)가 `d30_sturm34_IN`(간격 3)보다 SAT 내성 우세; $\rho=0.50$ 균형 `clump2~16`이 2-앵커 0/12 생존 | `exp4` |
| A6 | 반원 크로네커·균형 미세 덩어리(`kron_*`, `clump2~16`) vs `Π128` | `MACHINE-EXACT` + MUS | 양 팀 2-앵커 `[M,4M]` 0/6·`[M,8M]` 0/8·`q4h10` 0/4 통과, 단 원시 `Π128`에서 양 팀 UNSAT (MUS 38~42점, **고유 반사점 10개**) | `exp5`, `exp6` |
| A7 | 중간 척도 덩어리(`meso_sqrt`, `meso_2t`)의 `Π128` 회피 및 2-앵커 사살 | `MACHINE-EXACT` | `T1~T5=0`, `Π128`($O_8, O_9$) 양 팀 SAT, `q4h10=0/4`, 단 2-앵커 `[M,4M]` 6/6·`[M,8M]` 7~8/8 UNSAT | `exp7` |

---

## 3. 대조군·정합성 검증
- **SAT 인코더 검증 (`validate_sat_solver`):** `{2,3,4,6}` UNSAT, `[8,22]` UNSAT / `[8,21]` SAT, Room 4 끝점-0 기준 $N=121$ `(121, 249]` SAT / `(121, 250]` UNSAT, 순열 가능 대조군 $S_1 = \bigcup [4^k, 1.26\cdot 4^k]$ SAT — 전부 통과. 모든 SAT 증인은 `verify_order()`로 독립 재검증.
- **Room 2 `SCOPE_COR3` / `SCOPE_LOPEZ_A3` 일치 검증:** `ctrl_theta_ph0`(`worst_b_slack = -9344`, `maxR16 = 1.31/1.50`, `T1~T5=0`), `ctrl_rot4`(`maxR16 = 1.7143/1.7142`, `A_T2=[11,12,14,15,16]`, `B_T2=[9,12,13,14,16]`), `ctrl_sturm34_tc`(`min_w = 0.2500`, `T1~T5=0`) 모두 100% 일치.
- **5MB 초과 파일 없음 / 비밀정보 없음.**

---

## 4. 막다른 길·주의 사항
- **단일 2-반사점(`|R|=2`) 도구(`T1~T5`, `W-H`, 2-앵커 `[M, 8M]`)만으로는 일반 `GAP-AFFORD′`의 균형 50/50 반원 크로네커 족을 닫을 수 없다**(실험 6: 전 족 `0/6, 0/8, 0/4` SAT).
- **단일 옥타브 다중 반사점 `Π`만으로도 `meso_sqrt`($k(t)\sim 2^{t/2}$)나 Lopez $\theta$ 클래스 0을 닫을 수 없다**(실험 6·7: `Π128` SAT).
- **모든 SAT 결과는 유한 척도($|P|\le 260$) 판정**이며, $\omega$-비순열성 증명(예: `kron_021`이나 `meso_sqrt`의 엄밀한 전-높이 증명)은 아직 열려 있다.

---

## 5. 다음 태스크 제안 (우선순위순)
1. **반원 크로네커 족 $S(\alpha)=\{x:\{x\alpha\}<1/2\}$의 다중 반사점 사살 정리 시도** (고유 반사점 $O(1)$개 위상 산란 또는 공명 차트 $\{q\alpha\}\approx 1/2$ 분석).
2. **분산 먼지 허용 2-옥타브 정리 정식화** (실험 2B의 $\rho\le 0.40$ 100% UNSAT 현상을 매개변수화해 제2·3사분면과 모서리 안 `sturm34`·`rot8b` 일괄 처리).
3. **`meso_sqrt`의 2-앵커 `[M, 4M]` 정확 MUS 구조 해부** (`case2_frontier.md §6` 구간-사슬 추측의 비주기·중간척도 확장 가능성 점검).
