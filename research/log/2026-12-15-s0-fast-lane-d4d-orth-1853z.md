# 2026-12-15 s0 fast-lane: D4d族の直交分解とVoronoi構造 (D4D-ORTH, K2415)

## 実行環境・制約

PC到達不可（scheduled task実行）・repo checkoutなし・push_filesで反映。
GitHub API経由で最新main・AGENTS.md・SCHEMA.md・K2405/K2406/K2407/K2412/
K2413を確認してから作業。check.py/build.py未実行（fast-lane慣例・開示）。

## 対象と経緯

K2405次課題(c)（= K2406次課題(d) = K2407次課題(d) = K2412次課題(d)）の
D4d族 L'_m = D4 + Z(1/m)δ。K2405のcensusは2冪4点のみで、rho²=3/4+1/m² は
予想だった。前回セッションで偶数mの直交分解（定理E）と奇数mのcensusを
機械計算で確定済み。本回はkitの最終検証・K番号再確認・item化・push。

## K番号の衝突と再割り当て（重要・並走との協調）

計画番号 K2413 は本セッション作業中に並走セッション（s1, 19:01Z,
DIAG-VERTEX-ODD: Z4d族奇数mの頂点構造）に使用された。直近100コミットを
走査し K2415〜K2419 が未使用であることを確認（search_codeのindexは最新
コミットを反映しないためコミットメッセージ走査で判定）し、**K2415 に
再割り当て**した。kit内の自己参照もK2415に更新・再実行・MANIFEST再生成。
AGENTS.mdの「作業中の新規K番号は仮番号・統合時に再採番」方針に従い、
main直接push時点で空き番号を採用。

## 確定成果（K2415 item として反映）

1. **定理E（手証明・全称）**: m偶 ⟺ D4d_m = Zb₁⊕Zb₂⊕Zb₃⊕Z(1/m)δ
   （正準直交分解）。包含+det一致(2/m)。奇数mは (1,1,0,0)∈D4 の対角成分
   k=m/2∉Z で不可能。K2406(d)の問い「D4∩Ru=Zδが障害か」への答え:
   障害は u=δ/2 が Z(1/m)δ に入るか否か（m偶で入る）。4|m不要。
2. **偶数mの完全記述（全称・積構造）**: rel=8・V=4-box・rho²=3/4+1/m²・
   f=(16,32,24,8)・ach={1,2,4,8,16}（census慣例{2,4,8,16}）・
   Delaunay 4-box×16・D4d_2≅Z⁴。K2405のD4d 2^k 4点予想を全偶数mに拡張。
   census pin 4点一致。
3. **奇数mの完全新census（機械・m∈{3,5,7,9,11,13}）**: rel=26閉形式
   （混合符号根±(e_i−e_j)の残存が手分析の見落とし・機械が発見）・
   56頂点5型閉形式（56/56一致・t1,t2が16 iso頂点）・
   rho²=(3m²+1)/4m²=3/4+1/(4m²)・f=(56,144,114,26)・
   Delaunay 40単体+16交叉多面体・ach witnesses {1,2,4,5,8}・W-map。
4. **直交既約性（新規・本回追加検証）**: relの非自明直交分割の全ペア
   列挙（orthSplits）により、奇数mではいかなる直交積分解も存在しない
   （0 splits・m∈{3..13}）、偶数mは4重rank-1直積（64 splits・正の対照）。
   「直交分解可能⟺m偶」が機械検証の裏付けつきで確定。
5. **rho²公式の対比**: 偶数 3/4+1/m² vs 奇数 3/4+1/(4m²)（補正項が
   ちょうど4倍）。Z4d族の3クラス（K2407/K2412/K2413）に対しD4d族は
   m parityの2クラス。

## 検証

- kit: research/experiments/diag-d4d-orth-1853z-20261215/
  （scripts/diag_d4d_orth.js・output/log.json・run{1,2,3}.{log,err}・
  MANIFEST-sha256・README.md）
- 268 checks failures=0・3回byte-identical（stdout sha256 2f0e3639…）。
  偶数12値+奇数6値。float不使用・BigInt Frac・自己sha256。
- 頂点5型閉形式はlog.jsonの実データと別ルート（gcd簡約分数再構成）で
  6値全て56/56一致を確認後にitem化。

## スコープ区別（item本文にも明記）

- 全称手証明: 定理E・偶数mの積構造系（rel/V/rho²/f/ach/Delaunay）。
- 有限機械検証: 偶数12値・奇数6値のpin。奇数mの閉形式は予想（6点一致）。
- open: 奇数mのrel/頂点/rho²の全称証明・ach全決定・既約性の一般m拡張。

## 次課題（K2415 item に記載）

(a) 奇数m rel=26の全称手証明（K2405 Lemma A1/A2コセット手法のD4d適用）
(b) 奇数m頂点5型・rho²公式の全称証明（K2412定理X型場合分け+W-mapの非対称slab）
(c) 奇数m ach全決定・rank-4 open {11,13,14,15}への寄与の有無
(d) D4G系（D4d_4）盤面側への構造供給（11×11は長期レーン）

## 11×11への接続

本成果は格子幾何の一般化（d=4・D4d族）の基礎データ。11×11巨大探索への
直接適用は長期レーン。空盤はUNKNOWN不変。
