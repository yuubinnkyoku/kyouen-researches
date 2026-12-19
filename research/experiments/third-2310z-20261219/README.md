# third-2310z: X 族 (第三値達成族) + 定理 XV + NOCOLLIDE + 系 THIRD

K2686 (2200z) §残課題「第三値候補族の特定 + box_q0 > third の全称証明」を解決。
q0 族の順位構造を偶数 s≥6 全域で完成させた。

## 成果

- **X 族の特定**: 第三値を達成する 5 点集合族
  {r(k−3)a, r(k−2)a, r(k−1)a, r(k−1)b, rk b} + Klein 軌道 (4 集合)。
  k≥4 (s≥6) で常に有効。box 値の閉形式:
  ep>0: X = F4 = 4AB·N·[Re+Im]((A+Bi)^(s−2)) (X 族 = F4 族)、
  ep<0: X = 2N·(A²+2AB−B²)·Re((A+Bi)^(s−2)) = minV·g(2φ)
  (整数恒等式 X·N = minV·(A²+2AB−B²))。
  sweep 9154 spot で 4 集合の box5 が X 整数形に BigInt 完全一致 (pin)。
- **Lemma X1 [PROVED]**: X 族の v-span = X (max = cos e+sin e、
  min = cos(e+4φ)−sin(e+4φ)、積和公式で 2sin(e+2φ)g(2φ) に崩壊)、
  u-span = w ≤ √2−(cos e−sin e) < 0.545。
- **定理 XV [PROVED]**: box_q0 > X かつ box_q0 > wM、よって
  box_q0 > box(X 族) = max(w,X)·M (両分岐・認証定数つき)。
  ep>0 は X = F4 に帰着 (F4RANK)。ep<0 s=6 は
  D/M > (√3−1)/2 − ((1+√3)/2)(2sin(5π/26)−1) > 0.178 > 0、
  s≥8 は D/M > cos(π/8)−sin(π/8) > 0.54。
- **定理 NOCOLLIDE [PROVED, 無条件]**: ep>0 で minV ≠ F4。
  F_s(A,B) := Re(z^{s−2})C1 − Im(z^{s−2})D1
  (C1 = Re(z⁴)+2ABN, D1 = Im(z⁴)−2ABN) とすると minV−F4 = −2F_s が
  恒等式で成立し、f_s(t) = F_s(1,t) ∈ Z[t] は c₀ = 1・首項 ±1 なので
  有理根は ±1 のみ ⟹ 0 < B < A では F_s ≠ 0。
  s ≡ 2 (mod 4) では境界 A = B で実際に衝突 (f_s(1) = 4Im((1+i)^{s−2}) = 0、
  例 (1,1) s=6 で minV = F4 = −32) で、mod-p 証明書が原理的に不可能な
  正体。NOCOLLIDE により証明書は不要になり K2686 の開いた条件が閉じた。
- **系 THIRD [PROVED, 無条件]**: q0 族は偶数 s≥6 全有理 spot で第三値に
  ならない (rank ≥ 4)。ep<0 は D < minV < V_X < box_q0、
  ep>0 は D < min{minV,F4} < max < box_q0 かつ minV ≠ F4。
  RANK + F4RANK と合わせ **q0 族は勝者・第二値・第三値いずれでもない**
  ことが s≥6 全域で [PROVED]。
- **第三値法則 [COMPUTED]**: third = ep>0 ? max{minV,F4} : min{F4,X} が
  794 spot 完全列挙 (s=6,8,10,12) で成立。third = X のとき達成集合は
  X 族 4 集合と厳密一致。

## ファイル

- `proof.md` — 証明 (§2 Lemma X1・§4 定理 XV・§5 NOCOLLIDE・§6 系 THIRD・§7 認証定数)
- `scripts/model.js` — 盤面モデル (2150z kit verbatim)
- `scripts/thirdrank.js` — sweep / enum / enummerge / factor / certify / collide / nocollide の 7 モード
- `outputs/*.json`, `outputs/third-enum.jsonl` — 検証出力 (決定性 2 回バイト一致)

## 実行方法

```bash
node scripts/thirdrank.js sweep         # B<=60 A<=1200 gcd=1 偶数 s 6..30 (9154 spot)
node scripts/thirdrank.js factor        # Lemma X1・XV 恒等式の float grid 624 点
node scripts/thirdrank.js certify       # 認証定数 17 項目の厳密有理数検証
node scripts/thirdrank.js enum 6 1 40   # s=6 完全列挙 (他: 8 1 40 / 10 1 25 / 12 1 12)
node scripts/thirdrank.js enummerge     # third-enum.jsonl -> third-enum.json
node scripts/thirdrank.js collide       # F_s 恒等式・衝突ハント・mod-p 証明書
node scripts/thirdrank.js nocollide     # NOCOLLIDE の全代数ステップ (s 6..300)
```

依存: Node.js (BigInt 標準のみ)。

## 制約 (慣例開示)

repo checkout なし (check.py/build.py 未実施)、PC 到達不可、
11×11 空盤 UNKNOWN 不変、verdicts 不消費、手証明の形式検証未実施。
第三値法則は s ≤ 12 の有限列挙 [COMPUTED] (系 THIRD は法則に依存せず全称 [PROVED])。
