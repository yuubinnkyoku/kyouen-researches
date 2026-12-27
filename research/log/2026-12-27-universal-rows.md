# 2026-12-27 UNIVERSAL ROWS セッション (0645z fast lane)

## 選定

前セッション (0505z・K3511) のレジューム項目 (1)「L1(s) 制約の降下 → MERGE-GENERAL
全称証明」を標的に選定。最新 main 確認: 0445z lane が K3513 (ZSTAR)・K3514 (band-m1)・
K3515 (edge-m1)・K3516 (band-edge START RULE) を出版済み、w37 round25 が K3517/K3518
に再採番済み。次の空きK番号は K3519。K3511 キット (engine.js/vtoken.js/cf.js/
verify.js) を GitHub から取得し MANIFEST-sha256 で全照合 (865b2f71/0be18a3d/cc006de0)。

## 経緯

1. **構造の発見**: 降下プログラムの一般形導出前に、まず row s-1 (rho)・row s-2 (sigma)
   を s=8..12 の全マルチセットで並べたところ、**全族で [0,s] が同一の普遍パターン
   (0,2,0,2,...,1)** であることを発見。sigma も [0,s-1] で同型。行 s-3 以下も
   [0,z+1] 窓で同型に見えた。
2. **補題ABの発見**: 子の値を手で追うと、A/B子が行・ファイバーを問わず常に
   2(u mod 2) を取ることが分かった。これで各 mex が {2(u mod 2), 1⊕w_{z-1}(u)} の
   2値に崩壍し、行 z が行 z-1 だけから普遍パターンを再生する。
3. **全ケース手証明**: A子 (z<=s-2: S(s-1)(c)・z=s-1: pre-merge PM-NEAR)・
   B子 (|X''|>=2: S(s-1)(c)/pre-merge/merge・|X''|=1: K0832 全レジーム) を
   すべての場合分けで検算し、2(u mod 2) を確認。mex の 3 分岐
   (t<=z 偶/奇・t=z+1) を計算して (P1)(P2) を導出。下底 z=0 は mex{0}=1 が自動。
4. **組み立て**: S(s) = {(c) UNIVERSAL ROWS・(n) PM-NEAR (定理N+L1)・
   (a) MERGE-GENERAL (定理G)} を s強帰納で同時確立。**K3511 が残ギャップと特定した
   L1(s) の全称証明が、予想された「レベルk制約ファミリーの一般形」を経由せず
   補題ABで直接閉じた**。MERGE-GENERAL (K3510 主予想) が全称で proved に。
5. **機関**: K3511 キットの engine.js/vtoken.js/cf.js をそのまま使用 (sha256 照合)。
   検証器 verify.js を作成し、U0-U7 + 改ざん電池 5 種 + 決定性チェックを構築。
   さらに独立 Python 実装 (別コード経路) で定義直計算の交差検証。

## 検証結果 (全PASS)

- U1 (UNIVERSAL ROWS 完全): s=3..18 全1,576族 225,011点 + s=19,20 スポット 2,822点
  bad 0。U2 (補題AB・全A/B子の実際の値): 35,507点 bad 0。U2b (記号成分 s<=40):
  13,110点。U3 (mex-step): 14,360点。U4 (L1): 24,891点。U5 (PM-NEAR): 26,468+166点。
  U6 (merge行 s=19,20・旧scope外): 1,140点。U7 (全1族CF交差): 1,743点。
- 独立Python実装: 18,459点 bad 0。
- 改ざん電池 5/5 検知。決定性: audit.json 2回実行 byte-identical
  (sha256 d8959c1f3c462db8bff4fe97455a600ebd9245c44ceef1295a1fc7edb710d880)。
- 実行時間: verify.js 約1.7秒 (node v22)。

## 出版

1コミットで main に直接反映 (branch/PR なし・repo方針どおり):
- research/experiments/universal-rows-0645z-20261227/ (verify.js・report.md・
  xcheck.py・engine.js・vtoken.js・cf.js・MANIFEST-sha256・output/audit.json・
  output/xcheck.txt)
- research/knowledge/items/K3519-universal-rows.md (status: proved)
- K3510-general-multiset-merge.md: status conjectured → proved 昇格
  (MERGE-GENERAL 部分。PM-EXACT-IF-1・far-2 は予想のまま)
- K3511-premerge-complete-reduction.md: 関係追記 (降下完了・残課題の明確化)
- 本ログ。

## 教訓

- (a) **一般形の導出前にデータを並べる**: 降下プログラムは「レベルk制約ファミリーの
  一般形」を探す方向で計画されていたが、実際に閉じたのは行のデータを全族で
  並べた瞬間に見えた普遍窓だった。制約族 (L1/L2/...) は普遍パターンの
  帰結として自動的に成立する。
- (b) **mex の 2 値崩壊が証明の本体**: A/B子の普遍値 (補題AB) がわかれば
  各 mex は高々 2 値で、行再帰が 1 変数の初期条件に落ちる。子の値そのものを
  まず確定するのが降下より強い戦略だった。
- (c) 手計算の mex 分岐は機械照合を通してから信用する (U3 電池)。
  今回は 3 分岐ですべて機関と一致。
- (d) 単一トークン B子 (X=(x,1)) の K0832 レジーム別確認が最もエラーしやすい
  部分だった (z'=x レジーム・高レジームの tail 偶奇)。U2b で s<=40 全点機械照合。

## 次回レジューム

1. **rho の遠方構造 (t>=s+1)**: PM-EXACT-IF-1・far-2 個数規則
   K=floor((min+s%2-1)/2) の全称証明が次の標的。定理F により
   h_s(R)=2 ⟺ rho(R-1)=(s-1)%2 に還元済み。K3512-K3516 の band-edge 構造
   (行 s-2・s-3・has-1) が直接入力になる。普遍窓 [0,z+1] の外の構造。
2. 行 s-1 の完全閉形式 (2形法則の遠方部分) が未解決のまま残る。
3. K番号は K3520 以降 (push直前に最新mainで再確認)。
4. 11×11 空盤 UNKNOWN 不変・verdicts不消費・全row adoption-pending scratch・
   WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行 (慣例開示)・
   PC到達不可 (scheduled task)。
