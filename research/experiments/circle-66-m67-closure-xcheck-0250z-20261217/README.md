# circle-66-m67-closure-xcheck-0250z-20261217

K2555（`research/experiments/circle-66-m67-closure-0200z-20261217/`・m=67 直接閉包
maxCircle(66) ≤ 66）に対する第三者検証（xcheck）kit。0250z セッションが実施。
検証者は K2555 の著者セッション（0200z）と独立。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・閉包主張の変更なし（すべての既存 verdict を再確認のみ）。

## X0: 取得とハッシュ検証 — PASS

- K2555 kit 全 26 ファイルを GitHub から取得し git blob SHA 26/26 一致
  （engine `scripts/n66_closure.js` blob e878724b6cdd941bce17d99ab408c4220a824510）。
- MANIFEST-sha256 25/25 一致。census66on66-compact 結合 sha256
  d706cfec5dfcebab7e0522c76c72d7145dc6dc0ce400602105666f78453078af 一致
  （89,797 行）。

## X1: 公刊 verifier 再実行 — PASS（byte-identical）

- `node scripts/n66_closure.js run67on66` を 3 回再実行 → 3 回とも公刊
  `output/run67on66.jsonl` と byte-identical
  （sha256 508ea77709e3f12ae18c0e96d6ed91421348d1837174ed0c0e58fa692a23956a ×3）。
  summary も 3 回同一（closed 49,656 / cyclic 0 / closureProven true）。
- 同梱 Python vantage `scripts/xr66_vantage.py` を 1 回再実行 → 公刊
  `output/vantage.json` と byte-identical
  （sha256 83b66d71adc1ac241318c47d36d12143b2d2bf73134d74e7217bc0c6c32ba5fe・36 秒）。

## X1b: census66on66 全行再照合 — PASS（89,797/89,797）

- `node scripts/n66_closure.js census66on66` を再実行（約 12 秒・20MB・
  全 89,797 割当の extras 込み full 出力）し、公刊 compact 表
  （part-0..3・89,797 行）と全行照合 → **不一致 0**。
- 総列挙 146,093,494,473,324・byK {k2: 106,556,895,736,892 /
  k3: 30,960,274,986,684 / k4: 8,576,323,749,748}・ゼロ割当 504・
  1e12 以上の巨大割当 15・列挙 1e6 未満 79,055（K2556 バッチ1の
  対象層と一致）を再確認。

## XS: census66on66 独立スポットチェック — 10/10 PASS（第 3 実装流用）

`scripts/xr66_census66_spotty.py`（xr66_third.py の原始方向・PLO・B66・
t 構造・割当生成・XR2 計数を流用。Node エンジンは idx→割当対応と
照合先の参照値のみに使用）。結果 `output/census66-spotty.json`
（3 回実行 byte-identical・sha256 9f5a1746daabb30a3dc9e7d43884f1f7d3eeb071a3c7ab5dd778363b1c325d17・約 4 秒）:

- S1 ドメイン: 416 要素・l2≤205・境界 clean（next 218）・逆元閉
- S2 窓幅 W66[k] = B66[k] − PLO[66] = 8,620,178,457,583 /
  8,034,394,143,857 / 7,448,609,830,132（k2/3/4）
- S3 t 構造 556/385/274（derive66 の groundwork 値と一致）
- S4 割当集合がエンジンの 89,797 割当と集合として完全一致
  （byK 48,120/27,032/14,645）
- S5 計数再計算 623 件すべて一致: all-t=1 3件・巨大割当（≥1e12）15件・
  ゼロ割当 504件・最小非ゼロ 1件・シード固定無作為 100件
- S6 総計 146,093,494,473,324・byK 一致

再現: `node scripts/n66_closure.js census66on66 --out census66on66-full.json`
（K2555 kit）で参照 full 表を生成し、
`python3 scripts/xr66_census66_spotty.py census66on66-full.json`。

## XR: 独立第 3 実装 vantage（xr66_third.py）— 22/22 PASS

`scripts/xr66_third.py`（Python・コード非共有・約 18KB）。K2555 の
Node エンジン（第1実装）・同梱 vantage（第2実装）に対する独立軸:

1. 直接 F 列挙: 補集合 E' でなく保持集合 F を直接列挙し、閉包目標を
   −(pinned スケールド和) とする（第2実装とは補集合側が逆）。
2. min 基準の budget 枝刈り + take 枝での budget チェック。
3. 整数交叉乗算による円循環検査 `(d·rx−a)² + (d·ry−b)² == a² + b²`
   （Fraction 不使用・det4 マイナーでもない第 3 方式）。
4. Fraction(cot) をキーにした角度ソート（ソートキーが第 2 実装と異なる）。
5. クラス別部分多重集合による t 構造列挙。
6. 独自の原始方向 / P(m) 導出。

ハイブリッド実行: xr2 ≤ 400k の 65 ケースは非枝刈り
（leaves == xr2 が厳密恒等式・919,712 == 919,712）、超える 6 ケース
（k3 t1 ×1・k2 t1 ×1・k2 extras ×4）は x/y 帯枝刈り
（closed/cyclic 厳密・leaves ≤ xr2 許容・許容性チェック込み）。

結果（`output/third-vantage.json`・22 checks 全 PASS）:

- T1-CASESET-71: 割当構造 71/71 一致
- T2-XR2-71: 総列挙 37,332,936（k4 298,384 / k3 3,826,456 / k2 33,208,096）一致
- T3-DFS-71: per-case closed/cyclic 全一致・closed 総計 49,656・cyclic 0
- T4-LEAF-ENUM-IDENTITY: 非枝刈り 65 ケースで leaves==enumeration 厳密成立
- T5-CLOSURE: closed 49,656 / cyclic 0 → K2555 の閉包と一致
- T0 自己テスト 17 項（brute force 交叉 12・円循環陽性/陰性対照・
  8 点円パイプライン陽性対照 5）全 PASS

決定性: 3 回実行 byte-identical
（sha256 7977a7d9c7e5ae8bee30be76d16456a411f15db365f1caaa6c0804ebe4061769 ×3・
stderr の per-case 詳細も 3 回同一 b79f3f0a…・1 回約 49 秒）。

### 構造観察（副産物・主張ではない）

枝刈り 6 ケースすべてで **pruned leaves == closed**（5,712 / 37,696 /
1,080 ×4・計 47,728）が成立した。第 3 実装の F 側 x/y 帯枝刈りは
「生き残る葉がちょうど閉包する割当に一致する」強い剪定構造を示す。
Node エンジン（E' 側）の leaves 総和 5,485,513（列挙の 14.7%）と
対照的。閉包・円循環の数値には無影響（両実装 per-case 一致）。

### 開示: 検証者側で出版前に修正した自己バグ 2 件

1. 初版のパイプライン陽性対照で chord 構築の始点オフセット
   （assert が即検出・T0-PIPE-* で対照化）。
2. 初版は非枝刈り F 列挙のみで約 30-40 nodes/leaf と遅すぎた
   （300 秒超過）→ ハイブリッド方式に変更。

## X2: 外部変異テスト — 3 KILL / 1 BENIGN（機序特定済み）

`mut/mutation-xcheck.md` 参照。kit 内蔵の mut/mut66（7 変異）と
重複しない新規 4 変異（いずれも単行差分・スクラッチコピーで kit 本体無接触）:

| 変異 | 内容 | 判定 |
|---|---|---|
| MUT-A | boundK 分母 408→407 | KILL（233 ケース・closed 451,392 ≠ 49,656） |
| MUT-B | 閉包チェックから TY 除去 | KILL（"closed set does not close" で異常終了） |
| MUT-C | cyclicFast M30 符号反転 | KILL（POS-N4M8 陽性対照 FAIL: cyclic 1→0） |
| MUT-D | 窓 +1（PLO12[67]−1n） | BENIGN（cost が窓+1 ちょうどに落ちる t 構造なし） |

## ERRATUM 候補（chain-owner 判断待ち・数値への影響なし）

0200z セッションログ（`research/log/2026-12-17-0200z-circle-66-m67-closure.md`）
実装知見の「m=66 の DFS は x/y 枝刈りで leaves が生列挙の約19%に削減される
（m=67 キャンペーンでは逆像閉性により leaves==列挙だったのと対照的）」の
うち「m=67 キャンペーンでは leaves==列挙」は **Node エンジンの
run67on66 については誤り**。公刊 run67on66.jsonl の leaves 総和は
5,485,513 で、列挙総和 37,332,936 の 14.7% にすぎない
（per-case で node-leaves ≤ xr2 は 71/71 成立・枝刈り許容性は OK）。
leaves==enumeration が成立するのは x/y 枝刈りなしの Python vantage 側のみ
（構成上自明）。m=67-on-67（K2550/K2551）を指していた可能性もあるが、
文脈上 run67on66 を指すと読めるため erratum 候補として記録する。
closed/cyclic・閉包主張には無影響。

## 再現コマンド

```sh
# 第 3 実装（要: K2555 kit の output/ を相対参照）
python3 scripts/xr66_third.py output/census66.json output/run67on66.jsonl
# 変異（スクラッチコピーに下記単行差分を適用後）
node mut/engine-X.js run67on66 --out /tmp/mutX.jsonl
node mut/engine-C.js controls
```

## エピステミック状態

- 11×11 空盤の勝敗は **UNKNOWN（不変）**。verdicts 不消費。
- 本 kit は K2555 の検証のみ。maxCircle(66) = 66 か 65 以下かは
  K2556（m=66 grind）次第で本 kit では決まらない。
