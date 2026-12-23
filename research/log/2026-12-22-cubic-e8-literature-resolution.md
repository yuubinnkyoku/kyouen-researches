# 2026-12-22 W(E8) rationality の文献による決着 (新ゴール round 71)

前ラウンド: `research/log/2026-12-22-cubic-gcd-signature-statistics.md` (K3018)。

## やったこと

- Web (MathOverflow) を調査:
  - MO 134581 (「Groups in which all characters are rational」): Serre 基準 (χ(g)∈Q ∀χ ⇔
    g~g^m for gcd(m,|g|)=1; Elkies 回答) と **Steven Sam の回答「All Weyl groups have this property」**。
  - MO 460515: Geoff Robinson のコメント (all Weyl groups rational; MO 134581 参照)、
    Humphreys, Reflection groups and Coxeter groups §8.10 に言及。
  → **(結晶的) Weyl 群はすべて rational → W(E8) は rational**。
- **`e8_literature_resolution.py`** (新規): 文献定理と我々の計算の整合を検査:
  - 結晶的 10 件 (S2..S6, W(B2..4), W(D4), W(B5..6), W(D5..6), W(B7), W(D7), F4, E6, E7) 全て rational。
  - 非結晶的 3 件 (W(H3), W(H4), D5=W(I2(5))) 全て非 rational。
  - output/e8_literature_resolution.json (checks 4 all True; 出典 URL 記録)。
- H3 非 rational の再確認: A5 の 5-サイクル c と c² が A5 で非共役 → A5×C2 も非 rational。
- **K3019** 追加 (kind verification, status verified)。K3008/K3012/K3014 に追記。

## 結果

- W(E8) は文献定理で rational (全数計算は不可; 2 次情報依存・原典未確認と明記)。
- 結晶的 Weyl 群の rationality は全て確定; 非結晶的 H2,H3,H4 は非 rational。
- 残る未解決: 他 35 クラスの Aut, bounds 改善, twist/descent。

## 検証

- ゲート E8LIT/* 2、テスト E8LiteratureTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `e8_literature_resolution.py`, `output/e8_literature_resolution.json`, `output/e8_literature_resolution.log`
- 更新: `run.py`, `test_sixer.py`, K3008, K3012, K3014
- 知識: `K3019`
