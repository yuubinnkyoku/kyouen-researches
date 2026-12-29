# 2026-12-29 高速レーン 0154z: K3687 (c=j) 第三者xcheck完了・三部作完結

cm3 (K3693, 0130z)・cm2 (K3689, 0136z)・cm1 (K3688, 0145z) xcheck に続き、
三部作 K3687/K3688/K3689 の最後の残り K3687 (c=j MASTER THEOREM,
1915zレーン) の第三者独立検証を完結した。**これで三部作すべての
第三者xcheckが揃った**。
kit: `research/experiments/master-theorem-xcheck-0154z-20261229/`。

## 結果 (すべて PASS)

- **X1**: 彼らのキット 7 ファイルを sha256 照合のうえ同梱
  (their-verbatim/)。2 プログラム再実行、出力 2 点すべて byte-exact
  (25,335 cells ALL PASS 再現)。
- **X2**: K3687 命題文から独立実装した分類器 (sandwich・例外ゼロ) vs
  生 engine、**281,202 セル BAD=0**。彼らの窓 (計 25,335 セル) を全次元で
  超える (b≤40, m≤60, j≤20, z≤110)。大 b 深部 b=15..40、大 j≤20、
  double-b 行 b≤40、b=1 ライダー (BMK K3684) m≤60、m=b=1 全1族行を
  直接確認。naive engine 差分 8,073 状態 DIFF=0。
- **X3**: 独立証明 (R 強帰納 + シグネチャクラス + 構的被覆)。
  オリジナル (b 帰納・BMK 基底・ケース表・Lemma Rm=b/Rj=0) とは異なる
  証明形状で同一分類を全称証明。**構造的発見**: engine の 1 除去は z を
  +1 するため、B 子は m=b=1 全1族行を含めすべて F グリッド内に戻り、
  グリッド外の子は b=1,j=0 の B 子 (= 単トークンスライス S0) のみ。
  この閉包観察により BMK 基底もケース表も不要になる。
  境界スライス S0(m,w) = sandwich(w; m, m mod 2) (スパイク w=m が動く
  形) を導出しクラス法で証明。シグネチャ空間 18,432 クラス
  (充足 3,944・非充足 14,488)、証人 61,530、窓飽和 335,688 ステップ、
  すべて BAD=0。**W2 の実現シグネチャ集合が充足可能集合と集合として
  完全一致** (sat_check.py、構成的被覆の完全性の独立確認)。
- 副産物: 全1族スライス A0 (1^k)@w on c=k−1, R=2k+w−1 は
  V = 0 (k=0) / k mod 2 (k≥1) で w に非依存 (probe のみ、証明不使用)。
- キットは自己完結: kit ディレクトリから x3/彼らの check を再実行し
  保存出力と byte-exact 一致、`sha256sum -c` 全 OK。

## 備考

- 並走レーンとの衝突なし (0143z レーンの K3741/K3742 corrigendum・
  K3743 ten-pile には非接触)。
- engine pin 447f639d 共通。K item は新設せず K3687 を参照。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・adoption-pending scratch・
  WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行 (PC 到達不可)。
