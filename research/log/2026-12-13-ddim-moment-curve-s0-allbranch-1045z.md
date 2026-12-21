# 2026-12-13 ddim-moment-curve-s0 allbranch 1045z（高速レーン）

0845z レーン（K2264/K2265 出版・amendment 2 まで）の継続セッション。
0915z レーン（mu4-xcheck / mu5-xcheck / mu6-determination / mu7-shallow の各キット）
が並走している時期に開始。開始時点の main は 2e2bceeb（11:05Z・六角形レーン）、
出版直前 HEAD は 041269ae（11:07:45Z・n11/六角形/放物線 n=34 の各レーンと並走・
race merge を含む）。branch/PR なし・main 直接反映。

## 目的の選定

0845z セッションログの残課題と K2265 promotion gap (a) から
「m≤3 分支・k=0/k=d 分支はモデルの範囲外（データのみ）」が最も情報価値が高いと判断:
- 一般分支（4 ≤ m ≤ d−1）は K2265 amendment 2 で被覆済み。
- m≤3・k=0・k=d は表はあるが予測構造がなく、全レジッド統一モデルの壁だった。
- 有限実験で止めず taxonomy（全称）まで持ち上げられそうな題材だった。

## 進行順

1. **依存の再取得**: 0845z 公開キットから s0_minnorm_theorem.py
   （candidate/norm_of/all_sets_norm_le/blocks_of）と mu4_hierarchy_check.py
   （exchanges_of/layers/mus_from_layers）を再取得・動作確認。
2. **μ表の独立再計算**: compute_mu_table.py で d=2..50 を新プロセスで再計算
   （part1..4 に分割・約18分）。既出版 mu67_spectrum.tsv との投影比較で
   2597/2597 レジッドバイト一致（output/projection_match.log）。
   これは K2265 の表の再現性確認（アルゴリズム同一だがセッション・プロセス独立）。
3. **単一交換の分類（定理T・taxonomy）**: window-minus-hole witness 上の
   単一 2-exchange を (A) 両側ギャップ型 inc=2p(2d−a−b+p)、(B) hole+右ギャップ型、
   (C) hole+左ギャップ型に完全分類（同側 2 点追加は和保存で不可能・穴は最大1点）。
   紙証明 + T1 機械交叉（d=2..12 全165レジッドで parametric Ê == brute-force
   full_E・ALL PASS）。K2264 の J/H/I/R 族と b-family・4d+2 は全て Ê に包含。
4. **m≤3 分支の隙間発見**: m1 分支の μ₆/μ₇（8d−2, 8d+2）、m2 の μ₅（4d+8）、
   m3 の μ₆/μ₇（4d+6, 4d+10）が単一交換で実現できないことを taxonomy で確認し、
   明示的 window-minus-holes 構成（multi-exchange・和保存で分支を強制）で
   F_U1/F_U2/F_V1/F_V2/F_V3 の 5 新族を発見。閉形式 inc は
   T2 で d=2..70 全レジッド機械検証（484 value-adds・errs=0）。
   小 d の sporadic 6 構成も明示列挙。
5. **全レジッドモデル T3**: μ₂..μ₇ = 6最小 distinct of Ê∪F が
   d=2..70 全 5037 レジッドで完全一致（fail=0・by-branch 辞書は空）。
   T5 鏡映不変性・T4 CAP 正当化（max μ₇ = 834 < 13d+40）も ALL PASS。
   μ表を d=70 まで拡張（part3/part4 で計算・mu_ext.tsv と d70 表の整合確認済み）。
6. **包含境界監査（新規の健全性検査）**: 拡張レンジ d=51..70 全 2440 レジッドで
   depth7 の層 P₇ に P₁..P₆ に現れない μ₇ 未満の値がないことを確認
   （violations=0・計約11分・チャンク分割実行）。
   K2258 depth6 厳密性の境界を拡張レンジで直接機械検証したもの。
   ※ chunk 65..70 は 290s タイムアウトで d=68 まで到達後 d=69..70 を再実行
   （インフラエラーで1 chunk 消滅した再実行もあり・全て冪等なので影響なし）。
7. **分支別閉形式抽出**: branch_formulas.py で k0/m1/m2/m3/kd 各分支の
   μ₂..μ₇ piecewise 線形閉形式を抽出（witness 差分つき・branch_formulas.tsv/.txt）。
   kd 分支 μ₆ の「mod 3 周期」に見えた観察は抽出の結果 6d−12 (d≥8) 安定形で解消。
   抽出器の piecewise() に末端重複バグ（最終 d が孤立片として二重計上）が
   あり修正後に全分支の閉形式を確定。
8. **系T-k0 の証明**: k=0 分支は (B)/(C) が空で単一交換 = (A) のみ。
   p₀ = max(a, b+1) スライス解析で、d ≥ 5 かつ inc ≤ 12d−6 の値がちょうど
   {4d, 8d−4, 8d, 8d+4, 12d−12, 12d−6} となることを証明
   （p₀ ≥ 4 の下界は p₀ ≤ d では端点評価 16d−24、p₀ ≥ d+1 では y−x=1 強制で
   2(d+1)(d+2)。中間の 2p₀(2d+1−p₀) ≥ 8(2d−3) という不小的な不等式は
   大 p₀ で偽になるため、このケース分割が必要）。
   これで k=0 分支の安定形は値側・被覆側（単一交換に限る）とも全称。

## 出版

- キット: research/experiments/parabola-ddim-moment-curve-s0-allbranch-1045z-20261213/
  （scripts 6 本・output 6 本・README・MANIFEST-sha256）。
  μ表の d≤50 部分は既出版とバイト一致のため再掲せず d=51..70 拡張のみ出版。
- K2266（proposition・proved）: taxonomy + 系T-k0。
- K2267（computation・computed）: 全レジッドモデル・拡張表・分支別閉形式。
- K2265 amend（amendment 3）: promotion gap (d) RESOLVED・amendment history 更新。
  本体主張・検証履歴は無変更。
- K番号は出版前に search_code + list_commits（path 指定）で空き確認
  （K2266/K2267 とも 0 件・knowledge 系コミットは六角形レーンの K2196 追記のみ）。

## 第2push（同セッション継続）: F 族の全称記号検証

- F 族の構成要素はすべて d のアフィン式なので count/sum/norm は d の多項式。
  Fraction 厳密係数演算で S1（|X|=2d）・S2（sum=d−k・族の目標レジスタ）・
  S3（norm(X)−norm(W₁)=宣言 inc）が**恒等式**として、S4（holes 相互衝突解は
  d<2 のみ）・S4b（holes は window 内・全 d≥2 のアフィン不等式）が
  構造条件として検証でき、**F 族の値が全 d≥2 でスペクトル値であることが全称的**に従う
  （目標レジスタ k≤d と鏡映 2d−k で発火）。sporadic 6 は固定小 d 集合で自明に厳密。
- これで K2267 の昇格課題 (a)（F 構成の値側の全称化）が解決。被覆側は d≤70 機械検証のまま。
- 実装メモ: sympy 不在のため純 Python 多項式演算を実装。
  Faulhaber 下端項で (L−1)L(2L+1)/6 と書くバグ（正しくは (L−1)L(2L−1)/6）を
  数値交差で発見・修正（F_U1 d=12 の inc が 4732/3 という非整数値を吐いたことで検出）。
- 出版: scripts/f_family_symbolic.py + output/f_family_symbolic.log をキットに追加、
  README（エピステミック表を全称に更新）・MANIFEST 再生成・
  K2267 amendment 1・本ログ追記。

## 第3成果: 系T-m1・系T-m2（m=1・m=2 分支の単一交換値集合・全称）

系T-k0 と同じ型A/B/C スライス解析を m=1・m=2 分支に適用し、
**紙証明つき全称決定**を得た。機械交叉 corollary_m12_check.py
（model_check.py の parametric Ê を使用）で d=6..70・violations=0。

- **系T-m1（d≥6・全称）**: Ê(k=1) ∩ [1, 8d+2] = {4d−2, 4d+2, 8d−8, 8d−4}。
  型C空。型Aはp=1の4d+2のみ（p=2は8d+4以上、p=3は12d−6以上、
  p≥4は16d−16以上、p≥d+1は2(d+1)(d+2)以上）。型Bは2参数族
  inc(t,c)=2t(2d−1)+2c(2d−c−t−1)（角param y=d−c, x=1+t−d+c）で
  有効域で c 単調増・t≤2 が強制され、(1,0)→4d−2, (1,1)→8d−8, (2,0)→8d−4。
  残る2値 8d−2, 8d+2 は F_U1/F_U2 が全称供給（第2push済み）。
  → m=1 安定6値集合 {4d−2, 4d+2, 8d−8, 8d−4, 8d−2, 8d+2} が全称決定。
- **系T-m2（d≥6・全称）**: Ê(k=2) ∩ [1, 8d−8] = {4, 4d−4, 4d+2, 8d−12, 8d−8}。
  型Cは t=1 のみで x+y=1−2d の対が {−d, 1−d} に一意に決まり inc=4。
  **μ₂(m=2)=4 が単一 witness で全 d≥2 全称**（小dの定数4の由来が確定）。
  型B inc(t,c)=t(4d−4)+2c(2d−2−t−c): (1,0)→4d−4, (1,1)→8d−12, (2,0)→8d−8。
  型Aはp=1の4d+2のみ（p=2最小値は8d>8d−8）。残る1値 4d+8 は F_V1 が全称供給。
  → m=2 安定6値集合 {4, 4d−4, 4d+2, 4d+8, 8d−12, 8d−8} が全称決定。
- witness 照合: m2 d=12 の μ₆=84 は型B(t=1,c=1)（R=[-8,11] A=[-10,13]・
  h=−10=d+t−d の特定）、μ₇=88 は型B(t=2,c=0)（R=[-8,12] A=[-10,14]）、
  μ₄=50 は型A(0,0,1)。m1 d=12 の μ₄=88 は型B(t=1,c=1)（R=[-9,11]）。
  （μ₆/μ₇ witness は以前は「型Aの(a,b,p)」と読んでいたが、uまたはvが
  hole h に一致するため型Bが正しい分類。値の数値自体は不変。）
- 出版: scripts/corollary_m12_check.py + output/corollary_m12_check.log を
  キットに追加、README に系T-m1/系T-m2 節（証明つき）+エピステミック表更新、
  K2266 amend（title・aliases 2件・artifacts 2件）、MANIFEST 再生成・本ログ追記。
  push 前: K2266 blob sha 5420c77a... が自分の第1push直後と同一・
  README/log とも sha 一致を確認（競合なし）。

## 第4成果: 系T-m3・系T-kd — 全5分支族の安定形の全称決定が完成

系T-k0/m1/m2 と同じスライス解析を残る m=3・kd 分支に適用。
機械交叉 corollary_m3kd_check.py（d=2..70・violations=0）。

- **系T-m3（d≥7・全称）**: Ê(k=3) ∩ [1, 4d+10] = {6, 12, 4d−6, 4d+2}。
  **型Cは t=1/t=2 とも和固定の対が一意**（x<y ⟺ x=−d）:
  {−d, 2−d} → inc=6・{−d, 1−d} → inc=12。**μ₂(m=3)=6・μ₃(m=3)=12 が
  単一 witness で全 d≥3 で全称**（m=2 の μ₂=4 と同じ構造。
  「和 = k−2d−t 上の対は端点 {−d, k−2d−t+d} のみ」が小 k の型Cの一般構造）。
  型Bは inc=t(4d−6)+2c(2d−3−t−c) で t=1,c=0 の 4d−6 のみ。
  型Aは p=1 の 4d+2 のみ。残り2値 4d+6, 4d+10 は F_V2/F_V3 が全称供給。
- **系T-kd（d≥9・全称）**: Ê(k=d) ∩ [1, 6d−6] = {2d, 4d−4, 4d, 4d+2, 6d−12, 6d−6}。
  h=0 で**型Bと型Cが値で完全一致**（レジスタ s₀=d−k=0 の鏡映対称）。
  型Cの一般閉形式 inc=2(t+j)(d−j)（x=−d+j, y=−t−j）:
  (t,j)=(1,0)→2d, (1,1)→4d−4, (1,2)→6d−12, (2,0)→4d, (2,1)→6d−6。
  型A p=1 → 4d+2。**6値すべて単一交換のみ・F族不要の純単一交換分支**。
  **μ₂(kd)=2d は角対 {−d,−1} で全 d≥2 全称**。
- **到達点**: k0・m1・m2・m3・kd の全5分支族の安定 μ₂..μ₇ 6値集合が
  値側・被覆（単一交換側）とも全称決定。残る非全称部分は
  multi-exchange 被覆（d≤70 機械検証）のみ。
- 次回候補が1つ具体的になった: **中間分支（4≤m≤d−1）**。T3 が全レジッド
  Ê∪F exact なので F 非発火の中間分支は単一交換のみで 6 最小が賄われている
  可能性が高い（Ê のみで表と再現するか要確認）。
- 出版: scripts/corollary_m3kd_check.py + output/corollary_m3kd_check.log 追加、
  README に系T-m3/系T-kd 節+全5分支族完成の節+エピステミック表更新+
  残課題更新（中間分支を新 item 1 に）、K2266 amend（title・aliases 2件・
  artifacts 2件）、MANIFEST 再生成。

## 第5成果: μ₂の統一則（K2268）+ F必要性マップ（K2267 amendment 2）

- **環境リセット発生**（ehat_only_check 実行中の「Koyeb remote command」失敗で
  コンテナ初期化・work dir 消滅）。出版済み成果は無影響。model_check.py と
  μ表を repo から再取得（mu67_spectrum.tsv (d≤50) + mu_allbranch_d70_ext51_70.tsv
  (d=51..70) から mu_all_d70.tsv 5037レジッドを再構築）して冪等再実行。
- **F必要性マップ（ehat_only_check.py・d=2..70 全5037レジッド）**:
  Ê のみの 6最小と正確な μ 表を比較。F 必需は 409 レジッドのみ:
  m=1: 138/138（欠値は常に 8d−2, 8d+2）、m=2: 135/137（4d+8・例外 (5,2)/(5,8)）、
  m=3: 133/135（4d+6, 4d+10・例外 (4,3)/(4,5)）、m=4: 3/133 のみ
  （(4,4) sporadic 28・(8,4)/(8,12) F_m4 40）。
  **m=0 と m≥5 の全レジッドは純単一交換**（6最小が全て Ê 値・不一致 0）。
  → **multi-exchange 被覆問題は m=1,2,3 分支+m=4 の3レジッドに狭窄**。
- **μ₂の統一則（K2268・proposition/proved）**:
  μ₂(d,k) = 4d (m=0) / 4d−2 (m=1) / **2m (m≥2)**。
  2≤k≤d で (i) 値側: 型C角交換（remove {−d, k−d−1}, add {h, −d−1}）が
  inc=2k を単一 witness で全称供給、(ii) 単一交換被覆側: 型A/B/C 全列挙で
  2k 未満は存在しない（全称）、(iii) multi側: 表で μ₂==2m が全レジッド
  violations=0（d≤70）。**型C一般閉形式 inc=2kt+2j(k−t−j)**（角値 2kt・
  d-自由・K2266 の k²+t²−a²−a'² 還元の直接展開）が小分支の定数値
  （4, 6, 12, 2d, 4d）と中間分支の d-自由族 2(j+1)(k−j) を統一。
  機械検証 mu2_2k_check.py: μ₂==2m violations=0・min(Ê)==2k violations=0・
  閉形式⊆Ê (d=2..25) ALL PASS・角witness直接検証 ALL PASS。
- 出版: scripts/ehat_only_check.py + mu2_2k_check.py + 両ログをキットに追加、
  README に μ₂統一則とF必要性マップの節+エピステミック表2行+残課題更新、
  K2268 新規作成（K2268はsearch_codeで空き確認）、K2267 amendment 2
  （title・alias bullet・promotion gap (b) NARROWED/(c) RESOLVED・artifacts 2件）、
  MANIFEST 更新（19→23エントリ）。

## 第6成果: 定理M・系M（鏡映三角形分解）— 全分支の μ₂..μ₇ 決定

- **発見の経路**: 系T-m1〜kd の型B・型C閉形式を並べると、型C
  inc=2kt+2j(k−t−j) と型B inc=t(4d−2k)+2c(2d−k−t−c) が同じ関数
  2sr（s<r・s+r>endpoint）の座標変換であることに気づいた。
- **定理M（全称・紙証明+機械交叉）**: 内点 1≤k≤2d−1 で
  Ê(k,d) = T(k) ∪ T(2d−k) ∪ A(d,k)、T(x)={2sr : s<r≤x, s+r>x}（d-自由・
  2倍積三角形集合）、A∩[1,8d)={4d+2}。型C→T(k) は (s,r)=(t+j,k−j)、
  型B→T(2d−k) は (s,r)=(t+c,q−c)（q=2d−k）の全単射。t=q の角は
  c=0 で x=y となり存在しない（B=T(q) がちょうど成立）。
  kd 分支の「型B/C 値一致」は q=d=k の対角線。μ₂=2m（K2268）は
  min T(x)=2x として即時系。
- **系M（5≤m≤d の μ₂..μ₇ 全称決定・Ê側）**: μ₂..μ₇ =
  T(m)∪T(2d−m)∪{4d+2} の6最小distinct。証明: T(m)∪{4d+2} は 8d 未満に
  必ず6個のdistinct値（m≥7: {2m,4m−4,4m,6m−12,6m−6,6m}⊆T(m)・
  m=6: T(6)の6値・m=5: d≥6 は T(5) の6値、d=5 は 4d+2=22 込み）。
  multi側は d≤70 機械（F必要性マップ: m≥5 純単一交換）。
- **系M-14**: m=1..4 は T∪T∪A(parametric)+F_values で 543レジッド再現
  （小 d では候補が6個に満たず型Aの 8d 超の値が入る）。
- **機械交叉 ehat_triangle_check.py**: V0（T閉形式==パラメトリック x=1..100）・
  V1（型BC==T(k)∪T(2d−k)・d=2..50 全2499内点レジッド・全値一致）・
  V2（型A∩[1,8d)=={4d+2}・2499レジッド）・V3（系M==μ表・4356レジッド）・
  V3x（m=1..4・543レジッド）・V4（brute-force交叉 d=2..8・[1,8d)帯）・
  V5（既出版系T-m1/m2/m3/kd の値集合が分解から正確に再現）ALL PASS。
  教訓: F_values は正準レジッド km で評価する必要がある（鏡映不変）。
- **到達点**: 全分支の μ₂..μ₇ が決定（m=0: 系T-k0 普遍・m≥5: 系M 全称・
  m=1..4: 系M-14+全称F構成）。μスペクトル全体で残る非全称部分は
  「multi-exchange 被覆の d>70 への一般化」のみ。
- 出版: kit scripts/output に ehat_triangle_check.py/.log 追加、README に
  定理M・系M・系M-14 の節+位置づけ5+ファイル欄+再現手順+残課題更新、
  K2269 新規、K2267 amendment 3（title・promotion gap (c) 中間分支も
  RESOLVED・alias bullet・artifacts 2件）、MANIFEST 23→25。

## 失敗・教訓

- get_file_contents の戻りは result.content 内 type:"resource" 要素の
  .resource.text に本文がある（要素直下の .text ではない）。
  大 file（README.md 1.1MB）は「too large to display」+ download URL になる。
  items/ ディレクトリ列挙は 1000 件で打ち切られるため、
  番号空き確認には search_code を使う。
- branch_formulas.py の piecewise() 末端重複バグ: 最終区間が端点に達したとき
 孤立片として再計上。修正は j == n−1 で break の 1 行。
- p7 チャンク実行中に1件「Koyeb remote command」インフラエラーで
  ファイル同期ごと消滅した chunk があった。timeout の rc=124 と区別して
  再実行（冪等・重複チェックは violations の冪等性で担保）。
- push 前に od/grep で CR 有無を確認（本セッションは全ファイル LF・問題なし）。
  MANIFEST-sha256 はパスに ./ 接頭辞をつけない。

## 次回候補（優先順）

1. ~~中間分支の μ₃..μ₇ の全称決定~~ **定理M・系Mで解決**（第6成果）。次は
   (m,d) 平面の領域分割の明示公式化（純 T(m) 領域の境界: m=5,6 は d≥13
   （機械確認済み）・一般 m の T(m) 6最小の階段構造（s=4 スライス
   8m−24 が 6m 未満に入る m では階段が変わる）と T(q)・4d+2 の侵入境界）。
2. **μ₈+ への拡張**: depth 8 の表と K2263 (j=8) データとの接続・
   F 族の μ₈ 版（multi-exchange が増えるか）。
3. **被覆の全称化（d > 70）**: multi-exchange の体系的一般下界
   （T3 の一致が d>70 でも成り立つことの証明）。
4. 優先リスト残り: D∞ 漸近則・d=4 レジッド走査・r 人対戦版・円・直線の整数論。
