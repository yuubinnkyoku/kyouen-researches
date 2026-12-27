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

## Addendum (同日続編・同セッション): PM-EXACT-IF-1 崩壊 (前半)・K3520

### 経緯

1. **c_s 恒等式の調査**: 次レーン標的 PM-EXACT-IF-1 の攻略入力として
   c_s(u) = v(s-1,s,u) (merge行の値) と PM(s-1,u) の関係を手計算したところ
   「全点一致」に見えたが、機械照合が **u=s (s奇) の1点例外** (c_s=0, PM=2) を検出。
   手計算の閉形式一致主張は機械照合まで信用しない教訓の再確認。
   例外は定理Uの窓 (u<=s-1) の外で K3519 本体に影響なし。
2. **HAS-1 還元の発見**: has-1 X の rho = H(·;X;s-1) の子は
   A子 = IH (PM-EXACT-IF-1 at s-1) による PM 値・B子 = merge 行値 c_s (MERGE-GENERAL
   proved)・C子 = 1⊕sigma (行s-2) で、C-PM 恒等式により mex が2項に崩壊。
   全1族は A子がなく無条件 (sigma(s)=2 は K3509 CF)。1-free 族は A子の far-2 により
   同式が破れる (特異性を fail-closed 電池で確認)。
3. **FAR-EQUIV の発見**: 定理R (前提 merge at s-1 は K3519 で無条件化済み) を z=s で
   使うと行 s = PM 全域が rho の遠方回避条件 (s偶: u>=s+1 で≠1・s奇: u>=s で≠0)
   と同値になることを場合分けで発見。近傍側は定理Uで常に成立。
4. **ODD-EXACT**: s奇では B子 c_s(u-1)=0 (u-1>=s-1・例外点込み) により遠方回避が
   **自動**。PM-EXACT-IF-1 の奇数和半分が全称証明された。例外点 c_s(s)=0 が
   u=s+1 で 0 を供給する要である (c_s が PM どおり 2 なら sigma(s)≠1 のとき
   mex が 0 になり得る)。手計算の「誤り」を機械が訂正し、訂正後の真実がより
   強い定理の部品になった好例。
5. **EVEN-EXACT**: s偶では u>=s+1 で A/B子が全て 1 に崩壊 (A子 = 定理OE による
   PM(s-1,u-1)=1・B子 = c_s=1) し、rho(u)=mex{1,1⊕sigma(u-1)}。遠方条件は
   sigma(v)≠1 (v>=s) に帰着し、v=s は window edge (A子=1)・v>=s+1 は
   X\{1} への定理OE 適用 (B子=1) で閉じる。1 を 2 個以上持つ族が全称証明された。
6. **残るケースの正確な局所化**: s偶・1ちょうど1個・|X|>=3 のみ未解決
   (2トークンは K3512 で proved)。sigma(v)≠1 (v>=s+1) の子は
   A子 = has-1 奇数和族の rho 行の遠方・B子 = 1-free 奇数和族の pre-merge 行の遠方
   (定理F で {1,2})・C子 = 行 s-3 (K3515/K3516 領域) で、K3513-K3516 の band 構造との
   統合が次レーンの標的。

### 検証結果 (addendum分・全PASS)

- U8 C-PM: 6,726点。U9 HR: s=3..18 全 has-1 族 84,369点。U9b 全1族無条件: 3,431点。
  U9c 1-free 特異性: 89違反 (>0 要求)。U10 ODD-EXACT 完全 (s奇3..19): 35,686点。
  U11 EVEN-EXACT 完全 (s偶4..18・1>=2個): 19,987点。U12 残りケース (経験的):
  5,345+4,173点。U13 far 回避: 35,165点。U14 偶数一様式: 10,199点。
  U15 子値部品: 44,616点。TAMPL T6/T7 (far 回避偶奇反転): 2,406/1,665違反検知。
- 独立Python (A1-A4: C-PM・ODD-EXACT・EVEN-EXACT・far回避): 24,213点 bad 0。
- 決定性: audit.json 2回実行 byte-identical
  (sha256 7d47ba49b213f09f4009568b4c382b2e9c2cd461ff2096bb831e2e6674700a2e)。
- 実行時間: verify.js 約12秒 (addendum込み・node v22)。

### 出版 (addendum・1コミット)

- research/experiments/universal-rows-0645z-20261227/: report.md §8 追記・
  verify.js U8-U15+T6/T7 拡張・xcheck.py A1-A4 拡張・output/audit.json・
  output/xcheck.txt 更新・MANIFEST-sha256 再生成
  (engine.js/vtoken.js/cf.js は不変・sha256 照合済み)。
- research/knowledge/items/K3520-pm-exact-odd-and-two-ones.md (status: proved)。
- K3510: 昇格節に追記 (PM-EXACT-IF-1 の s奇・s偶1>=2個 が proved に)。
- K3511: relations に K3520 追記・限界節に追記 (m=1 スライスの進捗)。
- K3519: relations に K3520 追記 (続編)。

### 教訓 (addendum)

- (e) **恒等式主張は例外点まで機械で掃く**: 「c_s = PM(s-1,·)」は 6,726 点中
  1 点だけ違った。1点例外が後の ODD-EXACT の証明の要になったように、例外の
  正確な位置と値は本質的情報。
- (f) **還元の向きを逆にすると自動性が見える**: 「行 s = PM を示す」から
  「行 s = PM ⟺ rho の遠方回避」に変えると、s奇では B子の構造だけで回避が
  自動になる。同値形で書いて初めて証明負担が消える箇所が見える。
- (g) **定理の適用先を子に下ろす**: 定理OE を「族 X の行」でなく
  「A子 X_{x-1} の pre-merge 行」「sigma の B子 X\{1} の pre-merge 行」に適用する
  ことで EVEN-EXACT が閉じた。証明済み定理の適用単位をファイバー分解で細かくする。

### 次回レジューム (更新)

1. **残るケース**: s偶・1ちょうど1個・|X|>=3 の sigma(v)≠1 (v>=s+1)。
   入力: K3515 (行 s-3 偏差構造: 連続奇数Rブロック・端 R=2s-3)・K3516 (band-edge
   START 規則: start=s+1+(s%2) 等)・K3513 (1-free band・2トークンbody支配)・
   定理F (B子∈{1,2})。C子 = 1⊕H(v-1;X;s-3) が K3515 の偏差ブロックとどう噛み合うか。
2. 一般族 (min>=2) の far-2 個数規則 K=floor((min+s%2-1)/2) は K3520 後も未解決
   (PM-COLLAPSE 予想条件付き・K3512 線)。
3. K番号は K3521 以降 (push直前に最新mainで再確認)。
4. 11×11 空盤 UNKNOWN 不変・verdicts不消費・全row adoption-pending scratch・
   WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行 (慣例開示)・
   PC到達不可 (scheduled task)。
