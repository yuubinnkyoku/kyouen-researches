# 2026-12-15：D4d族の奇偶パリティ全称構造 (D4D-PARITY) — K2423(d)奇数直交既約性の全称化・K2469(b)偶数面構造の全称化・偶数14値censusのK2466相互検証・パリティ定理

開始時状況: K2469（D4D-FACE）が21:18:48Zにfastレーンから出版済みで、
K2423次課題(a)(b)(c)・K2466(a)は全決着。長期レーンとして残る価値は
「K2423(d) 奇数m直交既約性の全称化」と「K2469(b) 偶数m面構造の全称化・
統一記述」の2点と判断し、両方を1 kit（K2427・D4D-PARITY）で決着した。

## 成果1: K2423(d)決着 — 奇数m直交既約性の全称化（Part O）

K2423の「0 splits」はm∈{3..25}の12値census止まりだった。ペアのS/Rest
所属（整数行列[rb|c]のrank・m非依存）と交叉積 A+B·u（A,B∈Z・u=1/m²）が
全て整数データであることを利用し、676 ordered pairs全ての共通零集合を
none/all/単一点u*に剛体分類（Frac厳密演算・fraction-free intRank）。
**ident_all=0件・u*が1/m²になるペア0件**→0 splits for ALL odd m≥3。

## 成果2: K2469(b)決着 — 偶数m面構造の全称化（Part E）

偶数mの格子特徴づけ（β∈Z³・τ=j/m・j偶・m非依存）の下で:
S1E/S3E rel=8パターン（K≥0補題・4k(k∓1)≥0補題・81点grid区間実行可能性）・
E2 f=(16,32,24,8)（14値tight-mask multiset完全同一）・E4 頂点on-set=16
cell corners閉形式・E5 relint on-set 2^(4−d)・spectrum {1,2,4,8,16}・
E6 64 splits全て交叉積恒等零。いずれも全偶数m≥2で全称機械証明。

## 成果3: 偶数14値census（Part C）とK2466相互検証

m∈{2..28}の完全window・exact列挙がK2466（D4D-ALLM）出版logと全項目一致
（rho²・f・rel・ach・cells・onset_hist・orth。m=6のrho²=7/9はlog再取得で
確認・前回抽出時のパース欠落を解消）。独立経路（(b,t)座標 vs Hadamard T座標）。

## 成果4: パリティ定理（Part U）

rho²=3/4+1/lcm(2,m)²（26 census値で検証）。「D4d_mが直交積⟺ m偶数」が
全称定理に格上げ（K2415のcensus-range観察→全称）。

## 実装上の発見（記録価値あり）

1. K2423の`affineHullCenter`はGram特異（k≥dim+2）時に先頭頂点へフォール
   バックする（K2469が奇数側で発見済み）。偶数box面は全てこのケースのため
   重心中心を別実装（pinned一定・free ±対称を検証）。
2. product閉形式のpinned座標は{0, 2c}（βは整数・τはj=±2）で{0, c}ではない
   （距離1/2の整数対）。初回実装で誤り、on-set集合単位のvsetEqで発見・修正。
3. 転写検証: K2423ベース56,031 bytesを行ごとのバイトベースローリング
   ハッシュ集約で原本と完全一致を確認後に追加コードを挿入（追加部は新規）。

## 検証

461 checks failures=0・3回実行stdout・log.jsonともbyte-identical
（stdout sha256 e00f6107…・log.json 69,367 bytes sha256 d037cfd4…）。
stderrは環境由来node警告のみ。純JS・依存なし・BigInt Frac・float不使用。

## エピステミック

11×11空盤はUNKNOWN（不変）。verdicts不消費。check.py/build.py未実行
（repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。
奇数側spectrum {1,2,3,4,5,8}はK2469出版値の引用（機械検証せず）。
