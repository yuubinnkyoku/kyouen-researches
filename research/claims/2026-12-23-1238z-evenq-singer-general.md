# Claim: 一般偶数q Coxeterトーラス不変 census の全称証明 (1238z, 2026-12-23, 高速レーン)

Status: CLOSED (K3050 として出版完了。キット:
research/experiments/evenq-singer-general-1238z-20261223/、log:
research/log/2026-12-23-evenq-singer-general-1238z.md)

K3049 (1212z) が q = 4, 8, 16 の完全列挙で決定し、scope に
「一般偶数 q への拡張は予想 (根拠 3 値、証明なし)」として
明示的に分離していた未解決事項に着手した。

## 項目

1. **一般偶数 q の σ 不変 m-ovoid/m-cover census の全称証明**
   [完了]: GF(q²) ノルム模型内で、自由性と鉛筆代表系
   (Tr_{E/GF(q)}(σ^{−k}) = 0 ⟹ σ^k = 1)、点軌道 = 楕円
   2 次曲面、P_0 = ovoid、κ 恒等式による 2-ovoid ペア和、
   Frobenius 対合 F の直線ペア化、t_i のアフィン/文字分解
   (Tr(zζ²) = Tr(z^{1/2}ζ) の崩壊が鍵)、衝突補題
   (w_{c_i} = w_{c_j} ⟺ j = ±i)、Gram 定理 ΣΣ^T = (q/2)I
   (|det Σ| = (q/2)^{q/4}) を経て、census が両側とも
   V 族のみ・個数 C(q/2, ⌊m/2⌋) と全偶数 q・全 m で決定。
2. **K1732 完成予想の偶数 q ケースの定理化** [完了]:
   系として全偶数 q で W(3,q) は全 m で m-cover を持ち
   (双対辞書で Q(4,q) は全 m で m-ovoid を持つ)。
   census 値は q = 32, 64, 128, 256 まで確定 (公刊 q ≤ 9 と
   K3049 の q ≤ 16 を超える)。
3. **機械検証の階層化** [完了]: stage1 (模型恒等式、q = 2..256)、
   stage2 (Gram・det・文字分解・z-補題、q = 2..256、q=256 では
   |det Σ| = 2⁴⁴⁸ が Bareiss 厳密値と一致)、
   stage3 (幾何要素レベル、q ≤ 16、q ≤ 8 は直線全列挙)、
   stage4 (census 表 q ≤ 256 と K3049 照合)。全 PASS。

## 結果 (CLOSED)

すべて完了。K3049 の公刊 census 値 (q = 4, 8, 16) と
stage3/stage4 が完全一致し、1212z が分離した予想が
定理として閉じた。検証の階層は K3050 evidence (1)-(10)
とキット README の表に明記。

## 並走

ktpi レーン (K3045-K3048)、n11 battery レーン (8910/9244/9303
closure)、丸レーン、lean cert に不接触。出版前に main を
再 fetch し (最新 36ccfd0e47、n11 battery のみで本領域への
触接なし)、K3050 の空番を search_code (K3050 の item 使用は
1212z log 内の言及のみ) + 直近 items commit 列 (最新 item
commit は K3049 の 9a69344f14) + 実パス不在プローブで確認。
