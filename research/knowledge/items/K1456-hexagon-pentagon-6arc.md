---
id: K1456
title: "六角形の五角形点 6-arc 定理 (char 2): 正則 hyperoval H 内の非退化 6-subset の 6 つの部分 pentagon 共有点は 6-arc (3点共線なし)。補題Pair (σ₁=σ₃=0 不可能)・定理I (N∈S なら C(S)∩H=S、S⊆C₀ なら C(S)=C₀)。D6 逆方向の独立別証明 (H 内) も付随 [PROVEN・全称 q=2^h]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] 補題Pair: 相異なる a,b,c,d ∈ GF(q) で σ₁=σ₃=0 は不可能。証明: σ₁=0 → a+b=c+d=:s、σ₃=ab(c+d)+cd(a+b)=s(ab+cd)。σ₃=0 → s=0 (a=b で矛盾) または ab=cd (T²+sT+ab の根対 {a,b}={c,d} で矛盾)。q=16/32/64 全 4-subset 列挙で bad=0 (1,820/35,960/635,376)。"
- "[PROVEN・全称] 定理I: H 内 5-subset S について N∈S なら C(S)∩H=S ちょうど、S⊆C₀ なら C(S)=C₀。証明: S は 5-arc → 一意 conic。N∉C₀ (nucleus) より C(S)≠C₀、2 conic の交点は高々 4 点 → C(S)∩C₀ は S の 4 点に一致、N∈C(S) を足して C(S)∩H=S。閉形式 (par4+N: X²+σ₁XY+σ₂XZ+σ₃YZ+σ₄Z²、par3+INF+N: XY+σ₁′XZ+σ₂′YZ+σ₃′Z²) で q=8/16 全 5-subset・q=32 全 35,960+4,960 件・2 既約多項式で確認。K1454 レジューム (a) 系H 交点計数を閉鎖。"
- "[PROVEN・全称] 定理W: H 内非退化 6-subset (par5+N・mixed=par4+INF+N) の 6 pentagon 共有点は 6-arc。GF(2) 多項式恒等式 (機械証明・全 GF(2^h) で成立): par5+N w(t)=(t³+e₁t²+e₂t+e₃, t²+e₁t+e₂, t+e₁) について W1 det[w_a,w_b,w_c]=(a+b)(a+c)(b+c)(d+e)³・W2 det[w_a,w_b,N]=(a+b)(c+d)(c+e)(d+e)・W3 cross(w_a,w_b)_Y=(a+b)(c+d)(c+e)(d+e)。mixed v4=(σ₃,σ₂,σ₁) (4-set)・u_x=(σ₂′,σ₁′,1) (3-set) について M1 det[u_a,u_b,u_c]=(a+b)(a+c)(b+c)・M2 det[u_a,u_b,v4]=(a+b)(c+d)³・M3 det[u_a,u_b,N]=(a+b)(c+d)・M4 det[u_a,v4,N]=(b+c)(b+d)(c+d)・M5 cross(u_a,u_b)_X=(a+b)・M6 cross(u_a,v4)_Y=(b+c)(b+d)(c+d)。相異なるパラメータで右辺はすべて非零 → 6 点は相異なる・3点共線なし。K1455 系2 の「相異なる」を「6-arc」に強化し K1455 残務 を閉鎖。"
- "[PROVEN・全称] 系 (δ の塔): H 内六角形の pentagon 像は非退化なら 6-arc で K1454 定理P を再適用可能、退化 (S⊆C₀) は nucleus N の一点で停止。K1455 定理D6c と合わせ「H 内の δ 塔は六角形で conic 検出として停止するか、6-arc を通って継続する」が確定。"
- "[EXHAUSTIVE] 観察: 定理W の 6-arc W は conic 上に乗らない。q=8/16 全件 (両既約多項式)・q=32 par5+N 全 201,376 件。mixed q=32 (35,960 件) は q≤16 のみ全件。全称主張はしない (K1455 定理D6c より、W が conic 上なら次段は退化するので、塔の非停止予想の根拠)。→ **K1457 で全称証明に昇格** (mixed q=32 全件も閉鎖・可解条件=判別式 Δ₅/Δ₄・iff: conic 内接 ⟺ パラメータ衝突)。"
relations:
- type: extends
  target: K1455
  note: 系2 (非 conic 6-arc の 6 pentagon 点は相異なる) を「6-arc・非共線」に強化し、残務「非退化 6 点の非共線 (q≤16 観察)」の H 内版を全称証明で閉鎖。H 内 D6 逆方向 (定理D6c の H 特殊化) を補題Pair により独立に別証明 (実験 PROOF.md §3、主張としては K1455 と同一・新規性なし)。
- type: depends_on
  target: K1454
  note: 系H の閉形式 (par4+N→(σ₃,σ₂,σ₁)、par3+INF+N→(σ₂′,σ₁′,1)、5点conic→nucleus N) と定理P (5-arc pentagon 共有点=nucleus) に依拠。いずれも全称証明済み。
- type: related
  target: K1450
  note: 定理I により K1450 で言及された C(S) と H の位置関係 (C(S)∩H がちょうどその 5 点) が全称確定。K1454 レジューム (a) を閉鎖。
- type: extended_by
  target: K1457
  note: §6 の EXHAUSTIVE 観察 (W の conic 非内接) と残務 (a) mixed q=32 全件・(c) 全称証明が K1457 で閉鎖され、塔の非停止が第1 6-arc 段まで全称証明された。
artifacts:
- path: research/experiments/ag2q-hexagon-pentagon-6arc-20261130/PROOF.md
  role: proof
  note: 補題Pair・定理I・定理W (恒等式 W1-W3・M1-M6) の証明、K1455 定理D6c の H 内別証明、塔の系、開発バグ5件の開示
- path: research/experiments/ag2q-hexagon-pentagon-6arc-20261130/probe_k1456.py
  role: verification
  note: 主実装。37 checks PASS (記号 GF(2) 恒等式 S1-S9、H 内 6-subset 全列挙 q=8/16、q=32 N含有 237,336 全件・C₀のみ 1,107,568=C(33,6)、q=32 par5+N 201,376・mixed 35,960 全件 6-arc、q=64 恒等式数値 3,000 標本×2、q=64 補題Pair 全 635,376 件)。2走 byte 同一 out sha256 c8b7b375…
- path: research/experiments/ag2q-hexagon-pentagon-6arc-20261130/verify_k1456.py
  role: verification
  note: '独立実装 (log/exp 表 GF・原始元探索・第2既約多項式 (h=3: x³+x²+1, h=4: x⁴+x³+1, h=5: x⁵+x³+1, h=6: x⁶+x³+1)・nucleus は接線交点から復元・分類は閉形式のみで再計算)。34 checks ALL_OK、両 modulus で counts 完全一致。2走 byte 同一 out sha256 e7fb3310…'
- path: research/experiments/ag2q-hexagon-pentagon-6arc-20261130/out/probe_k1456.json
  role: output
  note: probe 実行ログ
- path: research/experiments/ag2q-hexagon-pentagon-6arc-20261130/out/verify_k1456.json
  role: output
  note: verify 実行ログ
- path: research/log/2026-11-30-k1456-hexagon-pentagon-6arc.md
  role: completion
  note: 経緯 (K1455 並走重複の再構成)・検証・開発バグ・環境リセット 2 回・残務
scope: PG(2,q) 標数2・任意 q=2^h の全称命題。定理W のスコープは正則 hyperoval H 内の六角形 (一般 6-arc の pentagon 非共線は K1455 残務のまま)。W の conic 非内接は EXHAUSTIVE の観察のみで全称主張しない (→ K1457 で全称証明済み・本注記は歴史的記録)。標数奇数は対象外 (対角点非共線)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
---

# K1456: 六角形の五角形点 6-arc 定理

## 主張

PG(2,q)、q=2^h、標数2。正則 hyperoval H = C₀∪{N} 内の非退化
6-subset S の 6 つの部分 pentagon の対角線共有点 (K1454 定理P により
各 5-subset の conic の nucleus) は 6-arc をなす (相異なる・3点共線なし)。
K1454 系H の閉形式を K1454 と全く同じ記号で展開すると、すべての
3 点組の行列式が (相異なるパラメータの差の積) に等しい GF(2) 多項式
恒等式 (W1-W3・M1-M6) になり、右辺は体の中で非零。

## 補題・副産物

- 補題Pair: σ₁=σ₃=0 不可能 (手証明・全列挙確認)。定理D6c の H 内
  別証明の中核。
- 定理I: N∈S なら C(S)∩H=S、S⊆C₀ なら C(S)=C₀。
  K1454 レジューム (a) (系H 交点計数) を閉鎖。
- 系: δ の塔は H 内六角形では「conic 退化 (S⊆C₀ → 一点 N) で停止」
  か「6-arc へ継続」の二択に確定 (K1455 定理D6c と組み合わせ)。
- 観察 (EXHAUSTIVE): 像の 6-arc は conic 上に乗らない → 塔は
  最初の 6-arc でも停止しないと予想される (全称証明は残務)。
  → K1457 で全称証明され予想が確定。

## 検証

- probe 37/37 (記号恒等式 S1-S9、全列挙 q=8/16/32、q=64 数値標本)。
- 独立 verifier 34/34 (log/exp 表 GF・原始元探索・第2既約多項式・
  nucleus=接線交点の復元・閉形式のみで分類再計算・両 modulus で
  counts 一致)。
- 両スクリプト 2 走 byte 同一 (sha256 は artifacts 参照)。
- 1 回目の環境リセットで tree 全喪失後、全ファイルを再構築・再実行し
  出力 hash が完全一致することで決定性を独立確認。

## 限界・残務

- mixed q=32 の W conic 非内接は未全件 (35,960 件)。→ K1457 で全件確認・全称証明ともに閉鎖。
- 一般 6-arc (H 外) の pentagon 非共線は K1455 残務のまま。
- W の conic 非内接の全称証明 (塔の非停止予想)。→ K1457 で全称証明・閉鎖。
- LS/monomial hyperoval への拡張。
