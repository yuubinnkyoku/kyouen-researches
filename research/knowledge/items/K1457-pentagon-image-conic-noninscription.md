---
id: K1457
title: "五角形像の conic 非内接定理 (char 2): 正則 hyperoval H 内の非退化六角形の 6 つの pentagon 共有点は、いかなる (退化も含む) conic・非零二次形式にも全て載らない。可解条件は quintic/quartic 判別式 Δ₅=∏(a_i+a_j)・Δ₄=∏(a_i+a_j) と厳密一致 (パラメータ衝突 ⟺ 共 conic)。δ 塔は第1 6-arc 段でも停止しない [PROVEN・全称 q=2^h]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 定理T (par5+N): S={P(a..e),N} (a..e 相異なる) の 6 pentagon 点 {N, w(a..e)} に非零二次形式は載れない。証明: F(N)=0 で Y² 係数 b=0、G(T)=F(w(T)) は T-次数6・T⁶ 係数 u₁、p₅|G ⟺ G=p₅(αT+β)。係数比較は単位ピボットの三角系 (u₁=α, u₃=β+αe₁, u₄=α(e₂+e₁²)+βe₁, u₅=α(e₃+e₁³)+β(e₂+e₁²), u₂=α(e₄+e₁e₃+e₁⁴)+β(e₁e₂+e₁³))、残り 2 本が αP₁+βQ₁=0・αP₂+βQ₂=0 (P₁=e₅+e₁²e₃+e₁⁵, Q₁=e₄+e₁²e₂+e₁⁴, P₂=e₃²+e₁e₂e₃+e₁²e₄+e₁⁴e₂+e₁⁶, Q₂=e₅+e₂e₃+e₁e₂²+e₁²e₃+e₁⁵)。可解条件 D=P₁Q₂+Q₁P₂ は6項に崩壊 (e₅²+e₃²e₄+e₂e₃e₅+e₁e₂e₃e₄+e₁e₂²e₅+e₁²e₄²) し、σ代入で D=Δ₅(a..e)=∏_{i<j}(a_i+a_j) (char 2 quintic 判別式) と単項式集合として完全一致 (120 項)。相異なる ⟹ Δ₅≠0 ⟹ (α,β)=0 ⟹ F=0。"
- "[PROVEN・全称] 定理T' (mixed): S={P(a..d),INF,N} の 6 pentagon 点 {N, v₄=(σ₃,σ₂,σ₁), u_x=(x²+σ₁x+σ₂, x+σ₁, 1)} に非零二次形式は載れない。H(x)=F(u_x) (次数≤4・x⁴ 係数 u₁) について p₄|H ⟺ H=u₁p₄ で三角解 u₃=u₁σ₁, u₄=u₁(σ₂+σ₁²), u₅=u₁σ₃, u₂=u₁(σ₄+σ₁σ₃) (N+4 u点を通る conic は pencil 中 F₀=X²+σ₁XY+(σ₂+σ₁²)XZ+σ₃YZ+(σ₄+σ₁σ₃)Z² のみ)。第6条件 F(v₄)=u₁R、R=σ₃²+σ₁σ₂σ₃+σ₁²σ₄=Δ₄(a..d) (char 2 quartic 判別式・24 項完全一致)。相異なる ⟹ R≠0 ⟹ F=0。4 u点は conic XZ+Y²+σ₁YZ+σ₂Z² 上の点という構造も確定。"
- "[PROVEN・全称] 主定理: H 内の非退化六角形 (K1456 §3 より N を含む) の 6 pentagon 共有点は、いかなる conic 上にも無い (より強く: 6点で値が全て0になる非零二次形式が存在しない = 6×6 Veronese 行列が正則)。iff 版: 形式が存在する ⟺ Δ₅=0 (par5) / Δ₄=0 (mixed) ⟺ パラメータ衝突。K1456 §6 EXHAUSTIVE 観察の全称証明への昇格、K1456 残務 (a) mixed q=32 全件 (35,960) も閉鎖。"
- "[PROVEN・全称] 系 (δ塔の非停止・第1段): 非退化六角形 → W=6-arc (K1456 定理W) → W は conic 非内接 (本項) → K1455 定理D6c により W の pentagon 像は非退化。よって H 内非退化六角形から始めた δ塔は少なくとも2つの非退化 iterate を通る。第2 iterate は一般に H を離れるため、それ以降の非停止は未解決。"
- "[PROVEN] ボーナス恒等式 (mixed): det Veronese(N, v₄, u_a..u_d) = Δ₄(a,b,c,d)²。GF(16) multiset 全件 (3,876/3,876・次数12<16 で恒等式証明) + q=32/64 数値 3,000+3,000。par5 の 6×6 Veronese 行列式は Δ₅×(非定数対称因子) (数値観察)。par5 の 7×7 系行列列式 = Δ₅ は q=16/32/64 各500 で数値再導出 (verify V4)。→ K1458 で両方とも全称確定: det6 = Δ₅² (非定数因子は Δ₅ 自体)、mixed Δ₄² と 7×7 系 = Δ₅ は記号恒等式、det6 = det7²。"
relations:
- type: extends
  target: K1456
  note: 定理W (pentagon 像 6-arc) の直後に §6 観察 (conic 非内接・EXHAUSTIVE q≤32) を全称証明に昇格し、残務 (a) mixed q=32 全件と (c) conic 非内接の全称証明を閉鎖。系 (δの塔) を「第1 6-arc 段でも停止しない」に強化。
- type: depends_on
  target: K1454
  note: 系H 閉形式 (par4+N→(σ₃,σ₂,σ₁)、par3+INF+N→(σ₂′,σ₁′,1)、par5 の e₁..e₅) と定理P に依拠。
- type: depends_on
  target: K1455
  note: 定理D6c (6-arc conic 内接 ⟺ D6 退化) により塔の非停止系を導出。
- type: related
  target: K1453
  note: LS/monomial hyperoval 内の pentagon 像の conic 非内接は本項では未解決 (正則 H の parabola モデル固有の閉形式を使用)。
- type: extended_by
  target: K1458
  note: 残務 (c) (par5 det6 の非定数対称因子) は Δ₅ 自体と確定し、V3/V4 の数値観察 (mixed Δ₄²・7×7 系 = Δ₅) は K1458 で全称記号恒等式に昇格 (det6=det7² も確定)。
artifacts:
- path: research/experiments/ag2q-pentagon-conic-noninscription-20261130/PROOF.md
  role: proof
  note: 定理T/T'・主定理・iff 版・Δ₄² 恒等式・塔の系の証明と開発バグ6件の開示
- path: research/experiments/ag2q-pentagon-conic-noninscription-20261130/probe_k1457.py
  role: verification
  note: '主実装。21 checks PASS (記号 GF(2) 多変数 S1-S10: 構成・各消去段階の閉形式検証・D=Δ₅ (120項)・R=Δ₄ (24項) の単項集合完全一致。有限 N1-N8: q=4 (H 自身=唯一の mixed hexagon)・q=8/16/32 両クラス全件・q=64 mixed 全件 635,376 + par5 20,000 標本の 6×6 Veronese 行列式非零、Δ₄² 数値、衝突方向 100+100、組合せ計数)。2走 byte 同一 out sha256 091f975b…'
- path: research/experiments/ag2q-pentagon-conic-noninscription-20261130/verify_k1457.py
  role: verification
  note: 独立実装。8 checks ALL_OK (第2既約多項式・原始元探索 log/exp 表・RREF rank・GF(16)/GF(32) multiset 全件による判別式恒等式証明 (V1/V2)・mixed Δ₄² Veronese 恒等式の GF(16) 全件証明 (V3)・7×7/5×5 系の行列式=Δ₅/Δ₄ の数値再導出 (V4/V5)・第2 modulus で q=8/16/32 全件+q=64 の全件/標本 (V6-V8))。2走 byte 同一 out sha256 c646f8f7…
- path: research/experiments/ag2q-pentagon-conic-noninscription-20261130/out/probe_k1457.json
  role: output
  note: probe 実行ログ
- path: research/experiments/ag2q-pentagon-conic-noninscription-20261130/out/verify_k1457.json
  role: output
  note: verify 実行ログ
- path: research/log/2026-11-30-k1457-pentagon-conic-noninscription.md
  role: completion
  note: 経緯 (K1456 レジューム (a)/(c) から着手・手計算の誤り2件を機械再計算で訂正)・検証・開発バグ・残務
scope: PG(2,q) 標数2・正則 hyperoval H 内の六角形に限る全称命題 (q=2^h, h≥2)。H 外の一般 6-arc・LS/monomial hyperoval (K1453) は対象外。塔の非停止は第1 6-arc 段まで証明済みで第2段以降 (H を離れる) は開放。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
---

# K1457: 五角形像の conic 非内接定理

## 主張

H = C₀∪{N} 内の非退化六角形 S の 6 つの部分 pentagon 共有点の全体に
載る非零二次形式 (したがって任意の conic) は存在しない。 par5+N
の場合は可解条件が quintic 判別式 Δ₅ に、mixed の場合は quartic 判別式
Δ₄ に厳密一致し、六角形のパラメータは相異なるので判別式は非零。

## 中心的な構造

- par5: F(w(T)) と p₅(αT+β) の係数比較は単位ピボットの三角系に落ち、
  残る 2×2 系の行列式が大きく相殺して 6 項になり、σ代入で ∏(a_i+a_j)
  そのものになる。
- mixed: N と 4 つの u 点を通る conic はただ1つ (F₀) で、第6点 v₄ が
  それに載る条件がやはり quartic 判別式。
- 判別式 = 可解条件という一致は「五角形点の座標が対称関数で書ける」
  ことと、char 2 では (x+y) 因子が衝突検出に他ならないことの合成。

## 検証

- probe 21/21 (記号 S1-S10 + 有限 N1-N8)。
- 独立 verify 8/8 (第2 modulus・RREF・multiset 全件証明・数値再導出)。
- 両スクリプト 2 走 byte 同一 (sha256 は artifacts 参照)。

## 限界・残務

- 正則 H のみ。LS/monomial hyperoval への拡張は未解決。
- 塔の第2段以降 (H を離れた後) の非停止は未解決。
- par5 の 6×6 Veronese 行列式 = Δ₅×(非定数対称因子) の因子同定は
  K1458 で閉鎖 (因子は Δ₅ 自体、det6 = Δ₅²)。
