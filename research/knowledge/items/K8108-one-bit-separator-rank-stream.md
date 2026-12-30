---
id: K8108
title: 分離境界の1bit勝敗輸出と外部二階層streamingの合成
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: extends
  target: K8107
  note: 全出口nimber集合を通常プレイ勝敗専用ORへ縮約し、外部階層の寿命を二層に制限。
artifacts:
- path: research/experiments/separator-bit-stream-20261230/README.md
  role: proof
  note: 分離合成、実装と実測の限界。
- path: research/experiments/separator-bit-stream-20261230/scripts/bit.cpp
  role: verifier
  note: C++全合法状態P/N照合、既存packedと強い配列探索比較。
- path: research/experiments/separator-bit-stream-20261230/independent/verify.py
  role: verifier
  note: 独立SG基準、境界出口の合法な勝ち手照合。
- path: research/experiments/separator-bit-stream-20261230/rank-stream/README.md
  role: proof
  note: 二階層生存表の上界と独立全状態照合。
- path: research/experiments/separator-bit-stream-20261230/output/repeat.txt
  role: data
  note: 独立再実行、速度敗北。
- path: research/experiments/separator-bit-stream-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 有限単一ゲームの通常プレイP/N、任意分離集合K、単点禁手除去済み。高階辺を保持。SGや直和xorの代用不可。
evidence: 全6367合法状態を独立SGおよびP/Nと照合。C++最適化・UBSanと独立Python再実行。二階層DPの空間上界は数学的証明、時間は未測定。
---

外成分への一手は永続局所化するため、合法境界Sごとに外部着手の子がPであることの存在ビットのみをOR輸出する。成分iのrank k外部合法集合数をa_ikとすれば、降順rankではk+1層しか読まないので境界Bと外部隣接二層のみ生存させ、表エントリ数は |B|+max_{i,k}(a_ik+a_i,k+1)。外点一個のP集合から外点を除いた境界ビットを設定し、最後に境界内の合法子と逆順ORする。全P子探索による証明、勝ちなら合法な証人を別途保持・再計算できる。空間量は論理表要素（キー・列挙・スタック等別）、物理メモリや時間ではない。

凍結late11 27盤、6367合法状態。近傍cutのrank≤3数による選択では旧一成分全保存4333→二層3752（同一cutで13.4%減）。無分離二層full-SGは4381で、全状態保存のみを比較対象としない。C++旧一成分保存実測は全6セルでpackedとstrong arrayの双方より遅い。新二層は未計時。実盤全初期局面の決着・実用高速化・生産採用なし。

[証明・実測・独立再現](../../experiments/separator-bit-stream-20261230/README.md)
