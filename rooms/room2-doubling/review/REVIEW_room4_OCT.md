# REVIEW_room4_OCT — 4번 방 Lemma OCT, Theorem LAT4의 적대적 검증 (2번 방, R17)

- 대상: origin/room4-cex 7204edc, `lemma_drafts.md` Addendum 5 §0~§4. 읽기 전용으로 검토했습니다.
- 대조 자료: origin/main `chart_lemma.md`(Lemma 1′, Theorem 2, Corollary 3, §2b), Lopez `Erdos197Interval.gadget`.
- 계산: `code/r17_checks.py`(K5, K4), `data/r17_checks.json`
- 판정 기호: **OK** / **틈** / **오류**

## 요약
| 대상 | 판정 | 핵심 |
|---|---|---|
| R34 Lemma OCT (§1) | **OK** | 산술 M′ − 2M = (a − 2s − s′)/d 전수 확인(d = 2..16, t = 6..40, 실패 0). main §2b의 창 계산과 같은 내용입니다. |
| R36 Theorem LAT4 (§2) | **OK — main Corollary 3(q = 4, C = 0)의 재증명이며 그보다 넓지 않음** | 새로 더한 것은 "블록별 격자이면 각 팀이 클래스 단면 하나를 통째로 가진다"는 자명한 분류뿐입니다. |
| §3 구멍 뚫린 준격자 | **OK** | "한 팀의 단면만 구멍이 뚫리면 다른 팀이 통째 단면을 가져 죽는다"는 맞습니다. |
| §4 det34 Theorem C 위임 | **틈(적용 누락)** | §3의 논증이 d = 7에서 det34 Theorem C 색칠을 구멍과 무관하게 바로 죽입니다. §4는 이를 3번 방 R28("감싸지 않는 구멍")에 넘겨 범위를 좁게 적었습니다. |

## R34 Lemma OCT
**다시 쓴 진술.** d ≥ 1, 고정 앵커 a, a+d ∈ X(a ≡ c mod d)를 둡니다. O_t의 클래스 c 원소를 2^t + s, …, 2^{t+1} − s′(1 ≤ s ≤ d, 0 ≤ s′ < d)라 할 때, a ≥ 2s + s′ + 6d이고 X가 무한히 많은 t에서 그 단면을 통째로 가지면 X는 permutable이 아닙니다.

**숨은 가정.**
- s, s′은 t mod (d의 위수)에 따라 바뀝니다. 모든 t에 균일한 조건은 a ≥ 2d + (d−1) + 6d = 9d − 1입니다(원문의 "≈ 9d"와 같음).
- 앵커는 고정이어야 하고, 단면의 블록과 무관하게 앞선 블록에 있어도 됩니다.

**단계 점검.**
1. M = (2^t + s − a)/d는 2^t + s ≡ c ≡ a (mod d)라 정수입니다. ✓
2. M′ = (2^{t+1} − s′ − a)/d = 2M + (a − 2s − s′)/d. **K5:** d = 2..16, t = 6..40, 모든 클래스에서 항등식과 정수성 실패 0. ✓
3. a ≥ 2s + s′ + 6d ⇒ M′ ≥ 2M + 6 ⇒ a + d·[M, 2M+6] ⊆ 단면 ⊆ X. ✓
4. M ≥ 8은 t가 크면 성립합니다. 진술에 명시가 없지만 자명합니다. ✓
5. R30(= main Lemma 1′ = Lopez Corollary I의 차트판)을 적용합니다. ✓
6. 정확 검사: d = 4, t = 8, 클래스 1에서 문턱 a = 29 = 2·1 + 3 + 24입니다. 이 방에서도 s = 1(257), s′ = 3(509)로 계산해 일치합니다.

**판정: OK.**
- 기존 결과와의 관계: main §2b의 창 구간 ((2^m − α)/q, (2^{m+1} − α − 6q)/(2q)], 길이 (α − 6q)/(2q) ≥ 1(α ≥ 8q)과 같은 계산입니다. Lemma OCT는 그 경계 버전(단면의 실제 끝 s, s′을 반영해 문턱을 2s + s′ + 6d로 날카롭게 한 것)입니다.
- 4번 방 스스로 §0에서 "the core of this addendum is NOT new"라고 밝혔고, 그 평가가 정확합니다.

## R36 Theorem LAT4
**다시 쓴 진술.** 블록별 mod-4 격자 색칠(모든 큰 블록에서 mod 4의 각 클래스가 단색)은 무효입니다. 두 팀 모두, 무한히 자주 단면을 가지면 permutable이 아닙니다.

**단계 점검.**
1. 각 블록에서 무엇이든 가진 팀은 단면을 적어도 하나 통째로 가집니다. 정의상 자명합니다. ✓
2. 비둘기집으로 고정 클래스 c를 X가 무한히 많은 블록에서 가집니다. ✓
3. 같은 블록 안의 연속 클래스 원소 둘을 앵커로 잡습니다(a ≥ 36, 2^t ≥ 64면 존재). ✓
4. Lemma OCT를 적용합니다. ✓
5. "한 팀이 결국 통째 블록에서 비면": 다른 팀이 블록 전체를 가지므로 Theorem 2(C = 0)로 죽습니다. 무효성은 그대로입니다. ✓

**Corollary 3과의 관계 (PM 질문).** main Corollary 3의 가정은 "클래스 단면 {u ∈ B(m) : u ≡ r (mod q)}이 무한히 많은 m에서 T에 (C개 예외 이하로) 들어 있다"입니다.
- LAT4는 1–2단계에서 바로 그 가정(q = 4, C = 0)을 만들고, 3–4단계는 Corollary 3의 증명(§2b 경로)을 그대로 반복합니다.
- 따라서 **LAT4는 Corollary 3(q = 4, C = 0)의 재증명이며 그보다 넓지 않습니다.**
- 범위를 넓히는 부분(§3: 유계 예외, 한쪽만 뚫린 비유계 구멍)도 Corollary 3(유계 C)과 같은 "통째 단면" 논증의 직접 적용입니다.
- 4번 방 표의 "(Or main Corollary 3 with q = 4, C = 0.)"라는 괄호가 정확합니다.

**판정: OK(새 정리 아님).** 4번 방 STATUS 등급은 "기존 결과(main Cor. 3 / Kasel ALT-DEAD)의 재유도"로 적는 것이 맞습니다.

## §3, §4
- §3의 "Unbounded punctures that leave the OTHER team's sections clean … dead": 맞습니다(다수 블록 통째 단면 + Lemma OCT).
- **§4 틈:** "Instances settled elsewhere: det34 Theorem C colourings (room 3 R28, … holes not wrapping λ = 0)"는 범위를 좁게 적었습니다.
  - det34에서 X 자신의 구멍은 X-소수 블록에만 있습니다. 그래서 §3의 논증이 d = 7로 그대로 적용되어 **모든** det34 기반 색칠(감싸는 구멍 포함)이 죽습니다. REVIEW_room3_R28.md ③′의 K4에서 감싸는 구멍 색칠 496창 위반 0을 확인했습니다.
  - 즉 4번 방은 이미 가진 도구로 3번 방의 "Not covered"를 메울 수 있었습니다.
- §4의 quarter-cell 준격자(rotlin/rotlog): 클래스 run 비율 ≤ 1.75라 Lemma OCT가 적용되지 않는다는 서술은 맞습니다. 이 영역이 Corollary 3 밖에 남는 진짜 후보(2-adic split)라는 판단에 동의합니다.

## 4번 방에 보낼 한 줄 수정 문구
> [2번 방 검증 R17] (1) Theorem LAT4는 main chart_lemma.md Corollary 3(q=4, C=0)의 재증명이며 그보다 넓지 않음 — STATUS 등급을 '기존 결과 재유도'로 표기할 것. Lemma OCT는 main §2b 창 계산의 날카로운 판(문턱 2s+s′+6d)으로 OK. (2) Addendum 5 §4의 'det34 Theorem C (room 3 R28, holes not wrapping λ=0)'는 좁게 적은 것: §3의 논증(다수 블록 통째 단면, d=7)이 감싸는 구멍까지 모든 det34 기반 색칠을 죽인다(= Corollary 3, q=7). 그렇게 고칠 것.
