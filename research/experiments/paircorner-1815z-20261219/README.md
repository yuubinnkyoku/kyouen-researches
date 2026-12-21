# paircorner-1815z-20261219 — pair-corner 等号分類と winner-is-TT への還元

fast lane s11、2026-12-19 18:15Z セッション。
claim: `research/claims/2026-12-19-1815z-paircorner-claim.md`
K item: `research/knowledge/items/K2677-paircorner-equality-classification.md`

## 何をしたか

k-ladder integer-failure スレッドの最大未解決「非 TT failure の不可能性
(D 側窓理論)」(K2673/K2674 が open と明記) に理論的に取り組み、

1. **補題 PC (pair-corner lemma)**: 任意有限点集合の等号
   W(S) = D(S) を「u/v 両極値を同時達成する軸平行コーナーペア」で
   完全特徴づけ (K2669 が残した「値 2x 以外のタイの全称否定」ギャップを
   任意部分集合レベルで解消)。
2. **定理 EQ**: モデルの等号部分集合の完全分類 (H 型 = K2669 TT 構造の
   一般化 + rung-0 なし組成 / V 型 = 垂直ペア + 2 partner rung、
   partner ⟺ |x_c| ≥ max(|x_R|, |H_R|))。
3. **命題 T2V**: K2669 の (T2) は恒真 (タイ条件は (T1) のみ)。
4. **定理 RED**: failure の D-winner が H 型なら W = D = minTT かつ
   TT クラスターが W/D 同時勝者。**winner-is-TT 予想は「V 型 failure
   の不在」に完全還元**。k = 2 では V 型不可能のため無条件成立。
5. **開放問題の鋭形化 V-EXCL**: 「垂直値 2|H_R| は D を達成しない」
   という有限明示命題に帰着。V-EXCL が証明されれば winner-is-TT 完結。

## 検証 (全数・厳密整数・決定性 2 回バイト一致)

| モード | 内容 | 結果 |
|---|---|---|
| lemma | 補題 PC: {0..5}² 全 5 点 376,992 件・{0..3}² サイズ 2..7 全 26,316 件・乱数 200,000 件・構成 40,000 件 | bad 0、W>D 違反 0 |
| model | 定理 EQ: 65 スポット全 5 点部分集合列挙、等号 5,862 件の分類 | H 3,062 / V 2,800、違反 0、存在予測不一致 0 |
| grid | (T2) 恒真・partner 特徴づけ・f/g 単調性・ties=(T1)・構成・k=2..24 × t=2..40 (897 スポット) | 全違反 0、46 failure で RED 違反 0 |
| failures | 518 census failure の再計算 + RED 証明書 + 垂直マージン | 518/518 tt_winner・RED 証明書 518/518・minV > W |
| anchors | 出版アンカー 7 件 + WD_core vs 全数列挙 6 件 | 7/7, 6/6 |

主な数値: 垂直 config 存在 572/897 grid スポットすべてで minV > D
(最接近 (23,28), (24,28): minV/D = 1.0005)。22 sparse failure では
minV/W ∈ [1.61, 16.7]。

## ファイル

- `scripts/paircorner_verify.py` — 検証器 (モデル機械語は K2672 kit から
  verbatim、新規部分は pair-corner 機構と分類)
- `outputs/{lemma,model,grid,failures,anchors}.json` — 証明書
- `proof.md` — 手証明全文 ([PROVED]/[COMPUTED]/[OBSERVED] ラベル)
- `MANIFEST-sha256.txt` — SHA-256

## 再現

```
python3 scripts/paircorner_verify.py {lemma|model|grid|failures|anchors}
```

所要: lemma ~5s、model ~2s、grid ~13s、failures ~0.4s、anchors ~1s
(単一 Python プロセス、外部依存なし)。

## 制約 (慣例開示)

repo checkout なし (check.py/build.py 未実施)。PC 到達不可
(scheduled task)。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
V-EXCL は open のまま主張しない (§9 は予想 + 機械データ)。
