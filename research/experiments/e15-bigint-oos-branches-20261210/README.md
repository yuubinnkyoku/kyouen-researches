# e15: BigInt CF 拡張 — out-of-scope 38 分岐の principal 判定と neither-orbit 上界の直接縮小

date: 2026-12-10
lane: 長期レーン (long-term) — s11 eシリーズの後続 (e13/e14 の直接の継続)
status: computed — S15a/S15b 較正 2 実行 byte-identical・S15c/S15d (mode oosb)
判定セット 18 分岐 3,646 類の確定判定 (unres=0)。
**neither-orbit 上界 20,432 → 16,968** (exact 594 = in-scope 412 +
out-of-scope 182、kept 16,374 = 未判定 20 分岐の boundD3)。

## 概要

e12 (K2036, Theorem B: realized ⟺ live ∧ principal) と e13 (K2037, 独立 CF
principal 機械) は判定範囲を「4Δ′ < 2^53 の 57 分岐」に限り、残る 38 分岐
(out-of-scope) の 20,020 類 (boundD3) は旧来の上界のまま残していた。本 kit は
e13 の CF principal 機械を **BigInt 演算に移植** (e15CF) し、double では整数
厳密性が保てない 4Δ′ ≥ 2^53 (Δ′ は 52〜95 bit) の分岐まで判定範囲を拡張する。

## 成果

1. **S15a 合成較正 (BigInt 機械)**: e13 S7a と完全同一 scope
   (非平方 Δ′∈[2,90] × N=±1..±40, |γ|≤6000, 双方向) で e13 出版値と完全一致:
   CF-principal 1,901 / brute 1,889 / 構成的検証 1,901 / beyond cap 12 /
   no-primitive-hit 0 / max cycle 12。**brute 総当たりが独立 ground truth**
   (偽陽性 0・偽陰性 0) であり、判定 semantics の正しさはここで機械検証される。
2. **S15b in-scope 差分較正**: 57 分岐全 36,920 類で e13CF (double) と
   e15CF (BigInt) を全フィールド (swIdx/mu/lam/window/hits/firstHit/
   firstPrimHit/primHits/principal/unresolved) で照合 — **不一致 0**。
   さらに BigInt 機械単独で in-scope 全球値 (pl=1060, census 301/301/46/412,
   unreal=11912, unres=0, maxlam=1,273,422) を pinned e12.log と完全一致で再現。
3. **S15c 判定セット 18 分岐の確定判定 (mode oosb)**: out-of-scope 38 分岐のうち
   推定判定コストが小さい 18 分岐 (probe-resolved 15 + 小 boundD3 3、
   boundD3 計 3,646) の bound 対象類 (live ∧ hardFpp) を全判定
   (**judged 3,646 / live-hardFpp 3,646・unresolved 0**)。判定前に各分岐の
   live∧hardFpp 計数が e11 boundD3 と一致することを検証 (e13EnumClasses による
   boundD3 検証の out-of-scope 拡張)。
   結果: **exact neither 182** (per-branch: pos(11629,1369)=110,
   neg(8465,8356)=18, pos(10933,3265)=22, neg(24373,12356)=14, pos(28225,1261)=6,
   neg(13108,9113)=4, pos(53353,1405)=4, pos(9962,6997)=2, pos(121138,35369)=2、
   他 9 分岐 0)、**unrealized 3,464** (上界から除去)。
4. **S15d 上界集計**: neither-orbit 上界 **20,432 → 16,968**
   (exact 594 + kept 16,374)。20,432 が初めて直接縮小した。
5. **λ 実測 (probe/lams)**: 全 38 out-of-scope 分岐の first-live-class λ を測定
   (probe cap 2M / lams cap 60M)。BigInt CF 歩行速度 ~4.2M steps/s (単独 CPU・
   cgroup 1 core 実測)。oosb 1 走 ~9 分。

## e14 (K2038) との関係・共有系譜の開示

s11 レーンの e14 kit (K2038) は e13CF pass-2 (転送行列による遠方原始判定) の
イベント行列アライメントバグ (evW[0]=I 無条件 push) を発見・修正した。本 kit は
**pinned e13 スクリプト (sha256 470589f0…) から機械部を逐語抽出**しているため
pass-2 は同じバグを含む。ただし:

- 本 kit の判定 semantics は **principal = (hits > 0)** であり、hits 計数
  (firing) は qm・転送行列を使わない。oosb run は wantFarPrim=false で
  pass-2 の出力 (primHits/firstPrimHit) を一切集計に使わない。
  **したがって S15c/S15d の結果は K2038 バグの影響を受けない。**
- S15b の差分較正は e13CF と e15CF が同じ pass-2 を共有する
  (K2038 が指摘する shared-bug 照合) であり、検証対象は **BigInt 移植の
  忠実性** (算術レベル) であって pass-2 アルゴリズムの正しさではない。
  判定 semantics の正しさは S15a の brute 総当たり較正 (実装独立) が担う。
- firstPrimHit/primHits フィールドを本 kit の成果として使用しない
  (構成的点は mode constr による将来課題)。

## BigInt 移植の数学 (e13CF との差分)

e13CF は phase A (swIdx 検出) のみ BigInt で、reduced cycle 歩行 (phase B1/B2)・
窓歩行・pass-2 (転送行列構築) は double (4Δ′<2^53 で整数厳密) を使っていた。
e15CF は CF 状態 (P,Q) の歩行を全て BigInt に置き換え、D の大きさに非依存にした:

- phase A: e13 と同一 (元から BigInt)。
- phase B1/B2/窓歩行/pass-2: `a = floordiv(P+s, Q)`・`Pn = aQ − P`・
  `Qn = (D − Pn²)/Q` を BigInt で実行。reduced 条件 (1≤Q≤2s+1, P+Q≥s+1,
  P≤s, P+s≥Q) も BigInt 比較。
- qm (q_i mod ℓ) 追跡・firing (周期代数)・転送行列: 引き続き mod-ℓ の Number 演算。
  ℓ は小素数 (ℓ²|N) で D の大きさに非依存。e13CF は phase 間で qm の符号代表を
  混在させていたが、≡0 判定は合同類のみに依存するため結果は不変
  (S15b の全フィールド差分 0 が機械検証)。
- hit 判定・Galois 純周期性・窓 semantics (sw+μ+2λ+128) は整数論的なので
  D の大きさに非依存 (e13 README の証明概略がそのまま適用)。
- e15ConstructAt: 構成歩行も BigInt 単一ループ化 (double 境界なし)。

実装較正: probe λ 表 38/38 が旧ビルド (env reset 前の同名スクリプト) と完全一致
(クロスビルド再現)。pos(11629,1369) の S15c 判定行 (pl=110 neither=110
unreal=578 maxlam=3,427,390) も旧ビルドと全列一致。

## 判定セットの選定 (probe/lams 根拠・コスト基準)

38 out-of-scope 分岐の最初の live 類の λ を測定した (probe cap 2M / lams
cap 60M):

- probe (cap 2M): 15 分岐で λ≤2M に確定 (λ = 12〜1,714,053)。
- lams (cap 60M): 残り 23 分岐中 11 分岐で λ 確定 (λ = 2,272,414〜26,869,038)、
  12 分岐は λ>60M (未確定)。pos(9962,6997) は first-live λ=2,272,414
  (principal=true) を初実測 — 高速レーン第30セッションの period(√Δ′) 実測と
  一致・S15c maxlam も同値。
- 判定セット (18 分岐) = probe-resolved 15 分岐 (first-live λ≤2M) +
  lams-resolved かつ boundD3≤24 の 3 分岐 (pos(9962,6997) boundD3=4、
  pos(121138,35369) boundD3=4、pos(46705,24578) boundD3=24)。
  選定基準は推定判定コスト (boundD3 × 典型 λ)。
- 判定セット 18 分岐の boundD3 計 3,646 (全 38 分岐 boundD3 総和 20,020 と
  probe OUT 行から機械検証)。残り 20 分岐 (boundD3 計 16,374) は旧 bound を保持。
- λ は類ごとに異なるため、判定セット内の類も cap 超過で unresolved になり得る。
  unresolved 類は旧 bound を保持 (本 run は unres=0 で該当なし)。

**次回の候補 (lams 確定・コスト中位)**: neg(286117,199172) (λ=11.5M,
boundD3=114, est. ~4 分), pos(67405,17077) (λ=5.6M, boundD3=272, ~6 分),
neg(142297,72164) (λ=8.2M, boundD3=372, ~11 分), pos(43165,397)
(λ=4.7M, boundD3=720, ~13 分), neg(54793,38132) (λ=4.0M, boundD3=858,
~13 分)。pos(8875105,825266) は boundD3=24 だが first-live λ>60M で
cap 12M では全類 unresolved の見込み。

## bound-targeted 判定 (mode oosb) の正当性

Theorem B (K2035: realized ⟺ live ∧ principal) により、neither-orbit 上界の
縮小には live ∧ hardFpp 類 (boundD3 の計数対象) の principal 判定だけで十分:
principal ⟹ 実現 neither 類 (exact)、非 principal ⟹ 非実現 (上界から除去)。
hardFpp ⟹ census 類別は常に 'neither' (e13CensusCat: MIXED ∧ sidePC ∧
sideMC ∧ hardFpp) なので、census main/flip/both（非 hardFpp の live 類）を
判定しなくても exact neither 計数は完全である。census main/flip/both の
out-of-scope 完全化は mode oos1 (全 live 類) による将来課題。

## 入力 (sha256 ピン・S0/S7pre で照合、e13 と同一 9 ファイル)

| ファイル | sha256 |
|---|---|
| branches_110.txt | e9935149076205fe3ac390981f2d36e322cb132bd823133522a23b19808dcbc6 |
| e10.log | b464a9b955c6d8016d7ea5456252e8be9e9a3249c3f7da7aefab0e76cc2ea2f8 |
| e3_analysis.log | 92a3d66cff630ea29703a6aafc49eb0e95a1eb05fb8000929dcc3937a2a3b430 |
| e3_search-1.log | f5eaff9fb9457459f659af4f91757c5e499e13010487f503c9d3eed0b9894ddf |
| e3_search-2.log | e6f1c4bbc8652f2ab1ce71e20c7fabe4321e847d4c2fb57c74232c94b3682af4 |
| e3_search-3.log | e92bbba886726a1242a1fa193663844205c2b719ca81e31d623645d24f2362ec |
| e3_search-4.log | afe250a64a5e3104bd3862a373daf381b566dd8a2e51948ab9319ffcdf8a04ae |
| e3_search-5.log | d10a098ee772c40d60bed7ff2bc485fb2279be0c4d1218b27400721eac68097e |
| e12.log | f13a903ad1a6680bfc3f244f585bcc673115e76cad4818ed27758975d955b37d |

## 実行

```sh
node scripts/e15_bigint_cf.js <input_dir> <mode>
```

- `full` (既定): S15a + S15b + S15c (bound-targeted 判定セット) + S15d
- `oosb` (出版 run): S15c + S15d のみ
- `cal`: S15a + S15b のみ
- `oos1`: 判定セットの全 live 類（census 完全天・将来用）
- `oos`: 全 38 分岐・全 live 類（探索用・長時間）
- `lams` / `probe`: λ 実測 (ms 時間を含むため非決定的・環境データとして開示)
- `constr`: 判定セットの neither 類に構成的点 (wantFarPrim 再判定込み・将来用)

出版 run: `output/run1/e15-oosb.log` と `output/run2/e15-oosb.log` が
mode `oosb` の 2 走 byte-identical、`output/cal/run1-e15-cal.log` と
`run2-e15-cal.log` が mode `cal` の 2 走 byte-identical。
`full` = `cal` + `oosb` の逐次実行に等しいため、両 byte-pair の連結として
full run の再現性が担保される。

provenance: `scripts/make_e15.py` が pinned e13 スクリプト
(sha256 470589f0a05874f4fac641e8e8ebc0e0b113f7f2f203392133a3d4e1d2a9da50)
から行 1-682 (e11 core) と行 684-1064 (e13 pre + CF 機関) を抽出し、
`scripts/e15_block.js` と連結して `e15_bigint_cf.js` を再生成する
(生成物は出版版と byte-identical、sha256 で検証)。

実行環境の開示: サンドボックス (cgroup 1 core) で実行。oosb 1 走 ~9 分。
probe/lams の ms 値は環境データ (非決定的)。oosb/cal の stdout は決定的で
byte-pair が成立する。

## 検証の限界・免責

- 本 kit は repo checkout 上ではなくサンドボックスで実行したため、
  check.py / build.py は未実行 (慣例開示)。
- K 番号: 本 kit の知識項目は **K2040** (仮番号 K2039 から再採番 — 並走セッションが先に K2039-e15-outofscope-judgment (共有周期代数機・wave-1 13分岐) を出版したため・AGENTS 規約。6分岐で両独立機の exact neither 計数が完全一致)。
- 判定セット 18 分岐の結果は**類レベル**の実現判定 (K1975 系T5 により軌道レベルと
  読める)。それ以上の全称主張はしない。
- 未判定 20 分岐 (コスト中位〜大) は boundD3 のまま。
- neither と判定された類の明示座標構成は mode `constr` で別途実行
  (本 run1/run2 には含まない)。
- 11×11 空盤は UNKNOWN・verdicts 不消費。WIN/LOSS 判定は chain owner 専限。
