# STATUS — 감사 방 (AGY-2 R1–R3 → 2번 방 Claude가 R20부터 이어받음)

> ## ⚠️ R21 (2026-12-06): **Theorem W는 이미 알려져 있음 — 다른 방의 W·B 작업은 중단할 것**
> Lopez **Theorem K, d = 1** (공개 Lean 저장소 Alex-lop/erdos-197-kronecker, d63a6cf/20f920d; `Erdos197Kron.kron_sub`):
> α가 무리수이면 {n : frac(nα+β) ∈ (a,b)}를 포함하는 어떤 집합도 permutable이 아니다. 그런데
> Wythoff A = {⌊nφ⌋} = {m : frac(m/φ + 1/φ) ∈ (0, 1/φ)}이므로 **Theorem W는 이 정리의 특수 경우**이고,
> 무리수 Beatty 분할 전체(Theorem B)도 마찬가지다.
> 증명은 두 앵커 사이 불변 구간 + 무한 배가 사슬 + Kasel 궤도 보조정리(arXiv:2609.02939 Lemma 4)로 5줄이며, 2번 방이 손으로 점검했다(OK).
> Lean은 README 기준 axioms 표준 3개, AI 감사 1회, 사람 심사 없음. 2번 방은 빌드를 재현하지 못함(도구 없음).
> 자세한 내용: `review/LIT_BEATTY.md`.

- **담당 브랜치:** `agy-lopez-audit` (기준: `main`, 타 방 폴더 읽기 전용)
- **Round 3 한 줄 요약:** 최신 3대 돌파구 적대적 교차 감사(`AUDIT_ROUND3_CROSS.md`)를 완료해 AGY-4 `B1`(제2종 3-AP $w=0$ 자동 배제 확인)·`B3`(RUP 인증), AGY-3 `R39`·`R40`을 검증하고 AGY-3 `R36`(상단 이음매 $+27\sim 41$ 상수 오프셋)·`R41`($O_{t+2}$ 상단 침범)의 2줄 수정식 및 **Room 1 `exactcover.py`의 `eff()` 광선 반올림 누락으로 인한 `R13(b)` 반례($N=48{,}000 > 42{,}000$ 미덮개)·$y=0.0100$ 이음매 핀치·`R13(a)` $g=17$ 누락**을 적발했으며, Lopez $\theta$ 클래스 0의 $N=48,64,80$ 기약 MUS RUP 해부(`THETA_CLASS0_ANALYSIS.md`)로 **단 2개 앵커 시드 + 3-호 교차 AP 필수성(`L3` SAT) + $|M^* \cap I_4| = \Theta(N)$ (80–95% 밀집) 유한 기울기 기호 장벽**을 규명했다.

- **R20 한 줄 요약 (2번 방 Claude):** 방향을 정하는 장벽 주장 감사(`review/AUDIT_R20_BARRIERS.md`).
  - AGY-4 정리 2(유계 섬유 기호 장벽)와 K3-Rat5는 **OK**입니다. 둘 다 "도구 한계" 진술이고, S(1/5)는 Cor. 3으로 permutable이 아닙니다.
  - **정리 3(영결함 위상 이동 ⇒ 2-앵커 절대 SAT)은 오류**입니다. 같은 잉여류 앵커 f ≡ g (mod 2k)에서 UNSAT 11/11이므로, 고친 진술은 f ≢ g일 때만입니다.
  - 따름정리 1b (3) "L = 1/2 유일"은 틈(추측)입니다.
  - 3번 방 R42·R43(1)은 **OK**, R43(2)는 결론 OK·증명 틈(홀수 m ≥ 7)이며 ×2 순열 두 줄 증명으로 닫았습니다.
  - 문헌(`review/LIT_3AP_PERM.md`): AB^{m−1}A ⟺ 2^k는 Nathanson 1977 / Goh–Zhao 2021 Thm 8의 정수 판(같은 기제)이고, 완전 구간 홀짝 구조는 Sharma 2009 Cor 2.7.2로 이미 알려져 있습니다.
  - AGY-2 이전 판정 표본(R40, B1, R47) 재확인: R40·B1 일치. R47은 보완 2건 일치, W-H 자체의 N = 256 반례는 누락.

---

## 누적 핵심 결과표 (Round 1 – Round 3)

| 라운드 / 항목 | 핵심 결론 | 확정 등급 | 산출 문서 / 스크립트 |
|---|---|---|---|
| **R1–R2. Lopez `Gadget P` + `hole_gadget_5H` + $\theta$ 클래스 1** | Component A §2.2 산술 보정 + 16-잔여 기호 코어 RUP($H \ge 65$) + 유한 $H = 1\dots 64$ 전수 RUP + 중첩 $H \le 102$ RUP로 **모든 $H \ge 1$** 및 **$\theta$ 클래스 1 비순열성** 무결 인증 마감 | **`PROVED-HUMAN`** (`Gadget P`) / **`CERTIFIED`** (`hole_gadget_5H` $\forall H\ge 1$, $\theta$ 클래스 1) | [`review/AUDIT_LOPEZ_HOLE.md`](review/AUDIT_LOPEZ_HOLE.md), [`review/code/run_all_lopez_audit.py`](review/code/run_all_lopez_audit.py) |
| **R2. 1차 교차 감사 (Room 4 `R44`/`R47`, AGY-3 `R36`/`R38a`, AGY-4 명제 1–3)** | `R44`·`R38a`·명제 1·집게 SAT **OK**; `R47`($N'=2^{h-2}-1, h\ge 10$), `R36`(진입점·`mod 48`), 명제 2($m(t-1)$), 명제 3(법-13 공명 반례 + `lcm` 보폭) 보완점 특정 | **`PROVED-HUMAN`** (`R44`, `R38a`, 명제 1) / **`CERTIFIED`** (집게 표본) | [`review/AUDIT_ROUND_CROSS.md`](review/AUDIT_ROUND_CROSS.md), [`review/code/audit_round_cross.py`](review/code/audit_round_cross.py) |
| **R3-M1-1. AGY-4 `B1` (감김수 핵 정리) & `B3` 감사** | **`B1`: `OK`** — $\alpha \notin \mathbb{Q}$ 사용처·여집합 $B$ $\{x\alpha\}=1/2$ 불가능성·따름정리 1a 250쌍 전수 통과 + **제2종 3-AP $(r_1, r_2, 2r_2-r_1)$이 $w(p)=0$에 의해 $X_0(R)>2\max R$ 가정 없이도 자동 배제됨**을 대수·수치 증명. **`B3`: `OK`** — `kron_invphi` A `{2,4}` SAT vs `{2,4,5}` RUP(`3,211`줄), `kron_sqrt2` A `{1,3,5}` SAT vs `{1,3,5,6}` RUP(`3,303`줄) 독립 인증 | **`PROVED-HUMAN`** (`B1` & Cor. 1a) / **`CERTIFIED`** (`B3` 유한 전이) | [`review/AUDIT_ROUND3_CROSS.md`](review/AUDIT_ROUND3_CROSS.md) §1, [`review/code/audit_round3_cross.py`](review/code/audit_round3_cross.py) |
| **R3-M1-2. AGY-3 R18 `R36` 보강 & `R39`–`R41` 감사** | **`R39`: `OK`**, **`R40`: `OK`** (`[1,6]<[7,12]` RUP `81`줄 + $P_5$ `[1..300]` 검증). **`R36`: `보완필요`** (`mod 48`은 해결되었으나 $M_m=\lceil(2^{t_m}+53-f_X)/50\rceil$의 상수 오프셋으로 **25~39개 소수파 구멍 점($p=0$)이 $W_2$로 오분류**됨 → $M_m = \lceil\lfloor(2^{t_m+1}-f_X)/50\rfloor/2\rceil$ 2줄 수정 제시). **`R41`: `보완필요`** ($\theta/2$ 및 $1-\frac{3}{2}\theta$ 전 위상 200개 엄밀 통과, 단 $(4M-f_X, 4M]$의 **$O_{t+2}$ 소수파 침범** $O(1)$ 절단 필요) | **`PROVED-HUMAN`** (`R40`, 및 `R36`·`R41` $O(1)$ 수정 후 `R36`·`R39`·`R41` 조건부 함의) | [`review/AUDIT_ROUND3_CROSS.md`](review/AUDIT_ROUND3_CROSS.md) §2, [`review/code/audit_round3_cross.py`](review/code/audit_round3_cross.py) |
| **R3-M1-3. Room 1 `R11` & `R13` (`ODD-KILL` $T \setminus \mathrm{COR}$) 감사** | **`exactcover.py`가 `fanprove3.py`/`n0calc.py`의 `eff(z) = round(2*scale*z)/(2*scale)` (`scale=200`, 격자 `0.0025`) 반올림을 누락함:**<br>• **`R13(b)` `오류`:** `eff(0.5005) = 0.5000`이므로 짝수 STALL 21개 잔여류가 $x_t \ge 0.5000$에서 전혀 안 덮임(반례: $N=48{,}000 > 42{,}000, q=24{,}001, p=24{,}002 \le A$).<br>• **`R11` `보완필요`:** 비-STALL 2차원 구멍은 `0`개이나 $y_t=0.0100$ 등 1차원 반올림 이음매 선 핀치 존재.<br>• **`R13(a)` `보완필요`:** `(7,1,1)`에서 $g \in \{1,9,\mathbf{17}\}$ 허용 및 `(4,7,1)` `0.495` 경계.<br>• **`R13(c)` `OK`:** $q=0$ 모서리 32개 잔여류 정확. | **`R13(c)`만 `MACHINE-EXACT`**; `R11`·`R13(a,b)`는 반올림 패치 전 **승격 보류** | [`review/AUDIT_ROUND3_CROSS.md`](review/AUDIT_ROUND3_CROSS.md) §3, [`review/code/audit_round3_cross.py`](review/code/audit_round3_cross.py) |
| **R3-M2. $\theta$ 클래스 0 원시 MUS 해부 & 강화 기호 파일럿** | $N=48,64,80$ ($\rho=0.85, 0.92$) 기약 MUS 6건 전수 RUP 인증: **앵커 최소 핵 단 2개(`I1->I2`)**, 넓은 구멍 2-호 AP **0개**, `L3`(3-호 AP만 제거) **구체 SAT**, **$|M^* \cap I_4| = 27\to 38\to 44$ ($I_4$의 88–95% 선형 성장)**. 좁은 구멍 동기화 + Flood $v\le 4$ + 32-기울기 강화 기호 증명기도(음성 대조군 2/2 SAT 통과) 기울기 사이 $\Theta(u)$ 빈틈 때문에 **SAT** 반환 → 유한 기울기 기호 장벽의 원리적 원인 확정 및 중단 기준 도달 | 유한 MUS 6건 **`CERTIFIED`** / 절제 **`MACHINE-EXACT`** / 기호 장벽 원리 규명 | [`review/THETA_CLASS0_ANALYSIS.md`](review/THETA_CLASS0_ANALYSIS.md), [`review/code/analyze_theta_class0_mus.py`](review/code/analyze_theta_class0_mus.py) |
| **R20. 장벽·불가능 주장 감사 (2번 방 Claude)** | AGY-4 정리 2 **OK**(기호 증명기 설계 장벽으로 범위 축소), K3-Rat5 **OK**("ω-SAT" → "모든 유한 P에서 Σ SAT", 도구 한계), **정리 3 오류**(f ≡ g mod 2k 앵커에서 UNSAT; f ≢ g로 한정하면 OK), 따름정리 1b (1) OK·(2) 핵 소멸일 뿐 UNSAT 아님·(3) 틈. 3번 방 R42 **OK**(m ≤ 16 전수 = 트리 컷), R43(1) **OK**, R43(2) 결론 OK·증명 틈 → ×2 순열 증명으로 닫음(m ≤ 40 SAT ⟺ 2^k). 문헌 대조: R43(2)는 Nathanson 1977·Goh–Zhao 2021의 정수 판, 홀짝 구조는 Sharma 2009 | 감사 판정 (다른 방 감사) | [`review/AUDIT_R20_BARRIERS.md`](review/AUDIT_R20_BARRIERS.md), [`review/LIT_3AP_PERM.md`](review/LIT_3AP_PERM.md), [`review/code/r20_audit_barriers.py`](review/code/r20_audit_barriers.py) |
| **R21. Theorem W 문헌 확인·재현 (2번 방 Claude)** | **W·B는 Lopez Theorem K(d = 1, Lean)의 특수 경우로 이미 알려짐.** PM §H 창 실험 (a)~(e) 독립 재현 전부 일치, (a) 문턱은 실제로 M ≥ 24(PM 스크립트도 동일). 고립 구멍 탈출 배치 K=12, c=3, M=24 재현(앵커 = 짝수, 순서 E¹⁸O¹⁷, 별도 검사기 통과). Yu 논문은 PDF 미열람 → 진술만 기록. Peng Lean 빌드 미완(Lean 도구·Mathlib 캐시 접근 없음) | 문헌 확인 + 재현 | [`review/LIT_BEATTY.md`](review/LIT_BEATTY.md), [`review/REPRO_WYTHOFF.md`](review/REPRO_WYTHOFF.md), [`review/AUDIT_YU.md`](review/AUDIT_YU.md), [`review/code/r21_wythoff.py`](review/code/r21_wythoff.py) |

---

## 재현 명령

```bash
# [R20, 2번 방 Claude] 장벽 주장 감사 + 3번 방 R42/R43 + AGY-2 표본 재확인 (~1분)
python3 review/code/r20_audit_barriers.py

# [Round 3 임무 1] 최신 3대 돌파구 적대적 교차 감사 전체 재현 (~18초)
python3 review/code/audit_round3_cross.py

# [Round 3 임무 2] Lopez theta 클래스 0 기약 MUS(N=48,64,80) RUP 인증 + 4단계 절제 + 강화 기호 증명기 (~7분)
python3 review/code/analyze_theta_class0_mus.py

# [Round 1-2] Lopez hole_gadget_5H 전-H >= 1 및 theta 클래스 1 RUP 인증 + 1차 교차 감사
python3 review/code/run_all_lopez_audit.py
python3 review/code/audit_round_cross.py
```

---

## 생성·갱신 파일 목록 (`agy-lopez-audit`)

- `STATUS.md` (본 누적 상태 문서)
- **R20 신규 산출물 (2번 방 Claude):** `review/AUDIT_R20_BARRIERS.md`, `review/LIT_3AP_PERM.md`, `review/code/r20_audit_barriers.py` (+ `r20_audit_barriers_results.json`), `review/code/c2_decide.py` (2번 방 자체 정확 판정기 사본)
- **Round 3 신규 산출물:**
  - `review/AUDIT_ROUND3_CROSS.md` (AGY-4 `B1`/`B3`, AGY-3 R18 `R36`·`R39`–`R41`, Room 1 `R11`·`R13` 적대적 교차 감사 보고서)
  - `review/THETA_CLASS0_ANALYSIS.md` ($\theta$ 클래스 0 원시 기약 MUS 해부, 4단계 절제, 강화 기호 장벽 규명 보고서)
  - `review/code/audit_round3_cross.py` (+ `review/code/audit_round3_cross_results.json`)
  - `review/code/analyze_theta_class0_mus.py` (+ `review/code/analyze_theta_class0_mus_results.json`)
- **Round 1–2 산출물:**
  - `review/AUDIT_LOPEZ_HOLE.md`, `review/AUDIT_ROUND_CROSS.md`, `review/THETA_CLASS0_PILOT.md`
  - `review/code/{common_audit.py, rup_check_fast.c, verify_gadget_p.py, certify_hole_5H_symbolic.py, certify_hole_5H_finite.py, verify_theta_class1.py, run_all_lopez_audit.py, audit_round_cross.py, pilot_theta_class0.py}` 및 결과 JSON

---

## 막다른 길 / 한계 기록

1. **$\theta$ 클래스 0에 대한 유한 기울기 기호 사다리 접근의 원리적 한계 (확정):** 점-기약 MUS가 $I_4$ 전체 연속 정수의 80–95%($\Theta(N)$개 점)를 요구하고 단 1점만 빠져도 SAT가 되므로, 유한 $S$개 기울기 $\{a_r u + k\}$ 표집을 늘리거나 구간 내부 Flood 차수($v \le 4$)·좁은 구멍 동기화를 추가하는 방식만으로는 $\theta$ 클래스 0을 닫을 수 없다.
2. **Room 1 `scale = 200` 반올림 격자(`0.0025`) 해상도 한계:** 명목 겹침폭 `0.001`이나 `b = 0.5005`는 `scale = 200`에서 `eff()`에 의해 삼켜지므로, `scale = 200`을 유지하려면 반드시 격자 단위(`0.0025`) 이상의 명목 여유를 주어야 한다.

---

## 다음 라운드 제안
**R20 (2번 방 Claude) 기준:**
1. **Lopez hole theorem(θ 클래스 1) 재감사**: AGY-2는 CERTIFIED로 판정했으나 다른 방의 감사를 거치지 않았습니다. 4번 방 W-H/θ 클래스 0 결과를 보고 우선순위를 정합니다.
2. **"아직 아무도 감사하지 않음" 남은 칸**: 3번 방 R44(이분법 증명 점검), R45(L ≤ 160 계측 표본 재현), AGY-4 C1(K3 39종 표본 재현)·Seam-Break 추측의 진술 정리.
3. Nathanson 1977 원문 확인(R43(2)를 "같음"으로 올릴 수 있는지).

**(이하 AGY-2 R3 제안, 기록용)**

1. **즉시 승격 가능 항목(`pm/KNOWN_RESULTS.md`):** AGY-4 `B1`(정리 1 & 따름정리 1a, `PROVED-HUMAN`) 및 `B3` 유한 전이(`CERTIFIED`), AGY-3 `Lemma R40`(`PROVED-HUMAN`), 그리고 AGY-3 `R36`($M_m$ 상단 정렬 2줄 수정 후)·`R39`·`R41`($4M-f_X$ 상단 절단 후) 조건부 함의 정리.
2. **Room 1 긴급 패치 권고:** (i) `exactcover.py`에 `eff()` 반영, (ii) 자유-$g$ 상단을 `0.011 -> 0.013` (`eff = 0.0125 > 0.0100`) 및 적응 분할 최소 겹침을 `ov >= 0.003`으로 패치, (iii) 짝수 STALL 21개 잔여류에 대해 `b = 0.5025` (`eff = 0.5025`)가 실제로 증명 가능한지 테스트(만약 홀수 가족처럼 `0.5000` 대칭 장벽에 막히면 짝수 STALL 21개 잔여류도 유한 차트 `R13(a)`와 동일하게 다뤄야 함!).
3. **$\theta$ 클래스 0 비국소 3-구간 보조정리 설계:** 시드 앵커 쌍 $\{x_0, x_0+1\} \subset I_1 \to \{2x_0, 2x_0+1\} \subset I_2 \to \{3x_0, 3x_0+1, 3x_0+2\} \subset I_4$와 조밀 3-호 등차 격자 $(I_2, I_3, I_4)$의 상호작용을 직접 다루는 **비국소 교차-구간 순서/밀도 보조정리** 정립.
