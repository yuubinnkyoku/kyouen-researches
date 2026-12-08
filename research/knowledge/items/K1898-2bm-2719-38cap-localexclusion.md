---
id: K1898
title: K_circ(2,7,19) の T=38 局所剛性 — 既知 T=37 witness 2本（m=19 s12345・m=18 s31337 の B(2,7,19) 埋め込み）から (0除去+1追加) または (1除去+2追加) で到達できる K1755 必要条件を満たす 38点状態は完全列挙でちょうど 6 つ（すべて m=19 base 由来・m=18 base からは 0）で、その全部が ≥3 の禁止 quad を持つ（catalog-free 検査 3,3,3,4,4,5）— よって T=38 witness が存在しても両既知 witness からこの編集距離内にはない（完全な局所排除・2実装独立検証で一致）・機構は Sum2 飽和（両 witness とも 32 pair-sum 使用で 1点追加の新 pair-sum がすべて既使用値と衝突）・b=7 列 m=19 セル {37,38} の cap−1 予想 [K1886] の厳密な傍証
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, b7-row, local-exclusion, sum2-saturation, edit-neighborhood, witness-rigidity]
aliases: [2719 38cap local exclusion, surgery enumeration, sum2 saturation]
relations:
- type: related
  target: K1886
  note: (2,7,19) ∈ {37,38} の 37点 witness（s12345・本項目の base 1）。T=38 SA 15M iteration 陰性（best=1）の厳密補完
- type: related
  target: K1897
  note: m=18 = 37 決定の witness（s31337・B(2,7,19) に id 保存埋め込みで base 2）。m=18 witness の m=19 への 1点拡張も不可
- type: depends_on
  target: K1755
  note: 必要条件（行サイズ ≤ 3・全行 pair-sum distinct・≤ U = 2m−3 = 35）が列挙の枝刈り。witness はすべて必要条件を満たすので、必要条件で刈った列挙は witness の非存在主張に対して完全
- type: related
  target: K1877
  note: T=38 の必要条件プロファイルは (11,2,1) と (10,4,0) のみ（14 行制約込み・K1886 で導出済み）
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/surgery_2719_38_states.jsonl
  role: data
  note: 完全列挙で通過した 6 状態（1行 1 JSON・base は m=19 s12345 witness・catalog-free 検査で違反 3,3,3,4,4,5）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_surgery_2719.json
  role: verifier
  note: 独立 brute-force 検証器の出力（ルートロジックなし・全 1除去×追加対 全列挙・両 base で 6/0 状態・ルート列挙と集合として一致）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_surgery_2719.js
  role: code
  note: 独立検証器（0除去+1追加 と 1除去+2追加 の全列挙・K1755 必要条件フィルタ・約 12 秒）
- path: research/log/2026-12-08-dimcirc-round35b-2719-38cap-surgery-exclusion.md
  role: log
  note: 経緯（m=18 warm start 手法の m=19 適用 → Sum2 飽和で候補 0 → 手術列挙 → 独立検証）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=7 列 m=19 セル
  {37,38} の局所構造結果。T=38 witness（存在すれば K_circ(2,7,19) = 38
  で予算等号が m=19 まで延伸）は、既知の 2本の T=37 witness のいずれからも
  (0除去+1追加)・(1除去+2追加) の編集では到達できない、という完全な局所
  排除。列挙は K1755 必要条件で枝刈りするが、witness は必要条件を必ず
  満たすため witness に対して完全。2実装（ルート別列挙とルートなし
  brute-force）が同一の 6 状態集合で一致。機構面では両 witness の
  Sum2 飽和（32 pair-sum 使用・1点追加の新 pair-sum がすべて衝突）が
  1点拡張不可の原因。11×11 空盤・19 roots には影響しない。
---

## 結果

**局所排除（完全列挙）**: B(2,7,19) の 38点 witness は、既知の 2本の
T=37 witness（m=19 s12345 [K1886]・m=18 s31337 [K1897] の id 保存埋め込み）
のいずれからも、(0点除去+1点追加) または (1点除去+2点追加) の編集では
到達できない。

### 列挙の完全性

- 編集スコープ: 37点 base から 38点へ至る 2つの経路のみ — (a) 1点追加、
  (b) 1点除去+2点追加（0除去+2追加は 39点、2以上の除去はスコープ外）。
- 枝刈りは K1755 必要条件（行サイズ ≤ 3・全行を通じ pair-sum distinct・
  ≤ U = 2·19−3 = 35）。**witness は必要条件を必ず満たす**
  ので、この枝刈りは witness の候補を落とさない（過剰除去なし）。
  補足: 検証器は非空行も要求するが、T=38 では Sum2 ≤ 35 から
  n3 ≤ 11 が従い、3n3+2n2+n1 = 38 と合わせて非空行 ≥ 14 が強制される
  （= 全 14 行使用）のでこのチェックは冗長で無害。
- 通過状態: m=19 base から 6 つ・m=18 base から 0 つ。
  6 状態の catalog-free 検査（C(38,4) = 73,815 組ずつ・Fraction 厳密）は
  **違反 3, 3, 3, 4, 4, 5** — すべて witness ではない。
- **2実装独立検証**: (1) ルート別列挙（A: size-3 行から除去+size-2 行 2つに
  追加・B/E/F: size-2 行から除去+…) と (2) ルートなし brute-force
  （全 1除去 × 全追加対を直接フィルタ・verify_surgery_2719.js・13.6 秒）
  が**同一の 6 状態集合**で一致。

### Sum2 飽和（1点拡張不可の機構）

- m=19 s12345 witness: プロファイル (9,5,0)・Sum2 32 distinct（U=35 中・
  [1,35] の自由値は {1,2,21} の 3 つ）。size-2 行 5 本の z 差は
  {17,4,8,10,3} で、どの 1点追加の新 pair-sum 対も自由値に入らない。
- m=18 s31337 witness（B(2,7,19) 埋め込み・U=35）: Sum2 32 distinct・
  自由値 {2,34,35}。size-2 行の z 差 {4,8,3,4,6} で同様に不可。
- 観察（2例・ヒューリスティックな一般化はしない）: cap 近傍の
  予算等号 witness は pair-sum 予算を密に使っており、1点拡張が
  Sum2 distinct 条件だけで機械的に塞がれる。

## エピステミック状態

- 局所排除は編集スコープ (≤1 除去・≤2 追加) 内で完全・厳密。
  T=38 witness が存在する場合は両既知 witness からこの距離を超えて
  いる必要がある（構造の遠さの主張）。
- T=38 全体の非存在は主張しない（セル {37,38} は維持）。T=38 SA 陰性
  （K1886・15M iteration・best=1）はヒューリスティック。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- b=7 列の現況: m=15..18 予算等号 34/35/36/37（K1897 で決定）・
  m=19 {37,38}（本項目は 38 の傍証）・m=20..22 {cap−1, cap} 予想。
