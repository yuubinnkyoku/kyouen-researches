# 2026-12-02 高速レーン: H 内 4 点集合の軌道センサス（w64）

## 実行内容

- 前回（K1535 三点 E2 完全分類で三点系列クローズ）の次段階
  #1「四点（n=4）への拡張・H 内四点の G0 軌道分類」を実施。
  search_code で H 内四点分類の先行成果なしを確認のうえ着手。
- w64.js = w58.js lines 1–443（体表・buildPoints・transvection 生成元・
  Schreier-Sims）を継承し、H 上の順序なし 4 点部分集合の完全軌道
  分解を新規実装。
- q ∈ {2,3,4,5,7,8,9}（GF(4)/GF(8)/GF(9) 含む）で全実行。
  最大 q=9 で C(91,4) = 2,672,670 集合を BFS 分解。

## 結果（成果 K1536 として昇格）

- 軌道数 5/10/22/20/43/70/67（q 順）。全軌道サイズは像位数
  q³(q²−1) の約数、総和整合（全 q PASS）。
- 像群: greedy 簡約生成元（3〜6 個）の SS 位数が全 q で
  q³(q²−1) に一致 + 全 transvection の membership sift ALL IN。
  像位数自体は K1527 補題 Z で全称既知だが、実装の像群が
  正しい群であることの機械証明になった。
- sieve key（np0・方向分割・部分三点 K1531 クラス多重集合・
  chiTT/chiT4/chiT gate 付き）は全 q で purity=true。
  key⟺軌道は q=2,3 で完全、q≥4 は residual splits を全列挙。
- part22 軌道数 1/1/3/2/3/7/4 → 予想「奇 (q−1)/2・偶 q−1」
  （未証明、K1536 に conjectured として記載）。
- q=8 の part4 で {0,1,2,3} 型特別軌道（stab=256、F_2 部分空間型）
  vs generic（stab=64）の分裂を発見。
- part1111-all-F6 は PSL(2,q) の P¹ 4 点作用に帰着する見込み
  （q=7 で 1 key に 3 軌道 2058/686/686 の残差分裂を観測）。

## 反例・教訓（purity check が弾いたもの）

- F6 三点の χ(D) は 4 点文脈のラベルとしては q≡1 mod 4 以外で
  不変でない（q=3,7 で purity violation が実際に出た）。
  → F6χ は q≡1 mod 4 gate、他は F6x に簡約。
- part22 の素朴不変量（生の d_A·d_B、±類、D(v_A,v_B) 補正類）は
  いずれもどこかの q で purity fail。方向対 {0,2} 固定の
  グリッド（q=4,5,7 の outputs に同梱）には per-pair の
  χ(d_A·d_B) 構造が見えるが大域不変量ではない。
- part211-generic の I 符号反転は同時（chiTT で pure）、
  part1111-generic は独立（chiT4 は pure だが q≥7 で不十分）。

## repo 反映

- experiments/w64-h-quadruple-census-20261202/（README・w64.js・
  outputs 7 ファイル）+ knowledge/items/K1536 + K1531 への
  extended_by関係付与を 1 commit で main に直接反映。
- push 前に HEAD が 621f3899（前回確認と同一）であることを再確認。

## 開放項目（次回候補）

- part22 大域不変量と軌道数予想の証明。
- part1111 の PSL(2,q) 4 点帰着の定式化（q=7 の 2058/686/686 が
  PSL(2,7) の 4 点軌道構造と一致するか）。
- part211 q=9 残差分裂、H 外点を含む 4 点族（nExt≥1）。

## 慣例的開示

- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  closure class は全時点 UNKNOWN・verdict 不消費・k-chain なし。
- check.py/build.py は sandbox に repo 全体が無く未実行
  （慣例的開示として README/K1536 に明記済み）。
