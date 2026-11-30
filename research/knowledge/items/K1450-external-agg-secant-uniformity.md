---
id: K1450
title: "external チャート4点部分集合u-ヒストグラム集計の閉形式 [PROVEN・全称・secant一様性ルート]、補題U/U'（σ一様性）、secant/tangent R恒等式の独立全称証明、全external直線N3一定 [EXHAUSTIVE q≤64]、K1444残務完全閉鎖"
kind: theorem
status: proven
topics: [geometry]
aliases:
- "[PROVEN・全称・任意hyperoval] 補題U: PG(2,q) (q=2^h) のhyperovalは接線を持たず、任意の点D∉Hを通るH-secantはちょうど(q+2)/2本 (2σ(D)=q+2)。"
- "[PROVEN・全称・任意hyperoval+任意external直線] 定理X: R:=Σ_{4点部分集合S⊂H}#held(S) = (q+1)C((q+2)/2,2) = q(q+1)(q+2)/8。#held∈{0,1,3} (K1445定理D) より N5=q(q+1)(q+2)/8−3·N3(ℓ∞)、N6=q(q+1)(q+2)(q−4)/24+2·N3(ℓ∞)。N3(ℓ∞)=#{S:δ(S)=ℓ∞} のみがチャート依存。"
- "[PROVEN・全称・正則hyperoval正規形チャート] 閉形式 (N3はK1442): h奇数 N3=(q+1)/3・N5=(q+1)(q−2)(q+4)/8・N6=q(q+1)(q+2)(q−4)/24+2(q+1)/3。h偶数 N3=0・N5=q(q+1)(q+2)/8・N6=q(q+1)(q+2)(q−4)/24。K1449出版の全列挙データ q=2,4,8,16,32,64,128 の7点すべてに厳密一致。"
- "[PROVEN・全称] 補題U': ℓ∞∩H={A,B} の2点共有チャート (conic-secant X+Y=0 と tangent Z=0 を包括) で σ_C(D)=q/2 (D∈ℓ∞∖{A,B}、ちょうどq−1方向、{A,B}の2方向は到達不能)、R_C=(q−1)C(q/2,2)=q(q−1)(q−2)/8。K1449 secant/tangent 集計閉形式はすべて N5+3N3=q(q−1)(q−2)/8 を満たし、集計レベルの恒等式が場合分解と独立に全称証明された (内訳自体はK1449依存のまま)。external と一本化すると R=(q+1−k)C((q+2−k)/2,2) (k=|ℓ∞∩H|∈{0,2})。"
- "[EXHAUSTIVE q≤64] 観察E: 全external直線 (X+Y+cZ族外を含む全q(q−1)/2本) でヒストグラム(N3,N5,N6)が一定 (q=4: 6/6・q=8: 28/28・q=16: 120/120・q=32: 496/496・q=64: 2016/2016本。q≤16 は本項 kit、q≤64 は K1451 probe D6 で拡大)。Tr(c)=1族は全体のごく一部なのでK1442のN3が族を超えて一定という新観察。全称主張しない (Stab(H)のexternal直線軌道構造が未確定)。"
- "[解明] K1449観察「h奇数 N5/((q+1)/3)=27·(1,15,231)」は N5/((q+1)/3)=3(q−2)(q+4)/8 の帰結 ((q−2)(q+4)/8=1,15,231 at q=8,32,128)。"
relations:
- type: refines
  target: K1444
  note: 残務「external の u-ヒストグラム {5,6} 内訳閉形式」を閉形式化・PROVEN で閉鎖。これで K1444 の集計セルは全チャート族 (tangent/secant/external) で閉形式が揃い、残務ゼロ。
- type: refines
  target: K1449
  note: external N5/N6 の閉形式を同定 (K1449 は FINITE データのみ)。secant/tangent 側は R 恒等式の独立全称証明を追加。「27·(1,15,231)」観察を解明。
- type: related
  target: K1442
  note: external 平行四辺形計数 N3=(q+1)/3 [h奇]/0 [h偶] を閉形式の入力として使用。観察E はその族外一定性の有限観察。
- type: related
  target: K1445
  note: #held∈{0,1,3} (定理D・対角点共線) が R=N5+3N3 の分解の基礎。u=4 不在と整合。
- type: related
  target: K1443
  note: 補題L (λ-ラベル) による σ(D_λ) の別証明面で方向公式 D1–D4 の系を使用。
- type: related
  target: K1451
  note: 観察E は K1451 (対角線 δ(S) の直線別ヒストグラム・δ-count=N3) により q≤64 に拡大。external の N3=(q+1)/3 [h奇] の内訳が par2 δ-全単射 (各1) + par3+N (各(q−2)/3) と確定し、N3 クラス一様性の統一説明へ接続。
artifacts:
- path: research/experiments/ag2q-external-agg-secant-uniformity-20261130/PROOF.md
  role: proof
  note: 補題U/U'・定理X の全称導出・λ-ラベル別証明面・観察E・開発バグ4件の開示
- path: research/experiments/ag2q-external-agg-secant-uniformity-20261130/probe_extagg.py
  role: verification
  note: 決定的 probe。57 checks PASS (C1–C9b)、2走 byte 同一 sha256 979693e1…
- path: research/experiments/ag2q-external-agg-secant-uniformity-20261130/verify_k1450.py
  role: verification
  note: 独立実装 (逆既約多項式・比構成方向点・Fermat逆元・グループ化R)。33 checks ALL_OK、2走 byte 同一 sha256 c2358e7f…
- path: research/log/2026-11-30-k1450-external-agg-secant-uniformity-declaration.md
  role: declaration
  note: 事前登録表 (publish-then-execute・事前実行の開示形式)
- path: research/log/2026-11-30-k1450-external-agg-secant-uniformity-completion.md
  role: completion
  note: 偏差ゼロ・全チェック PASS・残務一覧
scope: 補題U/U'・定理X は任意 hyperoval・全 q=2^h の全称主張。N3/N5/N6 閉形式は正則 hyperoval 正規形チャートに限る (N3 は K1442 依存)。LS・monomial hyperoval への拡張と観察E の全称化は残務。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。
---

# K1450: external チャート集計の閉形式（secant 一様性ルート）

## 主張

1. **補題U [PROVEN・全称]**: 任意の hyperoval は接線を持たない
   （P∈H を通る 1 本が接線なら残り q 本に q+1 点が乗らない）。
   よって任意の D∉H で 2σ(D)=q+2、**σ(D)=(q+2)/2**。
2. **定理X [PROVEN・全称]**: external チャートで (S, 成立マッチング)
   ⟺ (D∈ℓ∞, D を通る 2 本の secant) の一対一対応により
   **R=q(q+1)(q+2)/8**。#held∈{0,1,3} より
   **N5=q(q+1)(q+2)/8−3N3**、**N6=q(q+1)(q+2)(q−4)/24+2N3**。
   正則 hyperoval 正規形チャートでは:
   - h 奇数: N3=(q+1)/3、N5=(q+1)(q−2)(q+4)/8、
     N6=q(q+1)(q+2)(q−4)/24+2(q+1)/3。
   - h 偶数: N3=0、N5=q(q+1)(q+2)/8、N6=q(q+1)(q+2)(q−4)/24。
   K1449 の全列挙データ 7 点に厳密一致。
3. **補題U' [PROVEN・全称]**: 2 点共有チャート（secant/tangent）で
   **σ_C(D)=q/2**（q−1 方向）・**R_C=q(q−1)(q−2)/8**。
   K1449 secant/tangent 集計の R 恒等式の独立全称証明。
4. **観察E [EXHAUSTIVE q≤64]**: 全 external 直線で N3 一定
   （q≤16 は本項 kit、q≤64 は K1451 で拡大）。
5. **K1449 観察「27·(1,15,231)」解明**: 3(q−2)(q+4)/8 因数分解。

## 背景

K1449 は secant 側の集計閉形式を PROVEN にしたが external 側は
q≤128 の有限データのみで、「N5/((q+1)/3)=27·(1,15,231)」の一般式は
未同定だった。本項は「hyperoval は接線を持たない」という古典的事実から
σ(D) が普遍定数になることに出発し、external 集計が**場合分解なしで**
閉形式になることを示した。K1444 の external 側残務を閉鎖し、
K1441 の max_u(4) bookkeeping・K1449 の集計セルは全チャート族で
閉形式・証明扱いが揃った。
