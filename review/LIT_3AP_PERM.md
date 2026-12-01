# LIT_3AP_PERM — 3-AP 없는 순열의 알려진 구조 결과와 3번 방 R40·R42·R43·R44의 관계 (감사 방, R20)

- 목적: R42·R43(및 R40·R44)이 "permutations avoiding arithmetic progressions" 문헌의 결과와 겹치는지 판정합니다. 특히 "홀짝 분할 구조"와 "AB^{m−1}A ⟺ m = 2^k"가 이미 알려졌는지 봅니다.
- 방법: 웹 검색 후 원문(또는 arXiv 판)을 읽었습니다. Nathanson 1977과 DEGS 1977 원문은 열람하지 못했고, 후속 논문의 인용 문장으로만 확인했습니다. 해당 칸에 표시해 두었습니다.
- 관계 기호: **같음**(같은 진술), **따름**(문헌 결과에서 바로 나옴), **같은 기제**(진술은 다르지만 증명 원리가 같음), **새로움**(찾은 문헌에 없음; "알려지지 않았다"는 뜻은 아님).

## 1. 출처별 정확한 진술

| # | 출처 | 진술(요지, 원문 번호) | 열람 |
|---|---|---|---|
| L1 | J. A. Davis, R. C. Entringer, R. L. Graham, G. J. Simmons, *On permutations containing no long arithmetic progressions*, Acta Arith. 34 (1977) 81–90 | ℕ의 모든 순열은 단조 3-AP를 포함함; 5-AP 없는 ℕ 순열, 7-AP 없는 ℤ 순열 존재; [n]의 3-AP 없는 순열 수 M(n)에 대해 2^{n−1} ≤ M(n) ≤ ⌊(n+1)/2⌋!⌈(n+1)/2⌉!; M(2n) ≥ 2M(n)², M(2n+1) ≥ 2M(n)M(n+1)(재귀 홀짝 구성). "mod n 3-AP를 피하도록 [1, n]을 순열화"라는 개념도 여기서 정의됨 | 후속 논문 인용으로만 |
| L2 | M. B. Nathanson, *Permutations, periodicity, and chaos*, J. Combin. Theory Ser. A 22 (1977) 61–68 | n이 3-permissible(곧 [1, n]을 mod n 3-AP 없이 순열화 가능) ⟺ **n은 2의 거듭제곱** | Adenwalla의 인용으로만(원문·증명 미확인) |
| L3 | A. Sharma, *Enumerating permutations that avoid three term arithmetic progressions*, Electron. J. Combin. 16 (2009) R63 | M(n) ≤ 2.7^n/21 (n ≥ 11). 홀짝 구조: Prop 2.1 첫·끝 원소의 홀짝이 다름; Thm 2.1 (홀수로 시작하는 순열에서) 평균이 짝수인 두 홀수는 둘 다 평균보다 왼쪽, 평균이 홀수인 두 짝수는 둘 다 오른쪽; Cor 2.2.2 첫 ⌊(n+1)/4⌋개는 같은 홀짝; Thm 2.3 첫 ⌊(⌊n/2^j⌋+1)/4⌋개는 mod 2^{j+1}로 합동; **Cor 2.7.2 양 끝 각각에서 적어도 ⌊n/2⌋ − 6개가 같은 홀짝**; Prop 2.8–2.10 첫 두 원소는 n의 크기에 따라 mod 4q 또는 mod 8q로 합동(q = 2^{k−4}, 2^k ≤ n < 2^{k+1}) | 원문 PDF |
| L4 | T. D. LeSaulnier, S. Vijay, *On permutations avoiding arithmetic progressions* (arXiv:1004.1740, 2010; 학술지 판 서지는 확인 못 함) | M(n) ≥ ½·c^n (c ≈ 2.152, n ≥ 8) → lim M(n+1)/M(n) = 2는 거짓; ℕ의 모든 순열은 **홀수 공차** 3-AP를 포함하나 홀수 공차 4-AP 없는 순열은 존재; α(4) = 1, α(3) ≥ 1/2, β(4) ≥ 1/3, β(3) ≥ 1/4 | arXiv 판 |
| L5 | M. K. Goh, R. Y. Zhao, *Arithmetic subsequences in a random ordering of an additive set*, Integers 21 (2021) A89 (arXiv:2012.12339) | Thm 8: ℤ/nℤ의 3-AP 부분열 없는 순서 수 = **2^{n−1} (n = 2^m), 그 밖에는 0**. n = 2^m에서 그런 순서는 **한 홀짝 클래스 전체 다음 다른 클래스 전체**이고, 각 반은 ℤ_{n/2}의 그런 순서(재귀) | arXiv 초록·요약 |
| L6 | S. Adenwalla, *Avoiding monotone arithmetic progressions in permutations of integers* (arXiv:2211.04451, v7 2024) | Thm 12: [1, 2^k]의 mod 2^k 3-AP 없는 순열은 정확히 "a, a + 2^{k−1}, [a + m2^{k−2}]′, …, [a + m]′" 꼴(첫 두 원소의 차이가 n/2인 블록 구조), 개수 2^{2^k−1}. Nathanson 결과(L2)를 Lemma 10에서 다시 유도 | arXiv 판 |
| L7 | P. Hegarty, A. Martinsson, *Permutations destroying arithmetic progressions in finite cyclic groups*, Electron. J. Combin. 22(4) (2015) P4.39 | (다른 개념: π가 3-AP를 3-AP가 아닌 것으로 보냄) 큰 n과 p ≡ 3 (mod 8) 소수에서 존재. 저자들도 DEGS 개념과 다르다고 명시 | 초록 |
| L8 | G. Károlyi, P. Komjáth, *Well ordering groups with no monotone arithmetic progressions*, Order 34 (2017) 299–306 | (Adenwalla가 L2의 다른 증명으로 인용) | 미열람 |

## 2. 우리 결과와의 관계

| 우리 결과 | 가장 가까운 문헌 | 관계 | 설명 |
|---|---|---|---|
| **R43(2)** AB^{m−1}A: 길이 m+1 AP에서 두 끝점이 먼저 오는 3-AP 없는 순서 ⟺ m = 2^k | L2 Nathanson(ℤ_n 3-permissible ⟺ n = 2^k), L5 Goh–Zhao Thm 8, L6 Thm 12(ℤ_{2^k} 순서의 첫 두 원소 차 = n/2), L3 Prop 2.8–2.10 | **같은 기제, 진술 형태는 새로움** | 이 형태(정수 AP, 끝점 둘이 먼저)는 찾은 문헌에 없습니다. 그러나 "2의 거듭제곱에서만 가능"이라는 결론과 증명 원리(홀수 부분에서 ×2가 순열이 되어 순환 모순, 2-진 재귀 구성)는 ℤ_n 판(L2, L5)과 같습니다. 2번 방 대체 증명(AUDIT_R20_BARRIERS ④-a)은 정확히 ×2 순열 논증입니다. 정수 판과 순환 판의 직접 동치 사상은 확인하지 못해 "따름"으로 적지 않았습니다. L3 Prop 2.8–2.10(첫 두 원소가 높은 2-거듭제곱으로 합동)도 같은 현상의 완전 구간판입니다. **권고: R43(2)를 "새 정리"가 아니라 "Nathanson 1977 / Goh–Zhao 2021의 정수 AP 판(끝점 고정)"으로 인용과 함께 적을 것** |
| **R43** 따름정리(A_q 컷이 L = 3q에서 UNSAT) | 없음 | **새로움**(쉬운 따름) | R43(2)를 A_q의 홀수 열에 적용한 것 |
| **R43(1)** 소수 교대 컷 A_q의 내주 = ord_q(2) | 없음 | **새로움**(초등적) | ℤ_q^× 위 ×2 순열의 순환 구조. 문헌의 ℤ_n 논증(L2, L5)이 쓰는 대상과 같은 순열 |
| **R42** ℤ_m (G_A, G_B) 비순환 컷 = 2진 트리 컷 역상, 균형 비순환 컷은 홀짝뿐, 개수 2(4^{v₂m} − 1)/3 | L5 Thm 8(ℤ_{2^m}의 3-free 순서는 홀짝 반 + 재귀), L6 Thm 12, L2 | **부분적으로 따름, 일반 분류는 새로움** | ℤ_m의 3-free 순서가 있으면 그 앞부분·뒷부분 컷은 비순환입니다. 그래서 L5의 "앞 절반 = 한 홀짝 클래스"는 R42의 균형 경우와 맞물리고, 홀수 m에서 컷이 없다는 것은 L2의 홀수 부분과 같은 방향입니다. 그러나 R42는 순서 전체가 아니라 **컷 하나의 비순환성**만 가정하고(더 약한 가정), 모든 m과 불균형 컷까지 분류합니다. 찾은 문헌에는 이 분류가 없습니다. 증명 기제(싱크·소스 반사 → 평행이동 불변 → 2-진 귀납)도 문헌 요약에서 보이지 않았습니다 |
| **R40(1)** 컷 A ≺ B에서 4-AP 패턴 ABBA/BAAB 금지 | 없음(초등) | **새로움(초등, 사실상 민속)** | 두 줄 논증 |
| **R40(3)** 순수 밀도로는 MP가 거짓(P₅ = {x ≢ 4 mod 5}, 밀도 0.8, 유한 창마다 홀짝 편향 0인 순서) | L4 α(3) ≥ 1/2, KNOWN_RESULTS §C Geneson 2026 α ≥ 2/3 | **새로움(유한 창 진술)** | 문헌의 밀도 결과는 무한 집합의 permutability에 대한 것입니다. P₅ 자체는 잉여류 합집합이라 Cor. 3로 permutable이 아니므로, R40(3)은 유한 창의 홀짝 구조에 대한 반례로만 읽어야 합니다(AUDIT_R20_BARRIERS ②와 같은 주의) |
| **R44(2)** 순수 샌드위치 E₁ ≺ O ≺ E₂에서 e₁ ≢ e₂ (mod 4)이면 평균이 홀수 → 단조 3-AP | L3 Thm 2.1(평균이 홀수인 두 짝수는 둘 다 평균 오른쪽) | **같은 기제** | Sharma Thm 2.1은 완전 구간에서 "두 짝수의 홀수 평균은 두 짝수보다 먼저"를 말합니다. R44(2)는 같은 관찰을 부분집합 W ⊆ [1, L]의 샌드위치에 쓴 것입니다 |
| **R44(1)** 3-블록 샌드위치 이분법(삭제 k개로 홀짝 분리가 안 되면 크기 ⌊k/3⌋ 샌드위치) | 없음 | **새로움(초등 조합)** | 0/1 열에 대한 일반 사실이며, 3-AP와 무관 |
| **MP / R45의 "완전 구간 r_all = 2–3, 내부 O(1)"** | L3 Cor 2.7.2(양 끝 각각 ⌊n/2⌋ − 6개 같은 홀짝), Prop 2.1, L5(ℤ_{2^m}) | **완전 구간 경우는 알려짐; 조밀 무작위 부분집합 MP는 새로움** | Sharma는 [n] 전체의 3-free 순열이 거의 홀짝 분리됨(가운데 ≤ 약 12개 예외)을 증명했습니다. R45의 Complete(1.000) 계측(예외 2–3)은 이것과 맞습니다. 3번 방의 MP(p, δ)는 "조밀 의사무작위 W ⊆ [1, L]"로의 일반화이며, 찾은 문헌에는 없습니다. **Sharma의 증명 기법(Thm 2.1·2.2의 교환 불가 쌍, Lemma 2.1의 2-진 귀납)은 MP 증명 시도에 직접 참고할 가치가 있습니다** |

## 3. 정리

1. "AB^{m−1}A ⟺ m = 2^k"는 **진술 형태로는 새롭지만 결론과 기제는 Nathanson 1977(ℤ_n은 n = 2^k일 때만 mod n 3-AP 없이 순열화 가능)과 Goh–Zhao 2021 Thm 8의 정수 판**입니다. 인용 없이 "새 정리"로 쓰면 안 됩니다.
2. "홀짝 분할 구조"는 **완전 구간에서는 Sharma 2009**(Cor 2.7.2, Thm 2.1, Prop 2.1), **ℤ_{2^m}에서는 Goh–Zhao 2021 / Adenwalla Thm 12**가 이미 증명했습니다. 3번 방의 새 부분은 (a) 부분집합(조밀 의사무작위) 판 MP, (b) 컷 하나의 비순환성만 쓰는 R42 분류입니다.
3. LeSaulnier–Vijay 2011은 홀수 공차와 밀도에 대한 결과로, R40~R45와 직접 겹치지 않습니다.
4. 열람하지 못한 원문(DEGS 1977 본문, Nathanson 1977, Károlyi–Komjáth 2017)은 PM이 필요하면 도서관 사본으로 확인해야 합니다. 특히 Nathanson의 증명이 ×2 순환 논증인지 확인하면 R43(2)를 "같음"으로 올릴 수 있습니다.

## 출처

- DEGS 1977: Acta Arith. 34 (1977) 81–90, doi:10.4064/aa-34-1-81-90
- Nathanson 1977: J. Combin. Theory Ser. A 22(1) (1977) 61–68 (Adenwalla arXiv:2211.04451의 인용)
- Sharma 2009: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1r63
- LeSaulnier–Vijay: https://arxiv.org/abs/1004.1740
- Goh–Zhao: https://arxiv.org/abs/2012.12339
- Adenwalla: https://arxiv.org/abs/2211.04451
- Hegarty–Martinsson: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v22i4p39
