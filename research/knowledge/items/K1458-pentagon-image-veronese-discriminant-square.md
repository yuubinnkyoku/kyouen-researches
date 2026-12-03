---
id: K1458
title: "Pentagon 像の Veronese 行列式 = パラメータ判別式の2乗 (char 2): par5 6×6 は Δ₅²・mixed 6×6 は Δ₄²・K1457 の 7×7 係数比較系は Δ₅ で、det6 = det7²。K1457 残務 (c) 因子同定を閉鎖し、V3/V4 数値観察を全称恒等式に昇格 [PROVEN・全称 q=2^h (正則 H) + monomial 拡張は EXHAUSTIVE/observed]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 定理A (par5): w(T)=(T³+e₁T²+e₂T+e₃, T²+e₁T+e₂, T+e₁) の 6×6 Veronese 行列 (行 = N と w(a..e) の Veronese 行) の行列式は det = Δ₅(a..e)² = ∏_{i<j}(a_i+a_j)² が GF(2)[a,b,c,d,e] 上の恒等式として厳密成立 (両辺とも同一の 120 単項式・斉次次数 20・各変数指数 ≤ 8。det/Δ₅ の精確除商は商 Δ₅・剰余 0)。e 座標では det = D(σ)²、D は K1457 の 6 項崩壊 e₅²+e₃²e₄+e₂e₃e₅+e₁e₂e₃e₄+e₁e₂²e₅+e₁²e₄²。K1457 残務 (c) の非定数対称因子は Δ₅ 自体と確定。"
- "[PROVEN・全称] 定理B (mixed): S={P(a..d),INF,N} の 6 pentagon 点 {N, v₄=(σ₃,σ₂,σ₁), u_x=(x²+σ₁x+σ₂, x+σ₁,1)} の 6×6 Veronese 行列式は det = Δ₄(a..d)² = R(σ)² (R=σ₃²+σ₁σ₂σ₃+σ₁²σ₄)、GF(2)[a,b,c,d] 恒等式 (同一 24 単項式・次数 12)。K1457 V3 (GF(16) multiset 全件) の全称昇格。ボーナス: u 点 4×4 系 (列 X²,Z²,XY,XZ) の行列式 = Δ₄·σ₃ (24 項・次数 9) で、衝突方向 Δ₄ とは独立な第2退化方向 (σ₃=X(v₄)=0) を分離。"
- "[PROVEN・全称] 定理C (par5 7×7 系): K1457 定理T の係数比較系 (未知数 u₁..u₅,α,β、T 次数 6..0 の 7 行) の行列式は det7 = Δ₅ (次数 10・120 項) で、det6 = det7² が記号恒等式として成立。よって K1457 の三角 solve はパラメータ相異なる限り正則で、conic 探索系 (6×6) と係数比較系 (7×7) が同一判別式の2乗関係で接続。"
- "[EXHAUSTIVE/observed] monomial hyperoval 拡張: M_d の機械的妥当性表で q=16 は d=2,8・q=64 は d=32 のみ・q=128 は d=4,6,8,16,32,64 全部有効、q=16 d=4,6 と q=64 d=4,8,16 は共線 3 点あり (完全列挙)。【2026-11-30 訂正: 初出本文は「q=16 は d=2 のみ」としていたが、自 probe 出力 (out/probe_k1458.json N5a) は q16d8='VALID' と出力しており、K1459 定理V (gcd(3,4)=1) により d=2,8 が正しい (erratum・実験 log/out は一次資料として不改変)】有効 (q,d) の全標本で、6 pentagon 点が distinct な 6-subset は全て 6-arc かつ det6≠0 (q=8 d=4,6 全件 210、q=32 d=2/4/6/16 各3,000〜10,000、q=64 d=32 2,000、q=128 d=6 5,000)。妥当性表の d-q 拘束は K1459 定理V/T で全称昇格済み。ただし monomial 版の定理A は開放 (次項候補)。"
relations:
- type: extends
  target: K1457
  note: 残務 (c) (par5 det6 = Δ₅×非定数対称因子の因子同定) を閉鎖 (因子 = Δ₅)。V3 (mixed Δ₄²・GF(16) 全件) と V4 (7×7 系 = Δ₅・数値) を全称恒等式に昇格。
- type: depends_on
  target: K1454
  note: 系H 閉形式 (par5 の w(T)、mixed の v₄/u_x) に依拠。
- type: depends_on
  target: K1456
  note: 6-arc としての pentagon 像 (定理W) と §3 の退化構造が下敷き。
- type: related
  target: K1453
  note: LS/monomial hyperoval 内の同一主張は定理Aの構造が正則 H の parabola 閉形式に依存するため本項では観察層のみ。
- type: extended_by
  target: K1459
  note: monomial 妥当性表 (N5a) の全行と col 観察値 4 件 (80/1344/4032/1344) が K1459 定理V/T (gcd(i,h)=1・q(q−1)(2^g−2)/6) で全称説明された。「q=16 は d=2 のみ」の本文誤記も K1459 で訂正確定。
- type: related
  target: K1469
  note: N5b の退化行の計数理論が国勢調査として確定 (d∈{2,2^{h−1},q−2} は conic+nucleus 行で総 C(q+1,6)、q=32 d=4/8 は 46128・d=6 は 49569 の sporadic conic 6-subset)。妥当性表に d=q−2 行 (全 h で hyperoval) が欠けていたことを指摘。
artifacts:
- path: research/experiments/ag2q-veronese-discriminant-square-20261130/PROOF.md
  role: proof
  note: 定理A/B/C・u系ボーナス・monomial 拡張・machinery 校準の証明と開発バグ (esym2 の次数空間次元誤認) の開示
- path: research/experiments/ag2q-veronese-discriminant-square-20261130/probe_k1458.py
  role: verification
  note: '主実装。14 checks PASS (記号 S1-S7: 構成・det6=Δ₅²・精確除商・D(σ)²・7×7 系 det7=Δ₅ と det6=det7²・mixed Δ₄²=R²・u系 Δ₄σ₃。有限 N1-N6: 数値 det6 全件 q=8,16,32 + 標本 q=32,64 (par5 14,424 / mixed 42,850 非零 hexagon)・7×7 数値・machinery 校準 15,134 件・monomial 妥当性表と 6-arc 標本・組合せ計数)。2走 byte 同一 out sha256 5becf9a1…'
- path: research/experiments/ag2q-veronese-discriminant-square-20261130/verify_k1458.py
  role: verification
  note: 独立実装。6 checks ALL_OK (dict engine + graded-lex・Leibniz/最終行展開・第2既約 modulus の q×q 乗法表・tangent 交点 nucleus・RREF rank・D=Δ₅ と R=Δ₄ の独立再導出)。2走 byte 同一 out sha256 b6db0768…
- path: research/experiments/ag2q-veronese-discriminant-square-20261130/out/probe_k1458.json
  role: output
  note: probe 実行ログ
- path: research/experiments/ag2q-veronese-discriminant-square-20261130/out/verify_k1458.json
  role: output
  note: verify 実行ログ
- path: research/log/2026-11-30-k1458-veronese-discriminant-square.md
  role: completion
  note: 経緯 (K1457 残務 (c) から着手)・verify engine バグの特定と修正・検証・残務
scope: PG(2,q) 標数2・正則 hyperoval H の parabola モデルに限る全称命題 (q=2^h, h≥2)。monomial hyperoval は妥当性表が完全列挙 (EXHAUSTIVE、d-q 拘束は K1459 で全称昇格)、6-arc/det6≠0 は標本観察 (observed)。LS hyperoval (K1453) は対象外。δ 塔は第1 6-arc 段まで (K1457 と同一 scope、本項は新たな iterate 制御を与えない)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
---

# K1458: Pentagon 像の Veronese 行列式 = 判別式の2乗

## 主張

正則 hyperoval H 内の hexagon の 6 pentagon 点の Veronese 行列式は、
par5 では Δ₅²、mixed では Δ₄² という閉形式を持ち、K1457 の 7×7 係数
比較系の行列式は Δ₅ で det6 = det7² が成り立つ。すべて GF(2) 多変数
多項式としての厳密な恒等式 (2 独立 engine で単項集合完全一致)。

## 中心的な構造

- 「6 点が conic に載る ⟺ det6 = 0」(K1457) と「載る ⟺ Δ = 0」が
  対称式の次数付けから Δ² の閉形式に固定される。斉次性から det6 は
  対称 20 次で、零点構造が Δ₅ のみを持つため det6 = c·Δ₅² (c=1)。
- det6 = det7² は、conic 探索系と K1457 の三角 solve 系が同一の
  判別式を 2 乗で挟むことを示し、両証明戦略の同値性を行列式 1 本で
  認証する。
- u 系 4×4 = Δ₄·σ₃ は、衝突方向 (Δ₄) と v₄ 退化方向 (σ₃) の分解。
- monomial 拡張では妥当性表 (どの (q,d) が hyperoval か) は完全列挙
  で確定、6-arc 性は大規模標本で支持。【2026-11-30 訂正・K1459】
  妥当性表の全行と col 計数は K1459 定理V/T (gcd(i,h)=1) で全称証明
  昇格。当初本文の「q=16 は d=2 のみ」は誤記で、正しくは d=2,8
  (自 probe 出力が正しく VALID と出力していた)。

## 検証

- probe 14/14 (記号 S1-S7 + 有限 N1-N6)。第1 modulus 群。
- 独立 verify 6/6 (dict engine・graded-lex・Leibniz/最終行展開・
  第2 既約 modulus の乗法表・tangent 交点 nucleus・RREF)。
- 両スクリプト 2 走 byte 同一 (sha256 は artifacts 参照)。
- 妥当性表の独立再検証は K1459 (2 実装・行列式不使用の直線計数を含む)。

## 限界・残務

- monomial hyperoval 版の定理A (det の閉形式) は未解決 (K1459 で
  対象 (q,d) の全称確定済み・閉形式自体は次項候補)。
- δ 塔の第2段以降 (H を離れた後) の非停止は引き続き未解決。
- LS hyperoval (d が非単射になる側) は本項の妥当性表に含まれない。
