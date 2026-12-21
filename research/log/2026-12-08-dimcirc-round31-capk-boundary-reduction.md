# 2026-12-08 dimcirc round31: cap−k プロファイル計数の境界簡約系 (K1877) + K1874 の独立検証

## 1. 経緯: 並走との重複と回避

本セッションは round28 addendum 2 が残した開放問題「cap−k のプロファイル
数の一般公式 (2, 5, 9, ...)」(K1872 帰結 3・当時の K1870) の解決を目的に
起動した。(n0,n1) 座標系（K1874 の (d,s) とアフィン同値）で独立に

- (P) パラメトライゼーション: feasible プロファイル ⟺ 格子点
  (p,q) = (n0,n1) が 3p+q ≤ 2k+1・2p+q ≥ b+2+k−m・3p+2q ≤ 3b−m+2+k
- (N) 一般域 b+2+k ≤ m ≤ 3b−3k での計数
  N(k) = Σ_{p=0}^{⌊(2k+1)/3⌋}(2k+2−3p) = ⌊(k+2)(2k+3)/3⌋
  （準多項式 k=3t → (2t+1)(3t+2) 等・初項 2,5,9,15,22,30,...）

を導出し、機械検証 (Section A: 1728 セル brute-force 突き合わせ・
Section B: 出版データ 413 セル交差検証・Section E: 閉形式一致 k=0..60)
まで完了した段階で、最新 main を取り直したところ **並走の round30
addendum セッションが 14:55:56Z (865c3ac8) に K1874 として同一定理を
出版済み**だったことを確認した。K1874 は線形側に加えて branch 側
（三角数計数）・m=b+2 接合・一般域達成条件 b ≥ 2k / b ≥ 2k+1 まで
含む完全な形で、数値列 2,5,9,15,22,30,40,51,... も本セッションの
結果と完全一致。**重複する K item の出版は行わなかった**
（AGENTS.md「実験1回につき1 Kを作らない」・ユーザー指示
「既存成果を重複させない」）。

本セッションの資産のうち K1874 に含まれないものを整理し、以下の
2 点を新規成果として出版する:

1. **境界簡約系 (K1877・新規・proved)**: 一般域外の明示式。
   K1874 は一般域達成条件のみを述べ、域外の計数が (b,m) から
   どう依存するかは扱っていない。
2. **K1874 の独立検証**: 別実装・別座標系による第二セッション
   検証（Section A/B/C/E）+ 完全境界 census (Section D)。
   K1874 の検証器（列挙 vs パラメトライゼーション 5755 セル）に
   加えて、出版実験データとの交差検証 413 セルと witness/warm
   120 ファイル監査を含む。

## 2. 発見: 境界簡約 (one-kink collapse)

(p,q) 座標で制約を眺めると、域外では「もう一方の制約が Sum2 予算
(S) から自動的に従う」ため、効く制約が 1 本に減る:

- m ≤ 3b−3k: (B)（n2 ≥ 0）は 3p+2q = (3p+q)+q ≤ 2(3p+q) ≤ 4k+2 ≤
  3b−m+2+k で (S) から従う → 残る (A)（n3 ≥ 0）の右辺は
  f = b+2+k−m のみ → N(b,m,k) = A(k,f)
- m ≥ b+2+k: (A) の右辺 ≤ 0 で自明 → 残る (B) の右辺は
  e = m−(3b−3k) のみ → N(b,m,k) = B(k,e)

すなわち**一般域の外では計数は (b,m) の個別値に依存せず、k と
域境界からの片側距離のみで決まる**。A(k,f) = 0 ⟺ f ≥ 2k+2
（m ≤ b−k で空）・B(k,e) ≥ 1 ⟺ e ≤ 4k+2（m ≥ 3b+k+3 で空）。
k=0 の B 側空集合は行数上限 T ≤ 6b（m ≤ 3b+2）をちょうど回復し、
K1755 の線形 cap 公式の効力範囲と整合する。

域上では A(k,0) = B(k,0) = N(k) となり、第3閉形式
N(k) = ⌊(k+2)(2k+3)/3⌋（K1874 準多項式の 1 行表記）もこの機会に
記録した。

二重拘束域（m > 3b−3k かつ m < b+2+k・一般域が空な 2b < 3k+1 の
ときのみ出現）では両制約が同時に効き簡約外。census
（capk_boundary_census.json）に生値を記録した。

## 3. 機械検証 (verify_capk_profile_count.py・overall PASS)

- **Section A**: brute-force（b ≤ 8 四重ループ・b=9..12 は (n3,n2)
  二重ループ+導出 (n1,n0)）vs (S)(A)(B) 直接列挙。b=1..12 ×
  m=b+2..3b+4 × k=0..8 の 1728 セル・0 不一致。K1874 の
  verify_capk_profile_thm.py とは独立実装。
- **Section B**: 出版データ交差検証 413 セル
  （profile_scan27: 9・profile_scan27_inter: 4・profile_scan_b8b9:
  10・profile_scan_r28: 6・verify_cap_profile_thm: 192・
  verify_capm1_profile_thm: 192）。出版プロファイル集合が定理の
  feasible 集合と完全一致・全出版プロファイルが 3n0+n1 ≤ 2k+1。
- **Section C**: witness/warm 120 ファイル監査（catalog-free
  Fraction 幾何・3,407,611 quad）。
  - safe 75（witness 74 + greedy warm 1）: 行サイズ ≤ 3・Sum2
    disjoint・使用量恒等式・slack 恒等式・行密度不等式すべて OK。
  - warm27 44: **安全集合ではない**（禁止 quad 含有）。SA の warm
    start は Sum2-perfect でも quad-safe ではないという既知の
    運用事実の確認。ただし全 44 が行密度不等式・slack 恒等式を
    満たすことを観察として記録（定理の拡張ではない）。
  - orbit witness 1: witness 配列なしの metadata record（skip）。
  - 当初 44 ファイルを mismatch として FAIL 判定にしていたが、
    (C) は安全集合についての定理であるため warm state を検証対象
    から分離し、安全集合 75 について PASS とするよう検証器を修正
    （warm の失敗は unsafe_records に正直に記録）。
- **Section D**: 完全境界 census b=1..12 × k=0..8 × m=1..3b+6。
- **Section E**: 床式 = 和式 = 準多項式 k=0..60・k=4 の一般域
  (b,m) 非依存（全セル N=22）。
- **Section F**（K1877 本体）: 崩壊検査 2575（census 全グリッドで
  m ≤ 3b−3k 側は A(k,f) と・m ≥ b+2+k 側は B(k,e) と照合・
  0 不一致）・域一致性 A(k,0)=B(k,0)=N(k) k=0..60・サポート事実
  418 検査。二重拘束セルは簡約前提不成立のため除外。

## 4. 成果物

- K1877（items/）: 境界簡約系・第3閉形式（proved）
- verify_capk_profile_count.py（scripts/）: 独立検証器 Section A–F
- verify_capk_profile_count.json・capk_boundary_census.json・
  capk_boundary_AB_tables.json・witness_rowdensity_check.json
  （output/worklist/）
- 本 log

## 5. エピステミック状態

K1877 は K1874（proved）を前提とする純代数の系で、必要条件空間の
性質であり witness の存在には言及しない。Section C の「warm state
も不等式を満たす」は安全集合外の観察。11×11 空盤・19 roots は
全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行
（sandbox に repo checkout なし・慣例開示）。

## 6. 次回への引き継ぎ

- K1874/K1877 の系を b=9/b=10 列の探索設計に使う（r26/r29 レーン
  の deficit セルで A(k,f)/B(k,e) がプロファイル被覆の大きさを
  距離だけで与える）。
- 二重拘束域（b ≤ ⌊3k/2⌋・一般域空）の計数の閉形式は未作成。
  必要になったら (A)(B) 両効きのまま格子点数を場合分けする。
- branch 側（T = 2b+2m−3−k）の境界簡約は本 round では扱っていない。
  K1874 の三角形格子点 {(n3,s): n3+s ≤ k} に非負性フィルタ
  （n1 ≥ 0・n2 ≥ 0）がどう効くかで同様の簡約が出る可能性。

## 7. 追記（同セッション続行）: branch 側境界簡約 (K1878)

K1877 出版後、引き継ぎリストの次候補「branch 側（T = 2b+2m−3−k）の
境界簡約」を解析した。K1874 part A の三角形パラメトライゼーション
{(n3,s): n3+s ≤ k} の 2 つの feasibility 制約

- n1 ≥ 0 ⟺ 3n3+2s ≥ 2m−2b−3+k
- n2 ≥ 0 ⟺ 3n3+s ≤ 2m−3

のうち、n1 は m ≤ (2b+3−k)/2 で全候補自明（n1 ≥ 2b−2m+3−k ≥ 0）・
n2 は m ≥ (3k+3)/2 で三角形から自動的に従う（3n3+s ≤ 3(n3+s) ≤ 3k ≤
2m−3）ため、線形側 K1877 と同型の片側簡約が成立する:

- m ≤ ⌊(2b+3−k)/2⌋: **M(b,m,k) = Bp(k,m)**（b に非依存）
- m ≥ ⌈(3k+3)/2⌉: **M(b,m,k) = Ap(k, m−b)**（k と m−b のみ）
- 一般域上: Bp = Ap = (k+1)(k+2)/2

Section G を verify_capk_profile_count.py に追加し機械検証
（overall PASS）: (a) branch パラメトライゼーション vs 独立 brute-force
（(i)-(iv) 直接列挙）が b=1..12 × k=0..8 × m=1..3b+6 の 2754 セルで
プロファイル集合レベル完全一致（K1874 branch 側の独立検証を兼ねる）・
(b) 簡約照合 1667 検査 0 不一致・(c) 一般域 224 セルすべて三角数・
(d) 域一致性 Bp = Ap = 三角数を k=0..30 で確認。

**K1878 として出版**。線形側 K1877 と合わせ、cap−k プロファイル計数の
境界ふるまいは branch・線形の両領域で完全に決定された（二重拘束域
（線形 b < 2k+1・branch b < 2k）を除く）。残る未決定は二重拘束域の
閉形式のみ。

エピステミック状態は変わらず: K1878 は K1874（proved）前提の純代数系・
必要条件空間のみ。11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
