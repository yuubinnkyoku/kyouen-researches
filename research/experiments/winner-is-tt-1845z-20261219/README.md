# winner-is-tt-1845z-20261219 — winner-is-TT 無条件証明 (V-EXCL 完全解決)

fast lane s11、2026-12-19 18:45Z セッション。
claim: `research/claims/2026-12-19-1845z-winner-is-tt-claim.md`
K item: `research/knowledge/items/K2678-winner-is-tt-unconditional.md`

## 何をしたか

K2677 が open として残した V-EXCL（垂直型 failure の不在＝winner-is-TT
の最後のギャップ）を解決し、**winner-is-TT を有理 t > 1 の全 k-ladder
で無条件証明**した。手証明 (proof.md) + 全数厳密整数機械検証:

1. **補題 SPEC**: ψ_r = ε_r − π/4 スペクトルの閉形式
   (f = M√2 sinψ、g = M√2 cosψ、X = M sin(ψ+π/4)、h = M cos(ψ+π/4))。
   正 rung ⟺ 2X² > M² (境界は φ/π 無理性で排除)、X 順序 = ψ 順序、
   f 全 rung 狭義増加、g/h の単調性、正負 rung の M/√2 分離。
2. **命題 HPR/VPR**: H-config・V-config rung 集合の閉形式予測
   (定義と機械全一致)。
3. **補題 TOP3 (P ≥ 3)**: minV = 2h_{p₃} で、上位 3 正 rung からの
   5 点構成が D(T) = max(g₃−f₂, g₂−f₃) < 2h₃ を達成 → minV > D。
   不等式は「X₃+h₂ < X₂+h₃」「g₂ < g₃」の 2 行。
4. **補題 2P (P=2, N≥2)**: minTT_H = 2X_{n₂}、正 rung は V-config 不可、
   minV = 2h_{n*} > minTT_H (ψ_{n*}+ψ_{n₂} < 0、両負) ≥ D。
5. **補題 K3V (k=3)**: P ≤ 2 常時。V-config 存在 ⟺ t ∈ (1+√2, 2+√3)
   (⟺ φ ∈ (π/12, π/8))、そこでは neg={1}, pos={2,3} で H-config 空 (V-only)。
6. **構成 VXC (V-only 領域)**: 5 点構成 T₂ が D(T₂) = max(g_n−f₂, g₂−f_n)
   < 2h_n = minV を達成 → minV > D。**系 VFR**: V-only 領域は failure-free。
7. **定理 V-EXCL**: 場合分け (P≥3 / P2N≥2 / P2N1→k3 / k2 / P≤1) で
   全スポット minV > D。K2677 開放問題を解決。
8. **定理 WTT**: failure → D-winner は等号部分集合 (PC1) → V 型は
   V-EXCL で矛盾 → H 型 → 定理 RED → W = D = minTT・TT クラスターが
   W/D 同時勝者。**winner-is-TT 無条件証明**。
   K2673/K2674 open の「非 TT failure の不可能性 (D 側窓理論)」完結。
9. **補題 C3X**: β = √(1+2√3/3) < 3/2 < 1+√2 で C3 failure 窓 (α, β) と
   V-only 領域 (1+√2, 2+√3) は交差しない (k=3 の H 型性の独立確認)。

## 検証 (全数・厳密整数 BigInt・決定性 2 回バイト一致)

| モード | 内容 | 結果 |
|---|---|---|
| crosscheck | WD_core vs 全 C(n,5) 列挙 45 ペア・Pythagoras/H₀=M 429 スポット | all_ok、不一致 0 |
| anchors | 出版アンカー 8 件 (1815z 7 件 + claim アンカー (3,10/7)=4255440) | 8/8 |
| grid | k=2..24 × t=2..40 (897 スポット): SPEC/HPR/VPR/TOP3/2P/K3V/VXC 全構造チェック | all_ok、46 failure で tt_winner・RED 証明書、572 vcfg スポットすべて minV > D |
| vonly | k=3 Farey B≤40, 1<t<10 (4409 点): region 述語両方向・V-only 構造・VFR・P≤2 | all_ok、region 645 点すべて V-only・minV>D・failure 0、領域外 3764 点 vcfg 0 |
| failures | 518 census failure (k=2 t=5..500 の 496 + sparse 22) の再計算 + RED 証明書 + 構造分類 | all_ok、518/518 tt_winner・RED、k2 family は vcfg 0、sparse 22 はすべて P3 |

主な数値: minV/D 最接近は (23,28), (24,28) の 1.00046 (両方 P3 ケース、
TOP3 のマージンが最も薄い帯)。1815z 出版値 (46 failure・572 vcfg スポット・
最接近 1.0005・518 RED 証明書) と完全一致。

## ファイル

- `scripts/wtt_verify.js` — 検証器 (モデル機械語は 1815z kit
  paircorner_verify.py から verbatim 論理翻訳、crosscheck で全 C(n,5)
  列挙と再照合)
- `outputs/{crosscheck,anchors,grid,vonly,failures}.json` — 証明書
- `proof.md` — 手証明全文 ([PROVED]/[COMPUTED]/[OBSERVED] ラベル)
- `MANIFEST-sha256.txt` — SHA-256

## 再現

```
node scripts/wtt_verify.js {crosscheck|grid|vonly|failures|anchors}
# grid は引数で範囲指定可: node scripts/wtt_verify.js grid 2 24
```

所要: crosscheck ~1s、anchors ~1s、grid ~2s、vonly ~1s、failures ~0.3s
(単一 Node プロセス、外部依存なし、全演算 BigInt)。

## 制約 (慣例開示)

repo checkout なし (check.py/build.py 未実施)。PC 到達不可
(scheduled task)。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
grid モードは sandbox JS 実行 (run() 直接呼び出し) と native Node CLI
のクロス環境バイト一致 (djb2 = 2002840690) を確認済み。
JS 翻訳時に 2 件のバグ (三項演算子分岐逆転・structure_spans 返り値
アリティ) を発見・修正したが、出版済み Python 正本 (1815z kit) は無傷。
