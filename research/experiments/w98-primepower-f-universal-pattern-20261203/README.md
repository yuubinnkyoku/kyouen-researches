# w98: 素数冪 q = p^f パターン理論 (全 f 一括) — 再現手順

理論・証明・結果の詳細は proof.md。検証器は w98.js (Node.js、外部依存なし、全 BigInt 厳密計算)。

## 実行方法

```bash
node w98.js anchors      # engine vs 公表値 (f 混在アンカー 26 個: w82/K1555, w83/K1556 由来)
node w98.js livecheck   # 定理 S/L の brute-force 検証 (d<=300 x f=1..8) + k レベル生死 150 組
node w98.js patterns    # f=1,2,3 の崩壊/周期表 k=4..28 + 全構造検証 (F1/F2 クロスチェック含む)
node w98.js symbolic    # f=3 記号閉形式 k=4..9 + engine 照合 + fit との恒等
node w98.js universality# 定理 F: f=1..6 x k=4..12 x p<400 の engine 照合 (4008 組)
node w98.js fit3 4 16          # f=3 fit + 全素数検証 (p<50000)
node w98.js fit3 17 19 4000000 # f=3 fit + 全素数検証 (p<4e6) — k=25 以上は 4e6 必要
node w98.js fit3 20 22 4000000
node w98.js fit3 23 25 4000000
node w98.js fit3 26 27 4000000
node w98.js fit3 28 28 4000000
node w98.js census3     # GF(27) k=4,5,6 / GF(125) k=4 の独立全列挙
```

## 出力 (outputs/)

- w98_anchors.txt: 26/26 OK
- w98_livecheck.txt: 定理 S 2400/2400、λ 判定 2384/2344→正しくは 2384 OK/0 FAIL、剰余類 1344/1344、B 定数 1 なし 2384/2384、k レベル 150/150、f=3 全座標 live CONFIRMED
- w98_patterns.txt: F1 クロスチェック (post-merge、NPGL mod L / GSPLIT mod 2L) 21/21、F2 クロスチェック (raw over L) 25/25、定理 F 恒等式 25/25、単調性 25/25、立方写像規準 14/14、gcd 簡約 300/300、f=3 表 k=4..28
- w98_symbolic.txt: 記号 vs engine 3596 評価 0 失敗、f-普遍性 154/154、記号 vs fit 154/154、k=4..6 の閉形式
- w98_universality.txt: 4008/4008
- w98_fit3_4_16.txt: 133342 評価 0 失敗 (p<50000)
- w98_fit3_{17_19,20_22,23_25,26_27,28}.txt: 各 k 566274 評価 0 失敗 (p<4e6)、merge 解析完全一致
- w98_census3.txt: GF(27) 3/3、GF(125) 1/1

## 注意

- fit3 の k=25 以上は 1 クラスしかないまれな GSPLIT パターンがあり p<4·10⁶ が必要 (2·10⁶ では fit 点が足りない)。実行時間の関係で 3 k ずつ分割。
- f=2 の GSPLIT パターンは mod L に落ちるが、f=3 (奇数) は mod 2L が本質的。patterns モードは両空間を区別する。
- 崩壊数の規約: f=1 公表値は post-merge、f=2 公表値は raw over L。f=3 は両方を報告。