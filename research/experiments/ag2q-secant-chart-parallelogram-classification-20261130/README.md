# K1443: secant chart (hinf=2) parallelogram classification

正規形 hyperoval H = {P(t)=(t²,t,1)} ∪ {INF=(1,0,0), N=(0,1,0)} の内部チャート
（ℓ∞ ∩ H = 2 点）における chart-parallelogram の完全分類。

- **定理 T（tangent chart）**: 平行四辺形 ⟺ u-座標（u=1/(t+t₀), u(INF)=0）
  の零和 4-集合。計数 q(q-1)(q-2)/24（全 h）。
- **定理 S（conic-secant chart）**: 平行四辺形 ⟺ A-座標（A=(t+1)/t, A(INF)=1）
  の μ₃-コセット ∪ {N}。計数 (q-1)/3（h 偶数）/ 0（h 奇数）。
- external chart（K1442, h 奇数 (q+1)/3）と相補的。

実行: `bash fresh_run.sh`（Node.js + Python3、決定的、約 12 秒）。
出力: `out/probe_k1443.json`（sha256 正本は MANIFEST.md）、`out/verify_k1443.json`。

