# 2026-11-28 高速レーン — AG(2,q) s=2 浅い不変量と決定性の深さ (K1405)

## 経緯

- K1404 (並走で出版済み) の次課題「q=11 でより単純・細かいゲーム独立キーで
  決定性は回復するか」に着手。AG(2,13) 拡張は重い (169 点 > u128) ので、
  4 盤 (q=5,7,9,11) の錐 DP を使って浅い不変量の効きを全数で判定する方が
  高速レーンの情報価値が高いと判断した。
- 既存キット (ag2q11-refined-determinacy-20261128) の build_boards.py と
  DP 構造を再利用し、新キー E..J (セカントヒストグラム・子profile多重集合
  など) を追加した新実装を作成。

## 発見 (K1405)

1. **セカントヒストグラムは (k, M(S)) の関数** (4 盤の錐全位置で
   E クラス数 == kM クラス数 6/12/29/45、混合位置も同一)。
   depth-0 直線不変量は Grundy 決定性に一切寄与しない。
   q=9 (75)・q=11 (38,092 / 1,680 / 90) の混合クラスはセカント同質。
2. **純 depth-2 子profile多重集合キー (k, M, multiset{profile(S+p)}) は
   4 盤すべて混合 0** (q=11: 424 クラス)。q=11 の B-key 障害 90 位置を
   自身の profile なしで解決。自身の profile (H) は 1,680 位置を残すので、
   q=11 では子の profile ≥ 自身の profile (決定性の順序が反転)。
3. メカニズム: 全 (k,M) 混合クラスの子G多重集合の g-群別完全収録。
   5|8.9.10.12 (360 位置) は G=1 ⟺ 子に G=1 なし・子profile 147 種中
   124 種が g-群分離、など。

## 検証

- 2 独立実装 (python int 再帰メモDP / node BigInt worklist BFS DP・GF 演算
  も独立) が 4 盤全キー・混合詳細・mechanism まで完全同一。
- 出版 K1388/K1404 kit との較正: cone_size 476,720 / maximal_counts /
  submask_work 34,688,256 / max_g 3 一致、key H == K1404 key A partition
  (387/7/1,680・per-class counts と (k,M,profile) triples 全同一)、
  key G == K1404 key B partition (318/1/90・{1:30,2:60})。
- verify_cross.py V1..V7 fail-closed PASS。
- publish-then-execute: 宣言 `c7bc4e5a` (HEAD pin 4f89671c・scratch 開示)
  → fresh 再実行が事前登録値と完全一致 (python 出力は scratch と
  byte-identical)。

## 教訓

- (a) 多重集合キーの正準化は「整列」で統一すること。最初に子マスク順で
  join した G キーは点ラベル依存の人工キー (K1404 が不採用とした型) に
  なっており、クラス数が 40,499 に膨らんでいた。整列正準化に直したら
  出版 B partition と完全一致 (318/90) — 誤キーは較正で即検出できる。
- (b) GF(9) の node 側再実装で最初に mod 9 演算を書いてしまい直線数 216
  で fail-closed assert が発火 (AG(2,9) は 90 直線)。GF(3)[i] 実装で修復。
  独立実装の design assert が効いた好例。
- (c) node の `Math.max(...476k引数)` は stack overflow する — ループで集計。

## 同日 addendum — 子profileキーの最小性 (宣言 c8e16022・fresh一致・py==node)

K1405 の I キーが最小かを追加検定したところ、さらに強い結果:
**子の profile 多重集合のみ (k・M なし) で4盤とも混合 0** (K3・q11: 419クラス)、
**多重数を落とした集合でも混合 0** (K4・q11: 382クラス)。out/min_q*.json・
node engine に K1..K5 を追加して再検証 (全キー py==node 同一・
verify_cross 再RUN PASS・事前登録値と fresh 完全一致)。

## レジューム

- (a) 次候補: ①q=13 錐 DP (>u128 mask・C 実装) での K1405 補題と
  I キーの成否 ②メカニズム一般化: 子G ⊆ {0..3} と「G=mex が子の
  G=1 の有無で決まる」構造の証明可能性 ③AGL(2,q) 軌道視点での
  90 位置・1,680 位置の安定化群分析 (K1376 型の conic 数などの
  深さ 0..1 不変量は (k,M) で決まるので効かない、は本項目の帰結)。
- (b) 作業 tree `/home/user/work/shallow/` は環境リセットで消滅し得る
  (kit は main から再取得可能・全出力は ~2.5 分で再生成)。
- (c) 他レーン所有中 (不参入): n11 系 (次 = 新head 251b04c8 への 24th
  selection か k04-k08 再escalation)・closure ladder 系。
- (d) 標準 11×11 空盤・19 central-reply roots・二石 root {60,27}・第三手
  {100,108}・S2・全 closure class は全時点 UNKNOWN・verdict 不消費
  (本成果は bookkeeping のみ)。
