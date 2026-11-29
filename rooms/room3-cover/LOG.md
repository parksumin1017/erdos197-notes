# room3-cover LOG

## 2026-11-29 22:33 KST — 3번 방 첫 커밋: LP 한계 정리, ALT-ORBIT·덮개 법칙 사람 증명, 회전 구멍 색칠 다리 시험
- 한 일: ~/gapafford_lp 의 코드(code/ 41개), NOTES.md(§1–§15), 작업 폴더 README.md, 결과 데이터(data/ 48개, 308 KB)를 rooms/room3-cover/ 로 옮기고 STATUS.md 작성.
- 바뀐 등급: 첫 기록 — PROVED-HUMAN 13건(R1–R3, R7–R16 중), FINITE-UNSAT 3건(R5, R18, R20), EMPIRICAL 1건(R4), CONJECTURE 3건(R6, R17, R19), RETRACTED 2건(§4).
- 남은 일: R19(회전 구멍 색칠의 모든 높이 사멸) 규모 균일 증명서, R17 엄밀화, 2·4번 방 정의 대조.

## 2026-11-30 00:05 KST — Round 11: R18 을 Theorem C 가정 안(ε = 1/10, 1/12)에서 재시험, 증명서 구조 추출, R19 → Lemma W 환원
- 한 일: PM 보충에 따라 ε_t = 1/10·1/12 고정 색칠로 R18 창 전부 재시험(56건 모두 모순, 블록 밀도 기록); 구멍 위치 40곳 스캔(960건 모두 모순); ε=1/10 최소 코어 6개 추출(최소 33값·81단계 유도를 NOTES §16.2 에 사람이 읽는 골격으로); 최소 반사점·접두·호 폭 표; 강체성 계산; ℕ 대조(DEGS 와 일치)와 축척 창 보조정리 Lemma W 시험(6,080건 실패 0); 4번 방 Lemma EP 와의 관계 정리; export/theoremC.py·README.md 내보내기.
- 바뀐 등급: R18 진술을 가정 안 자료로 교체(가정 밖 ε=6/t 자료는 표시만 남김); R13 밀도 절 정정(ε ≤ 1/12 필요); R19 CONJECTURE 유지 + "현재 방법(주기 전이)으로는 막힘"; 신규 R21 Lemma W (CONJECTURE, 유한 증거), R22 강체성·구멍 위치 무관, R23 Lemma W ⇒ R19 (사람 증명 초안). RETRACTED: e29 주기 전이 결과(공허, 커밋 전 철회).
- 남은 일: Lemma W 사람 증명; 잔여 클래스가 없는 기반(rand345)으로 확장; EP+AP 장부 없는 통합.
