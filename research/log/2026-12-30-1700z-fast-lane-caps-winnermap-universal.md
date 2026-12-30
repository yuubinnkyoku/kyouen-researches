# 2026-12-30 17:00Z 高速レーン: K8149 衝突解消 (改番 K8161) + below-Φ(3) 勝者マップの全 q 拡張 (K8162) + K8159 README コリジェンダム

## セッション経緯

前セッション (1600z・K8160) の残課題から着手:
(1) K8149 番号二重使用の監査完結 (K8154 セッションが 1230z ログで
記録のみ行い修正を次回実行に委ねていたもの)、
(2) K8160 not_claimed「j ≥ 69 の行ごとの engine convention 適用確認
(G5 相当)」をまとめた全 q engine 級 winner map キット。

## 成果 1: K8149 id 二重使用の解消 (commit 9c0b2bc6 + 削除コミット)

- 監査: carrier-joker (11:35:57Z・50114202・先出版・K8150 から relations
  参照済み) と 1415z レーンの caps-root-structure2 (12:27:36Z・c0eca789・
  後出版) が同一 id。全参照 9 ファイルを分析し、後出版側の改番が規約運用
  (K8059/K8060・K8154・K8156 と同じ) と判断。
- 実行: K8161-caps-root-structure2.md 新設 (id・見出し変更 + 改番記録・
  数学的內容無変更) → 旧 K8149-caps-root-structure2.md 削除 →
  caps-offset-universal README のスコープ注記を K8161 表記に更新。
- 監査ログ: 2026-12-30-1630z-fast-lane-k8149-collision-audit.md。
  fetch-back 検証済み (K8161 存在・旧 caps 削除・carrier は K8149 保持)。
- 今後 K8149 は carrier-joker-profile-products を指す。

## 成果 2: K8162 (caps-winnermap-universal-20261230) — 勝者マップ全 q 拡張

**主定理 UWM**: すべての j ≥ 2 で block j = [q\*_{j−1}, q\*_j) の
below-Φ(3) 勝者は B(2,2) (左半分 [q\*_{j−1}, cross(j+2)))・
B(j+2,1) (右半分 [cross(j+2), q\*_j))。**全 q で陽公式決定**
(K8159 の q ≤ 4.1e22 上限を撤廃)。

- 組立は既出版全称定理のみ: G1b (K8145) + K8160 定理1/4 +
  K8062 engine 規約 + K8069 BT 組立 + **block 内含有の新規初等全称証明**
  (cross(j+2) − q\*_{j−1} = 2^{j−1}(2j+1) + D_j・D_j ≥ ⌊(j−1)/2⌋ by
  床の劣加法性・差 ≥ 10)。
- ゲート WM1–WM8 ALL PASS (分割 3 実行・合計 ~8 分):
  WM2 engine 恒等標本 **jk=71..500** (6880 checks・出版 engine 帯 jk ≤ 70
  を超える行の engine 結合)・WM3 決定整数符号 jk=71..500 (K8160 CF2 の
  新帯再実行・K8160 出版 json と 430 行×4 値完全一致)・WM5 **block 2..8
  全 q 4868 点の直接 engine 勝者走査** (違反 0) + block 9..12 端点・
  WM6 決定整数 engine 二分法 jk=4..14 (K8160 CF7/CF9 の 4..10 を延伸)・
  WM7 出版回帰・WM8 オフセット恒等式閉形式版 jk=4..502。

## 成果 3: K8159 README 勝者割当コリジェンダム (本コミットで修正済み)

WM5 の直接 engine 走査を設計中に発見: K8159 キット README の系段落は
「ladder 側 B(j+2,1) が [q\*_{j−1}, cross(j+2)) に・主対角 B(2,2) が
[cross(j+2), q\*_j) に勝つ」と記載しており**左右が入れ替わっていた**。
正しい割当 (B(2,2) 左・B(j+2,1) 右) は:

- Δ 二分法の符号 (Δ = S(jk,1) − S(2,2) ≥ 2 ⟺ ladder が勝つ・q ≥ cross)
- K8151 item 本文の正しい記述
- K8069 BT 組立
- 直接 engine 計算 (block 2..5 全 q・後に WM5 で block 2..8 全 q 4868 点)

と一致。K8159 item のスコープ主張・全ゲート結果には影響なし
(G7 は「cross が block 内に厳密に含まれる」のみを検査)。
README は本コミットで修正 (自レーンのキット・K8155 δ/ε と異なり
item でなく README の散文かつ左右の実体が逆なので直接修正を選択)。

## 技術 lesson

- (a) WM6 の初回実装で二分法の下側判定を `>= need` と書いて全行誤検出
  (下側は上界判定 `<= −1`/`<= −2`)。値自体は正しく全て −10^13 以下の
  負だったため検出容易だった。**fail-closed が機能した例**。
- (b) Python 3.11+ の int→str 変換は 4300 桁上限 — 巨大整数を print しない
  (検証器はフラグのみ出力)。
- (c) オフセット恒等式の添字規約: tc(jk) = t\*(jk) − 2^{jk−1} (同一 jk の
  num/cross 決定整数の差・K8160 系2)。README の「t\*_{jk−2}」は j-index
  (t\*_{j=jk−2} = q\*_{jk−2} − 1 = t\*(jk)) 記法で同一の量。
- (d) K8149 改番に github_app.delete_file を初使用 (branch・message・path
  指定・単独コミット)。code search の結果フィールドは `items`。

## エピステミック状態 (不変)

11×11 空盤 **UNKNOWN**。verdicts 不消費・全行 adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
(PC 到達不可・scheduled task・標準開示は kit README に記載)。

## 次回候補

1. d=1 チェーンの m ≥ 3 勝者判定 (K8092 の次課題)。
2. w=4 閉形式アナログの有無 (K8066 ラダー不在との関係)。
3. Lemma V の jk=39,40 拡張・反転区間根数 1 の全称化 (K8161 として継続)。
4. check.py 実行時の ID 重複 0 確認 (K8149 解消後)。
