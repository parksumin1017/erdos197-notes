# room4-cex STATUS
- 방/세션: 4번 방 (GAP-AFFORD′ #4 증거 색칠) / 갱신: 2026-11-29 23:02 KST / 기준 main 커밋: fc6c74f

## 1. 한 줄 요약
교대 소유 + 소수팀 간격 ≥ 3에서, ω-열거의 "이른 반사점 쌍"이 큰 창마다 소수팀 전원의 변위(WMD)를 강제하고(Lemma EP, 손 증명), 여기에 단일 사용과 mod 4 분할을 더하면 M=8·12의 4블록 유한 모델이 UNSAT이 된다(Lemma P5·Q4 등 짧은 순환 증명서). 그러나 "큰 창마다 짧은 순환 배치가 반드시 존재한다"는 존재 보조정리는 미해결이며, P5 하나로는 거짓이다.

## 2. 결과 표
경로는 `rooms/room4-cex/` 기준. 재현 명령은 `code/`에서 실행(스크립트가 `/root/gapafford_cex` 경로를 가정하므로 해당 경로에 복사하거나 `sys.path`/출력 경로를 맞출 것). 기호는 §3.

| ID | 진술 (가정·범위 포함, 정확히) | 등급 | 근거 파일 | 재현 명령 |
|---|---|---|---|---|
| R1 | Lemma VC/SPLIT-Y: 팀 T의 단조 H-삼중쌍 (u,y,2y−u), u∈B_{i−1}, y∈B_i, 2y−u∈B_{i+1}이 비단조이려면 u가 이음매 i−1에서 변위되거나 y가 이음매 i에서 변위된다. 따라서 변위값 집합은 H-그래프의 꼭짓점 덮개이고 \|D_T(i−1)\|+\|D_T(i)\| ≥ ν(G_T(i)). | PROVED-HUMAN | REPORT.md §1.1, §3.3; lemma_drafts.md | — |
| R2 | Lemma GP: 교대 소유, T가 B_i의 소수(간격 ≥3), 상대팀이 B_{i±1}의 소수(간격 ≥3), 블록 하한 \|T∩B_i\| ≥ \|B_i\|/4 ⇒ 창마다 T의 변위값 ≥ \|B_i\|/6 − O(1). 간격 ≥ g ≥ 4이면 위쪽 점(y ≥ 5N/4+2) 전원이 매칭됨(GP(g)). | PROVED-HUMAN (+수치 검산 EMPIRICAL) | REPORT.md §1.1; lemma_drafts.md; code/lemma_check.py; data/logs/lemma_check.log | `python3 code/lemma_check.py` |
| R3 | Lemma DD-k: 단일 사용(블록 1·2), y_d ∈ B∩B_1 미-advanced, 앵커 a_t ∈ B∩B_1 미-displaced, w_0=2y_d−u (u∈B∩B_0), w_{t+1}=2w_t−a_t, w_1..w_{k−1}∈B∩B_2, w_k∈B∩B_3 ⇒ w_0 double duty. | PROVED-HUMAN | REPORT.md §5.3 | — |
| R4 | Lemma AP-6: p−2d,p,p+d,p+2d,p+3d,p+4d가 모두 T, p,p+d,p+2d∈B_1 미-displaced, p+3d,p+4d∈B_2 ⇒ 순서 순환. | PROVED-HUMAN | REPORT.md §7.4 | — |
| R5 | Lemma BFZ: y∈B_i=(N,2N]의 다리 (z,y,2y−z), 2y−z∈B_{i+1} ⇒ z < 2(y−N). y ≤ 5N/4이면 H-다리 없음, 반사점은 두 옥타브 이상 아래. | PROVED-HUMAN | lemma_drafts.md | — |
| R6 | Lemma LB: 간격 ≥ g ≥ 6, 교대가 크기 M0 이상의 옥타브까지 성립 ⇒ 숨은 점 H=T∩(N,5N/4]의 장거리 다리 그래프 ν ≥ \|H\| − 4 − 2M0/g (g=5: \|H\|/2 − 4 − 2M0/g). | PROVED-HUMAN (+수치: g=3..12에서 결손 ≤ 6, EMPIRICAL) | lemma_drafts.md; code/lemma_lb.py; data/logs/lemma_lb.log | `python3 code/lemma_lb.py` |
| R7 | **Lemma EP**: ω-열거 ≺(T 내부 단조 3-AP 없음). z0<z0'∈T, 1 ≤ z0'−z0 < g, q=max(pos z0, pos z0'). T가 희소인 옥타브 B_i=(N,2N]의 y∈T, pos(y)>q, y>N+z0'/2이고 상대팀이 B_{i+1}에서 간격 ≥ g이면, 2y−z0, 2y−z0' 중 T에 속한 것이 y보다 앞선다 ⇒ y는 이음매 i에서 변위. 따라서 충분히 큰 창마다 (가장 낮은 ≤ z0'/6+1개 제외) 소수팀 전원 변위(WMD). | PROVED-HUMAN | lemma_drafts.md (Addendum) | — |
| R8 | **Lemma P5**: "모두 disp"(사용되는 u ∈ T∩B_{i−1}이 사용되는 소수값 y보다 앞) 아래, 소수값 y1<y1+d, y2 (y2<y1+2d)와 u3=y1−d, u2=2y2−y1−2d, u1=y2−2d ∈ T∩B_{i−1}, w1=y1+2d, w2=2y1+4d−y2 ∈ T ⇒ y1+d ≺ w1 ≺ w2 ≺ y1+d 순환. | PROVED-HUMAN | lemma_drafts.md (Addendum) | — |
| R9 | Lemma Q4: 모두 disp(B_1) + 단일 사용(B_2), 소수값 y1<y2, y3, d=y2−y1, u1=y1−d∈T∩B_0, w=y2+d∈T∩B_2, u2=2y3−w∈T∩B_0, u3∈T∩B_0, v=2w−u3∈T∩B_3 ⇒ w double duty. | PROVED-HUMAN | lemma_drafts.md (Addendum 2) | — |
| R10 | 4블록 ABAB, 지불자 자유, 간격 3, 블록 하한 1/4, 상한 1/2, **mod 4 분할(블록 ≥16)**, 단일 사용(두 팀), WMD 강제(존재형): M=8 UNSAT(110.7초), M=12 UNSAT(2498.8초). 대조: 단일 사용 OFF → SAT; WMD 없이 단일 사용 → SAT(M=8 2.7초, M=12 122.8초). mod 3만이면 SAT. | FINITE-UNSAT | data/results.jsonl (exp=wmd_forced, chain tag _base_mod4*); data/logs/wmdF_12_4_mod4.log, base12_mod4.log | `python3 code/wmd_forced.py 8 4 4 on`; `python3 code/wmd_forced.py 12 4 4 on`; `python3 code/chain.py 12 4 --su --diffuse --eager --asplit 4` |
| R11 | 위 모델의 고정 색칠 최소 AP 증명서: M=8 → 6 AP(팀 B), M=12 → 5 AP(= P5 사례 y1=30,d=10,y2=33). | FINITE-UNSAT | data/witness/wmdF_M8_L4_4_su0.json, wmdF_M12_L4_4_su0.json; results.jsonl (exp=apmus_wmd) | `python3 code/apmus_wmd.py data/witness/wmdF_M12_L4_4_su0.json` |
| R12 | 5블록 ABABA, M=8, 지불자 자유, ASPLIT 3+4+8, 하한 1/4: 단일 사용 ON UNSAT(100.6초), OFF SAT. 단일 사용을 팀 B에만 걸어도 UNSAT. 9그룹 core K2={mod3 B1, mod4 B1, mod8 B2, mod8 B3, 하한 B0, 하한 B3, 단일사용 B: B1,B2,B3} UNSAT(최소성 미확정). | FINITE-UNSAT | results.jsonl (exp=chain, mus3); data/logs/r9_K1_minus_m3B3.log | `python3 code/chain.py 8 5 --su --diffuse --eager --asplit 3,4,8` |
| R13 | M=8에서 블록 1=(16,32]의 B 소수 패턴(간격 ≥3, mod 3·mod 4 이색)은 {17,22,27,32} 단 하나(mod 4만: 45개, M=12: 799개). | FINITE-UNSAT (완전 열거, 독립 검증 없음) | data/logs/b1_patterns.txt, b1_patterns_M12.txt | REPORT.md §5.1의 열거 코드 |
| R14 | M=12 4블록 SAT 해 27개(블록 1 패턴 27종): 블록 0~3 색칠 고정 5블록 연장이 단일 사용(팀 B) 아래 27/27 UNSAT, 단일 사용 OFF 27/27 SAT. | FINITE-UNSAT (각 사례) / 일반화는 EMPIRICAL | results.jsonl (exp=sample4, ext5); code/sample4.py, ext5.py | `python3 code/ext5.py data/witness/s4_M12_a_1.json` |
| R15 | P5·P6의 모든 사본을 금지해도 축(ABAB, 간격 3, 하한 1/4, 상한 1/2, mod 4 또는 mod 3+4)을 만족하는 색칠이 M=8,12,16,24,32에서 존재. 그 색칠들은 WMD+단일 사용 순서 판정에서 모두 UNSAT(증명서 16,14,7,5,4 AP). | EMPIRICAL (유한 SAT 증거 저장, 독립 검증 미실시) | data/witness/p5avoid_*.json; results.jsonl (exp=p5avoid, ordchk) | `python3 code/p5avoid.py 32 P5,P6`; `python3 code/ordchk.py data/witness/p5avoid_M32_P5P6.json` |
| R16 | 구멍(소수에 길이 \|B\|/4, \|B\|/2, B1·B2·B3의 아래·가운데·위) 강제 색칠 96개 표본(M=16, 32): WMD+단일 사용 아래 전부 UNSAT, 증명서 4~61 AP. | EMPIRICAL | results.jsonl (exp=holes); code/holes.py | `python3 code/holes.py 32 B1bot 2 4` |
| R17 | 존재 보조정리: mod 4 분할 + 간격 ≥3 + 밀도 공리 ⇒ 큰 창마다 P5 또는 다른 짧은 순환 배치 존재. | CONJECTURE | lemma_drafts.md (Assembled skeleton, Addendum 2) | — |
| R18 | 다수팀도 창마다 Θ(M) 지불 | RETRACTED | REPORT.md §2.1 | `python3 code/majority.py 16 3 1 --asplit 4` |
| R19 | 블록 2 비둘기집(Adv_B(1)+D_B(2) > \|B∩B2\|)으로 5블록 충돌 폐쇄 | RETRACTED | REPORT.md §3.2 | — |
| R20 | COVER-2(다수 블록 전원 역할) | RETRACTED | REPORT.md §4.1 | — |
| R21 | Lemma MJ 초안 ν ≥ ⌊\|E_p\|/2⌋ | RETRACTED | REPORT.md §2.1 | `python3 code/lemma_mj.py` |
| R22 | DD-k만으로 섞인 역할이 닫힌다(색칠 전용 판정기의 충분성) | RETRACTED | REPORT.md §6.1 | `python3 code/stair.py 8 --save` |

**제외한 파일(중간 상태·손상):**
- `logs/patlib.json`, `logs/patlib_M8_run1.json` — 각 2,548,094 바이트, sha256 `cd94318d9becd54fd8d4fe0b44309be9ed8ba4e848149642ca320bdf53aa16ff` (패턴 CEGAR 중단 시 잘린 JSON, 동일 파일).
- `logs/ext5_done.txt` (441 B, sha256 `14c5e8366568580a09f08ab194ce9a5ec241392b9f7949b7e8307d0abbfd26fa`), `logs/ext5_timeout.txt` (117 B, sha256 `99a4773f7a7429c93068a646cd842793ebbef5c16384b2f153fce66306c5392b`) — 진행 상태 파일.
- `ref/` — 외부 저장소 읽기 전용 클론(erdos197-notes, Wkasel/erdos197). `__pycache__/`.
- 5MB를 넘는 파일은 없음. 비밀정보(토큰·키) 검색 결과 없음.

## 3. 정의와 가정
- **블록**: B_i = (M·2^i, M·2^{i+1}], i = 0..L−1. 손 증명에서는 기준 희소 옥타브를 B_i = (N, 2N]로 둔다.
- **교대 소유(ABAB…)**: desig[i] = B_i의 소수팀. 4블록은 ABAB, 5블록은 ABABA. 각 팀은 한 옥타브 걸러 소수/다수.
- **간격 ≥ g**: 소수팀의 블록 내 연속 원소 차 ≥ g (기본 g = 3). 손 보조정리 LB는 g ≥ 6, GP(g)는 g ≥ 4.
- **밀도 공리(유한 프록시)**: 블록마다 소수 수 ≥ ⌈|B_i|/4⌉, ≤ ⌊|B_i|/2⌋, 다수팀 ≥ 1. Kasel의 창 diffuse 공리 (b)(모든 비율-2 창에서 각 팀 ≥ 1/4)의 **블록 단위 약화판**이며 동일하지 않다. `holes.py`에서는 구멍을 뺀 나머지 길이에 대해 ⌈(|B|−|hole|)/4⌉.
- **mod m 분할(ASPLIT/HSPLIT 프록시)**: |B| ≥ 4m인 블록에서 모든 잔여류 mod m 구간이 두 색을 모두 가짐. Kasel HSPLIT은 t ≥ 6(블록 ≥ 64)에서만 요구하므로 작은 블록에 거는 우리 조건이 더 강하다. mod 3은 ω에서 조건부(Q-ODD).
- **이음매·변위·advanced**: 이음매 i의 뒤집힌 쌍 (u∈B_i, w∈B_{i+1}, w ≺ u). u = 변위값(displaced), w = advanced.
- **단일 사용**: 같은 팀의 값이 이음매 i−1에서 advanced이면서 이음매 i에서 displaced일 수 없음 — Kasel L-DOUBLE-DUTY를 **금지 제약**으로 읽은 것. Kasel 원문은 가격 진술(double duty ⇒ 그 앵커에서 존재 규모 가격)이므로, 우리의 UNSAT은 "모든 모델에 double-duty 값 존재 ⇒ 존재 규모 가격"으로 번역된다.
- **WMD(존재형)**: 블록 i ≤ L−2의 모든 소수값이 블록 i+1의 같은 팀 값보다 뒤 — Lemma EP의 유한 완화판.
- **큰 창**: 희소 창 i 중 이른 반사점 쌍(z0,z0')이 모두 열거된 시점 q 이후에 B_i의 소수값이 열거되는 창(EP의 "pos(y) > q"). 수식으로는 i ≥ i0 where 모든 y ∈ T∩B_i에 대해 pos(y) > q가 되는 최소 i0(q 이전 값은 유한하므로 존재).
- **다른 방과 다를 수 있는 점**: "큰 구멍"·창 O_s·Theorem C/D의 정확한 수식은 이 방에서 확인하지 못했다(§7). 이 방의 구멍은 "한 블록의 소수에 강제로 비운 연속 구간"이다.

## 4. 철회·막다른 길
- 다수팀 Θ(M) 지불(R18): 패리티 탈출로 최소 변위 O(1)(M=16·24에서 정확히 2). 다시 시도 금지.
- B2 단독 비둘기집(R19): 단일 사용을 B2에만 건 SAT 해에서 합이 정확히 |B∩B2|. 다시 시도 금지.
- COVER-2(R20): 3블록 최대 idle 12/12(M=8), 10/23(M=16); 4블록 M=8에서 4/24.
- Lemma MJ 초안(R21): 무작위 반례 1개.
- DD-k만 보는 색칠 판정기(R22)·블록 3판 계단·AP-6 추가판: 전체 모델이 UNSAT인 M=8에서도 회피 색칠 존재 → 느슨함.
- 무효 기록: 첫 maxidle 버전(ITotalizer를 하한으로 잘못 사용) 결과 무효, 해당 행 삭제·기록. 전 블록 단일 사용 M=8 L=5의 idle 판정은 기저 모델이 UNSAT이라 공허.
- 막다른 길(계산): M=12 이상 5블록 자유 색칠 eager는 7GB에서 메모리 초과, lazy는 5000초 내 미판정. 패턴 일반화 CEGAR는 M=8에서 1700개 이상 패턴으로 발산.

## 5. 지금 실행 중인 작업
없음(모든 백그라운드 작업 종료).

## 6. 다음 태스크 제안 (우선순위순, 최대 3개)
1. **존재 보조정리의 구조적 증명 시도**
   - 목표: 모두-disp + EP를 블록 내부 등차열(mod 4 분할이 보장)을 따라 반복 적용하는 귀납 논증으로, 패턴 하나가 아니라 모든 역할-일관 순서에 대해 짧은 순환을 강제.
   - 산출물: lemma_drafts.md의 증명 또는 반례 구조.
   - 중단 기준: 정확한 M=16 4블록 판정에서 WMD+단일 사용+mod 4가 SAT로 나오면(유한 반례) 중단·방향 전환.
   - 자기 평가: 성공하면 모든 큰 창(모든 M)에 대한 진술로 이어진다.
2. **R10의 인증**
   - 목표: M=8·12 4블록 UNSAT을 DRUP/DRAT 증명 로그(CaDiCaL proof 출력 + drat-trim)로 독립 검증.
   - 산출물: 증명 파일(크기에 따라 해시만), 검증 로그.
   - 중단 기준: 증명 파일이 수 GB를 넘거나 drat-trim이 수 시간 내 끝나지 않으면.
   - 자기 평가: 유한 사례만 강화(FINITE-UNSAT → CERTIFIED).
3. **구멍 포함 정확 판정(표본이 아닌 전수)**
   - 목표: M=16 4블록, WMD 강제 + mod 4 + 단일 사용 + 블록별 길이 1/4 구멍(위치 고정)에서 전체 SAT 판정.
   - 산출물: 위치별 SAT/UNSAT 표.
   - 중단 기준: 각 판정 2시간 초과.
   - 자기 평가: 유한 사례만 늘림. 다만 SAT가 나오면 존재 보조정리의 반례 후보.

## 7. 다른 방과의 접점
- 받아야 할 것:
  - 3번 방: ALT-ORBIT의 O_s·구멍 정의, Theorem C/D의 정확한 수식(빈틈 질량의 정의와 합 발산 조건). §3·§8 Q3의 대조에 필요.
  - DOUBLING-BRIDGE 방: 가젯 6,408개의 정의(다리의 블록 배치, 반사점 위치)와 데이터.
- 줄 수 있는 것:
  - Lemma EP: 큰 창마다 WMD 강제(고정된 이른 반사점 쌍의 2배 다리) — 다른 방의 궤도·다리 논증에 그대로 쓸 수 있는 ω 사실.
  - Lemma P5·Q4·AP-6·DD-k: 짧은 순환/double-duty 패턴과 증명.
  - 5블록 core K2, 증명서 분류(다리 33~63%, 조밀 옥타브 내부 AP 7~30%).
  - P5/P6 회피 색칠(data/witness/p5avoid_*.json): 단일 패턴 존재 논증의 반례.

## 8. PM 질문 답변
**Q1. Lemma EP·P5의 정확한 진술과 등급, M=8·12 4블록 UNSAT의 인증 여부**
- Lemma EP: 표 R7의 진술 그대로. 등급 PROVED-HUMAN(자체 검토만).
- Lemma P5: 표 R8의 진술 그대로(조건 y2 < y1+2d 포함). 등급 PROVED-HUMAN(자체 검토만).
- M=8·12 4블록 UNSAT(R10): pysat의 CaDiCaL 1.9.5로 판정했고 **증명 로그(DRUP/DRAT)를 남기지 않았다.** 따라서 **FINITE-UNSAT**이며 CERTIFIED가 아니다. 판정은 eager 전이성 인코딩이라 지연 추가 절의 문제는 없다. 고정 색칠 최소 AP 증명서(R11)는 사람이 손으로 따라갈 수 있는 크기(5~6 AP)로 검증했다.

**Q2. 존재 보조정리의 현재 진술(lemma_drafts.md 그대로)**
> 4. **OPEN — existence lemma:** HSPLIT (mod 4) + gap ≥ 3 + the density axioms force a P5 (or other short cycle) configuration in every large window. Naive union bounds fail for gap 3 (four dense points, each blocked with density up to 1/3); finite evidence: every mod-4-split colouring at M = 8 and M = 12 (four blocks) contains a short cycle certificate.

lemma_drafts.md는 "density axioms"와 "large window"를 수식으로 적지 않았다. 이 방에서 실제로 쓴 정의는 §3과 같다:
- 밀도 공리: 블록마다 ⌈|B_i|/4⌉ ≤ |소수 ∩ B_i| ≤ ⌊|B_i|/2⌋ (구멍 실험에서는 ⌈(|B_i| − |hole|)/4⌉ ≤ |소수 ∩ B_i|). 블록 단위 프록시이며 Kasel 창 공리 (b)와 같지 않다.
- 큰 창: i ≥ i0, 단 i0는 모든 y ∈ T∩B_i가 pos(y) > q = max(pos z0, pos z0')를 만족하는 최소 지수.
- 또 Addendum 2에서 "P5(또는 P6) 단독" 형태는 거짓으로 확인했으므로, 현재 진술은 "어떤 짧은 순환/double-duty 배치"이고 그 '짧음'의 한계도 정해지지 않았다.

**Q3. 3번 방 Theorem D의 여집합(빈틈 질량 합 발산)과 같은 조건인가**
같지 않다. 이 방의 밀도 공리는 **블록마다 양의 하한(1/4)** 을 요구하는 국소 조건이고, Theorem D의 여집합(빈틈 질량 합이 수렴)은 구멍들이 **점근적으로 무시할 만해진다**는 전역 조건이다. 둘을 잇는 고리는 추측 단계다: 빈틈 질량 합이 수렴하면 큰 창에서 각 블록의 거의 전부가 구멍 밖이 되어 "구멍 밖 길이에 대한 하한 ⌈(|B|−|hole|)/4⌉"이 사실상 블록 하한으로 돌아온다고 기대하지만, (i) 3번 방의 수식을 확인하지 못했고, (ii) 우리의 존재 판정은 상수 1/4에서만 시험했으며 더 작은 상수에서는 미검증이다. 따라서 "같은 조건"이라고 말할 수 없고, 정확한 대조는 §7의 정의를 받은 뒤에 가능하다.

**Q4. 존재 보조정리가 거짓일 가능성을 검토했는가**
했다.
- 단일 패턴 형태는 거짓: P5와 P6의 모든 사본을 금지해도 축을 만족하는 색칠이 M=8~32에서 존재(R15, mod 3+4를 더해도 존재). 소수팀이 격자형 등차열로 정렬해 피한다.
- 그러나 그 색칠들은 모두 WMD+단일 사용 순서 판정에서 다른 짧은 증명서(4~16 AP)로 죽었다. 구멍을 넣은 96개 표본(R16)도 전부 죽었다.
- 패턴 일반화 CEGAR는 수렴하지 않았고(작은 패턴을 금지할수록 증명서가 30~50 AP로 커짐), 완전한 반례(순서 판정까지 통과하는 색칠)는 하나도 찾지 못했다.
- 전수 판정은 M ≤ 12의 4블록뿐이고 M ≥ 16은 표본 판정이다. 따라서 "짧은 순환이 항상 존재한다"는 형태의 반례 가능성은 배제되지 않았다.
