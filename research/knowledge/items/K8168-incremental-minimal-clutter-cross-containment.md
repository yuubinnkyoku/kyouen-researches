---
id: K8168
title: 短縮辺から未変更辺への一方向包含で残余clutterを増分正規化する厳密SG比較
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, verification, statistics]
aliases: []
relations:
- type: depends_on
  target: K0108
  note: 選点後の厳密残余超グラフと成分xor。
- type: related
  target: K8032
  note: 全facet閉包から直接算出する活性clutterへの商。
- type: related
  target: K8117
  note: 既知の包含最小化・孤立偶奇・小LUTと区別して一手更新費を削減。
- type: related
  target: K8122
  note: 合法集合の増分ではなく最小禁止辺更新を対象。
artifacts:
- path: research/experiments/facet-free-core-contrast-20261231/README.md
  role: proof
  note: 閉包と活性辺の関係、片方向包含の証明、測定条件。
- path: research/experiments/facet-free-core-contrast-20261231/core.py
  role: verifier
  note: 既存残余正規化とfacet閉包の有限対照。
- path: research/experiments/facet-free-core-contrast-20261231/incremental.py
  role: verifier
  note: 一手の短縮辺・非短縮辺からの増分極小族。
- path: research/experiments/facet-free-core-contrast-20261231/audit.json
  role: data
  note: 99根と混合小clutterの全SG対照、合成族。
- path: research/experiments/facet-free-core-contrast-20261231/incremental-audit.json
  role: data
  note: 全140009状態、211528増分遷移の一致。
- path: research/experiments/facet-free-core-contrast-20261231/incremental-timing.json
  role: data
  note: 凍結99根の全SG setup込み5回比較。
- path: research/experiments/facet-free-core-contrast-20261231/parent-audit.json
  role: data
  note: 独立全下方閉族、閉包とcoreの商及びsubmask方式確認。
- path: research/experiments/facet-free-core-contrast-20261231/new-holdout.json
  role: data
  note: 独立7×7幾何残余36根、4484合法状態、固定seedと原盤点番号。
- path: research/experiments/facet-free-core-contrast-20261231/new-holdout-timing.json
  role: data
  note: fresh36全SG setup込み5回。
- path: research/experiments/facet-free-core-contrast-20261231/MANIFEST.sha256
  role: manifest
  note: 実験SHA-256。
scope: 供給済み極小禁止辺反鎖・rank上限r、個別合法活性支持。残余正規化・自由点のSGは既知。選点一手の追加包含だけを検査する証明と有限計時。Python全SGの比較であり既存C++短絡P/Nより速いとは言わない。
evidence: 全称の一方向包含証明、独立全下方閉族と99凍結実残余の140009状態・211528活性遷移、setup込み5回の比較、合成全facet列挙との差。
---

極小禁止辺族Eでvを追加する。vを含まぬ未変更辺族U、vを含む辺からvだけ除いた短縮族Hに分ける。元の最小性からU内・H内は各々反鎖で、u∈Uがh∈Hに含まれること（等号含む）も元のh∪{v}との包含に反する。従って新規包含は **h⊆u** の方向のみ。単点禁手とそれに接する辺の除去は辺全体を消すだけで新規包含を起こさない。生存Hを全保持、UはHを含むものだけ落とす。固定rank rでHをhash setとし、Uの真部分maskを調べればO(|U|2^r)比較。一般最小化の全交差O(m²)比較を避ける（Hが少ないとき線形照合）。選点後に活性支持から漏れる合法点の偶奇をSGにxorする。

K8032のfacet閉包は現在の支持外孤立合法点の追加に等しい。極小辺に接する点vはその辺の他点を選ぶ合法延長からvを欠く終端が存在するからである。閉包からラベル固定極小clutterへの商は全facet列挙不要。99凍結根の合計閉包10834に対し活性clutter6988キー（全SG、盤間共有なし）。hubと64個の独立禁止pairを完全joinした抽象連結族は2^64+1 facets、3^64+1閉包、成分分離clutter130キーだが、既知のjoin/成分分離でも容易な例である。

独立全7774下方閉族n≤5と99凍結根の140009合法局面・211528活性遷移で従来の一般正規化と増分結果及びSGが一致。setup込みPython全SGを5回交互測定。固定27/holdout36/fresh36でindexed raw中央値 .0530/.0679/.0386s、incremental .0449/.0541/.0315s、generic正規化 .0804/.0962/.0527s。元のPython全SG比約1.18–1.25倍高速、generic比1.67–1.79倍。追加の7×7 fresh36（固定seed5320261231、8〜16live、43試行、禁止quad6,364、全211,876行列式を独立公式で一致、旧99とのラベル固定残余重複0）でも全4484状態一致。5回中央値raw .034315s→incremental .027806s、約1.23倍。旧99と異なる新規標本で確認した。一般solverの高速化、未知の11×11勝敗、既存C++との優越は未証明。

[再現実験](../../experiments/facet-free-core-contrast-20261231/README.md)
