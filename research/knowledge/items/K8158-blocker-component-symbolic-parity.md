---
id: K8158
title: blocker両立成分ORの共有記号消去による多項式終局偶奇証明と有限幾何分離族
kind: proposition
status: proved
topics: [residual-games, grundy, search-methods, strategy-length, verification]
aliases: []
relations:
- type: related
  target: K8157
  note: 局所subset列挙と異なり、記号的に非線形列を打ち消す。
- type: depends_on
  target: K8152
  note: 得た定数または一点pivotの偶奇標的から勝敗を判定。
- type: related
  target: K0683
  note: 既知のrank3有限整数subboard実現を混合分離例に適用。
artifacts:
- path: research/experiments/terminal-parity-local-affine-components-20261230/README.md
  role: proof
  note: blocker両立成分の排他性、線形消去、分離族、測定限界。
- path: research/experiments/terminal-parity-local-affine-components-20261230/certificate.py
  role: verifier
  note: 生成器と局所証明の独立checker。
- path: research/experiments/terminal-parity-local-affine-components-20261230/extra.py
  role: verifier
  note: 証明変異拒否、row8証人、連結分離族とtiming。
- path: research/experiments/terminal-parity-local-affine-components-20261230/extra-audit.json
  role: data
  note: 1803証明照合、厳密証人。
- path: research/experiments/terminal-parity-local-affine-components-20261230/geometric.py
  role: verifier
  note: rank3幾何構成と全四点行列式独立検査。
- path: research/experiments/terminal-parity-local-affine-components-20261230/geometry.json
  role: data
  note: 16・29点有限整数subboard証人。
- path: research/experiments/terminal-parity-local-affine-components-20261230/synthetic.py
  role: verifier
  note: 既知連結族のbounded raw比較。
- path: research/experiments/terminal-parity-local-affine-components-20261230/parent-synthetic.json
  role: data
  note: 親再測定、censored walk明記。
- path: research/experiments/terminal-parity-local-affine-components-20261230/MANIFEST.sha256
  role: manifest
  note: 証明・再現データハッシュ。
scope: 有限残余禁止clutter、供給済み個別合法点と禁止辺。未展開版は明示入力の多項式時間、固定k局所列挙不要。認識は十分条件、非認識はUNKNOWN。有限整数subboard構成は矩形全格子ではない。11×11全盤や一般solver lower bound、実盤速度優越はなし。
evidence: 同時にactiveのblockerは同一連結成分の厳密恒等式とGF2消去、1803証明・1803 RHS反転拒否、16/29点の1820/23751四点行列式、凍結99根と初手1156の独立raw照合。親byte同一再実行。
---

vのblocker集合B_v={e−v:v∈e}とし、blocker mask bの単項式X_bはb全点選択を示す。極大安全終端ではx_v+OR_{b∈B_v}X_b=1。b,cの和集合が安全ならグラフで接続。相異なる連結成分A,Dのblockerは同一安全終端で同時にactiveになれないため、x_v+Σ_A Y_A=1（GF2、Y_A=OR_{b∈A}X_b）。全vで同じ集合Aなら同じ記号列、singletonは単項式列、単一頂点なら一次変数列。拡張行空間上で非線形記号列を打ち消す。列の独立性やゼロを仮定しない。checkerはpartitionが全blockerを覆い別群が両立不能であることと選択行のxorのみ確認すれば足りる。未展開計算はΣ_v O(|B_v|²)安全判定＋多項式線形消去、局所全subset列挙不要。上限付き積展開は安全でない単項式を零とし、予算超過なら成分全体を不透明列に戻す（部分切捨て不可）。

奇数d≥3の自由点Dとa,z、禁止pair {a,t} (t∈D∪{z})、禁止triple {z,i,j}(i,j∈D)。各iで x_i+x_a+Σ_{j≠i} x_z x_j=1、奇数d行をxorすると各非線形項d−1回で打消され、x_a+Σ_i x_i=1。終端は{a},D,{z,i}で長さ1,d,2。pivot zでaが勝ち手。既存edge/twin/simplicialだけでは証明不可、≥2^d安全集合を持つ。K0683で実現可能なrank3 clutterで、16/29点整数subboardの全四点行列式で7/16の意図した禁止quadだけを確認。別の連結guard対＋右pair鎖に120点60行の定数偶奇証明。3tile30点ではraw26252訪問に対し証明生成＋checker約1ms（親CPython）；4tileは3万capでraw未解決ゆえ数値比は出さない。

実凍結99根・初手後1156ではbaseline 0/254、twin/simplicial 9/437、component非展開10/459、上限8展開12/488。新たな実7点root証明はextra-auditのfresh36 row8。CPython実盤親再測定raw0.112sに対しcomponent+fallback0.330s。認識成果であり既定gate速度向上ではない。

[証明・監査](../../experiments/terminal-parity-local-affine-components-20261230/README.md)
