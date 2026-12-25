---
claim_id: claim-2026-12-25-0155z-oddq-grid-gcd-boundary
session: 2026-12-25 0155z fastlane
status: CLOSE
created: 2026-12-25
items: [K3233]
---

# claim: K3233 gcd≠1境界の完全分類（奇数2因子grid）

## 出版内容

K3233「gcd≠1境界の完全分類（奇数2因子grid）」:
- 主張1: 奇数m,n≥3で grid(E_m,E_n) がcyclic同値 ⟺ gcd(m,n)=1
  （証明つき・Lemma 1-6: G^⊥=Z⊕span J → mod-J引数 → 正方形計数で
  Aut復元 → 軌道数公式）。
- 主張2: Aut(grid) = (S_m×S_n)⋊[C_2 iff m=n]。
- K3232がopenとして残したgcd≠1境界の2因子奇数ケースの解決。
- 付随: 次元ルート7ペア（[mn,m+n−2] cyclic符号が存在しない）・
  重量分布ルート2ペア（全列挙不一致）・K3223側注修正（[9,4] cyclic
  符号は存在しない）・混合/偶数系cut特徴付けとペアごと非cyclicity・
  m=2例外の文書化・k≥3はconjecture・52例外（K3226）との非同型。
- S1-S11 ALL PASS・決定的（再実行でJSON byte-identical）・~88秒・
  exit 0・stdlibのみ。

## 検証手順

1. research/experiments/oddq-grid-gcd-boundary-0155z-20261225/ の kit を
   クローンして cd outputs && python3
   ../scripts/grid_gcd_boundary_verify.py を実行。期待: RESULT: ALL
   PASS・exit 0・~88秒。
2. outputs/grid_gcd_boundary_verify.json が MANIFEST-sha256 の値と
   一致するか確認。
3. 証明（kit README・Lemma 1-6・特にmod-J引数の偶重量/奇重量分離と
   Lemma 4の正方形計数による行列復元・Lemma 6の転置排除）を独立に
   読んで検証。
4. 次元ルートの独立確認: x^9+1の因子次数 {1,2,6} の部分和に4が
   含まれないことの手計算確認。

## CLOSE 条件

- census再実行がALL PASSで、JSON sha256がMANIFESTと一致し、
  証明Lemma 1-6にギャップがないこと。

## 備考

- 同一セッション（0155z）の単独成果。K3232のopen（gcd≠1境界）を
  直接解決し、CRT積フレームワークの境界を両側から閉じた。
- 11×11の状態はUNKNOWNのまま（verdictsは消費していない）。
- openとして残る: k≥3カーネルの符号構造・偶数を含む一般分類・
  Aut(Z_k)の決定（k部完全ハイパーグラフ）。