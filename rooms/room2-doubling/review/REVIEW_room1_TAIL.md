# REVIEW_room1_TAIL — "GAP-RES는 조립에서 충분히 큰 N(꼬리)으로만 쓰인다"는 1번 방 판독의 적대적 검토 (2번 방, R19)

- 대상: room1-gapres 44f241f, STATUS §8 Q2. 현재 브랜치 머리(7369789)의 §4도 "조립에는 꼬리 성질로 충분"을 전제로 N ∈ [141, 400) 작업을 중단했습니다.
- 원문: Kasel 저장소 a62a8395의 notes/50, 72, 77, 84, 86(읽기 전용).
- 판정: **결론은 맞음, 근거와 범위는 수정 필요.** 아래 ①~⑤를 정정 조건으로 붙입니다.

## 0. 질문의 정확한 형태

| 질문 | 판정 |
|---|---|
| 조립이 CI(m) 핵심·GAP-RES를 **모든 척도 m ≥ 16/48**에서 요구하는가 | **아니오.** 소비처의 결론은 "충분히 큰 j"와 "cofinitely many anchors"뿐입니다(§1). |
| **유한 개를 뺀 모든 척도**(꼬리, cofinite)면 되는가 | **예.** |
| **무한히 많은 척도**(희소할 수 있음)면 되는가 | **아니오.** 지금 형태의 GAP-AFFORD′와 맞물리지 않습니다(§2). |

## 1. 소비 경로 (원문)

조립 정리(notes/50 §5)의 가정 (iii)은 §2a의 sub-pool입니다. 증명 모양은 이렇게 적혀 있습니다.

> "In Case 2, (iii) closes the coupled core at every large anchor; T-TEL″ (...) then forces the infinite disjoint fresh-payment system" (notes/50 §5)

(iii)을 소비하는 것은 T-TEL″ 하나뿐입니다(notes/50 §2b, notes/72 §6). T-TEL″의 가정과 결론은 다음과 같습니다.

- **가정 [N6a]:** "the coupled core fires at every anchor m ≥ 16 (bal) / m ≥ 48 (const (2,2,2))"(notes/72 §6). notes/50 행 357의 "fires for ALL m (bal ≥ 16; const (2,2,2) ≥ 48)"과 같은 문장입니다.
- **같은 정리의 다른 가정 [D1+D2]:** 이 가정의 적용 범위부터가 "cofinitely many anchors of every Case-2 pair"입니다.
- **결론 1(J-DOWN):** "for all large j, some team has Inv_T(N_j) ≥ 1".
- **결론 2(T-LEDGER):** 4-진 부분열을 따라 "≥ 1 fresh pair per two octaves, forever".
- J-DOWN은 국소적입니다. 척도 m의 붕괴 칸을 바로 다음 앵커(m → 2m)의 결론으로 옮길 뿐이고, 작은 척도로 내려가는 귀납을 쓰지 않습니다(notes/50 §2b, "J-DOWN [PROVED] + core ──► no zero anchors (..., M ≥ 32)").

따라서 m ≥ 16/48의 "모든"은 문장 형태일 뿐입니다. 정리가 실제로 쓰는 것은 결국 모든 앵커, 곧 꼬리입니다. 유한 개의 척도를 빼도 결론 1·2는 "for all large j" 형태 그대로 성립합니다. 명시적 하한 16/48이 의미를 갖는 곳은 유한 척도 강화 층(J-BOOT, CMIN/FHALF)입니다. notes/50 §5는 이 층을 "harden the graph but do not gate it"이라고 적었습니다.

## 2. "무한히 많은 척도"로는 안 되는 이유

- T-TEL″이 GAP-AFFORD′에 넘기는 것은 **밀도**입니다. notes/50 §6 행 356(GAP-AFFORD′)의 진술은 "cannot fund the T-TEL″ mint system (≥ 1 displaced value per 2 octaves) forever"입니다.
- 핵심이 희소한 척도열 m_k에서만 성립한다고 해 봅시다. 그러면 J-DOWN은 그 m_k 근처의 앵커에서만 지불을 강제합니다. T-LEDGER의 "두 옥타브마다 1"은 성립하지 않고, 수요는 발산하되 비율을 모르는 체계가 됩니다.
- 이 경우 공급 상한 쪽이 "임의의 발산 수요를 막는다"는 더 강한 형태가 되어야 합니다. 지금의 GAP-AFFORD′보다 강하고, Kasel 틀 안에 그런 진술은 없습니다.
- D1+D2도 "cofinitely"로 적혀 있어서, 희소 척도로 바꾸면 T-TEL″의 가정 자체가 달라집니다.

## 3. 1번 방 근거의 하나하나 판정

| 1번 방 근거 | 판정 |
|---|---|
| 1. notes/50 §0(N4: "infinitely many"/"presence diverges") | **무관.** N4는 Case 1/2 분기의 정의입니다. 핵심 정리가 몇 개의 척도에서 필요한지와는 상관없습니다. |
| 2. N1/T-PIN("fixed pair + infinitely many disjoint UNSAT windows") | **무관하고 오도적.** 이것은 Case 1(N1)의 사살 원리입니다. 그대로 옮기면 "무한히 많은 척도면 된다"는 틀린 결론이 나옵니다(§2). |
| 3. §2b "GAP-J-schema large-M = GAP-N6a verbatim", 작은 M은 J-BOOT | **유효.** 꼬리 판독의 직접 근거입니다. |
| 4. §2d "forever" | 부분적. "forever"는 꼬리와 맞지만, 밀도(두 옥타브마다 1)가 함께 소비된다는 점을 빼면 §2의 함정을 놓칩니다. |
| 5. 행 357 "ALL m (bal ≥ 16; const ≥ 48)" | 판독 정확. 명시 하한은 문장 형태이고, 소비는 §1처럼 꼬리입니다. |
| "uniformly in the window length"(notes/84 §0) = 분류는 균일, 소비는 꼬리 | **맞음. 다만 ③·④의 단서가 필요합니다.** |

## 4. 정정 조건 (1번 방에 전달할 것)

1. **근거 교체.** 근거 1·2를 빼고, notes/72 §6 T-TEL″(가정 [N6a]·[D1+D2]의 "cofinitely", 결론의 "for all large j")와 notes/50 §5("at every large anchor")를 주 근거로 쓰십시오.
2. **꼬리 ≠ 무한히 많은 척도.** "유한 개 예외를 허용하는 꼬리"는 맞지만, 이것을 "무한히 많은 척도"로 약화하면 안 됩니다(§2).
3. **균일 N₀는 GAP-RES 전체를 덮어야 합니다.** 1번 방의 R1은 영역 D(0.001 < q/N < 0.47, g < 0.47N − q, 홀수 g, COR = {7q + 10g ≤ 2N} 제외)만 덮습니다. 꼬리 판독이 조립에 쓰이려면 같은 N₀ 하나가 다음을 모두 덮어야 합니다.
   - D 밖: q < 0.001N, p ≥ 0.47N(1번 방 Q1이 스스로 "포함되지 않는다"고 적음), 고단 날개(high wing), 홀수 정체 모서리(q ≥ M − 8).
   - 짝수 g: H-LAT(8 | g)와 LAT-LOW.
   - notes/77 §7의 나머지 sub-pool 항목: ThW1′-ROBUST/-TOL, DICH-F2/CASC, SPLIT, LLOP-α/β, (OV-∀).

   "덮개가 유한하므로 균일한 N₀가 존재한다"는 D 위에서만 맞습니다. 칸 경계 근처 N₀가 1/δ로 커지므로, 닫힌 덮개의 유한성(각 칸의 열린 내부가 아니라 겹치는 칸)이 실제로 성립하는지 확인해야 합니다.
4. **기본 창 N/8.** CLIQUE-HALVE(notes/84 §7.2)는 길이 N의 창의 살아 있는 클리크를 세 단계 내려 **길이 ≈ N/8의 기본 창**으로 옮깁니다. α-UNIFORM의 (α-3) SPAN-4는 그 기본 창에서 소비됩니다. 따라서 분류가 N ≥ N₀에서만 성립하면 α 조립의 실효 문턱은 약 8N₀입니다. 그보다 작은 기본 창은 따로 닫아야 합니다(유한하므로 계산으로 가능). 꼬리 판독은 유지되지만, 1번 방이 말하는 N₀와 조립이 필요로 하는 척도 문턱은 같지 않습니다.
5. **명시 상수의 역할.** 16/48 같은 명시 하한, 그리고 N ∈ [141, 400)이나 500~10⁴ 구간 작업은 조립을 막지(gate) 않습니다. 필요한 곳은 J-BOOT 쪽 유한 척도 강화뿐입니다. PM의 중단 지시는 이 판독과 맞습니다. 다만 ③의 "D 밖" 부분과 ④의 기본 창은 중간 구간이 아니라 **영역** 문제이므로, 중단 대상에 넣으면 안 됩니다.

## 5. 한 줄 메시지 (1번 방에)

> 꼬리 판독 OK. 단 근거는 notes/72 §6(T-TEL″: "cofinitely many anchors", "for all large j")로 바꾸고, N1/T-PIN 근거는 빼 주세요(무한히 많은 척도로는 안 됨: AFFORD′가 두 옥타브당 1의 밀도를 소비). 균일 N₀는 D 밖(q < 0.001N, p ≥ 0.47N, high wing, 정체 모서리)과 짝수 g까지 덮어야 하고, α 조립은 기본 창 N/8에서 소비되므로 실효 문턱은 약 8N₀입니다.
