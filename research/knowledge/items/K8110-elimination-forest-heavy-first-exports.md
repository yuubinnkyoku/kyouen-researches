---
id: K8110
title: 安全対グラフ消去木の局所SG出口合成とheavy-first対数生存表
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification]
aliases: []
relations:
- type: extends
  target: K8107
  note: 一段の分離集合を消去木全域の境界合成へ。
- type: related
  target: K8105
  note: earliest ownerによる局所化を使うが、fill幅と輸出表の寿命を制御する別手法。
- type: related
  target: K8108
  note: P/Nのみなら各出口集合を1bitにできる。二階層との性能比較。
artifacts:
- path: research/experiments/elimination-forest-exports-20261230/README.md
  role: proof
  note: running intersection、局所mex、heavy-first空間上界。
- path: research/experiments/elimination-forest-exports-20261230/verify.py
  role: verifier
  note: 全合法状態SGと全adhesion出口集合の独立照合。
- path: research/experiments/elimination-forest-exports-20261230/out-final.txt
  role: data
  note: 27実終盤、180乱択、抽象safe path。
- path: research/experiments/elimination-forest-exports-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 単点禁手除去済み有限追加型通常プレイ。安全対グラフの任意消去順・fill幅w。元の高階禁手保持。
evidence: 消去木親袋包含による帰納証明と非最大子の半減。全6367 SG/出口集合照合、180乱択、幅1抽象pathの解析値。
---

安全対グラフの消去順で後続隣接K_vをfill cliqueにし、袋B_v=K_v∪{v}、親をK_vの最早点に取る。任意合法非空集合は最早点袋に所有され、より早い頂点への着手は消去木の子孫袋へ遷移する。子部分木からの着手が合法なら着手前集合はそのadhesionに含まれる。各袋では子の出口nimber集合を和集合し、内部後続着手を加えて所有状態を逆順mexし、境界へ輸出する。fill辺は局所化用のみで、合法判定は元の全禁手に従う。余剰fillも許す。

消去幅wでtime poly(n,m)·n·2^(w+1)、表1要素は高々n+1 bitのnimber集合。最大部分木の子を親表確保前に処理して残り子を逐次合成すれば、生存祖先表はlight辺を通る場合のみで各段部分木サイズ半減。peak生存DP要素 O((1+log n)·2^(w+1))（グラフ・キー・スタック等別）。P/Nは出口OR bitに縮約可能。xor合成ではない。

27実終盤の全6367 SGと全出口集合、180乱択ゲーム一致。heavy-first peak論理要素和6238（素朴木順14516、全状態6367、無分離二層4381）。幅1抽象safe path n=10〜300で2n合法状態・peak6、n≤30独立照合、残り解析値。実盤速度・物理メモリ改善未実証、採用なし。

[証明・独立監査](../../experiments/elimination-forest-exports-20261230/README.md)
