# 長期レーン 0635z: n=65 whale case スライス検証完済（K2562 検証負債解消）+ m=65-on-65 grind groundwork（K2564）

- 日時: 2026-12-17 0635z（開始時 HEAD 0de3c38b・0435z K2562 出版直後）
- レーン: 長期レーン（11×11 弱解決・証明基盤）
- 結論: **K2562 の大物 2 ケース（k3 idx 153・k2 idx 421）の独立検証をスライス粒度で完済**（0435z 次回レジューム①②）。**m=65-on-65 grind の設計定数とワークロード・センサスを確定**（同③・K2564）。**11×11 空盤は UNKNOWN（不変）**。verdicts 不消費。

## 成果 1: whale case スライス検証（0435z 最優先レジュームの完済）

- 偏差点分解（first-deviation partition）: deviate@d = prefix [1]*d+[0]（d=0..149）+ chain = [1]*150。両 whale は extras=[] のため nF=216・need=66・nE=150。
- エンジン側: 公刊 n65_closure.js に slice66on65 モードを追加したスクラッチ拡張 slice65.js（runCasePruned の公刊 forcePrefix を使用）。空 prefix 単発実行が公刊レコードと nodes 含め完全一致（421: 566,827,278/6,691,460/0/1,888,606,399）。--devall で 151 スライス表を生成し Σ deviate = 公刊 total（両 idx・leaves/closed/cyclic すべて）。
- 検証器側: 公刊 xr65_verify.py を verbatim import するドライバで全 151 スライスを再実行（resume 式・コスト推定つきウィンドウ分割）。**151/151 × 2 ケース per-slice 完全一致**。Σ deviate = 公刊 total と厳密一致（153: 119,753,757/1,319,600/0・421: 566,827,278/6,691,460/0）。Fraction 外接円監査 632/632。検証器実行計約 6 分（2.02M nodes/s 実測）。
- **構造的発見（0435z 記録の訂正）**: chain leaf（d=150）は非スライス実行では重心枝刈り（x/y 範囲）で到達前に刈られ、公刊 total には含まれない。0435z の "total=Σ_d deviate@d+chain leaf" は chain leaf の扱いが不正確で、正しくは total=Σ deviate@d（chain leaf はスライスモードの prefix 適用が枝刈り検査を素通りするためだけに数えられる）。これで K2562 の X2 はキャンペーン 1,009 割当全体が第三者検証済み（e≤1e9 の 1,007 + whale 2）。
- kit: `research/experiments/circle-65-whale-slices-0635z-20261217/`（README・MANIFEST・scripts 2・output 5）。

## 成果 2: m=65-on-65 grind groundwork（K2564・0435z レジューム③）

- 設計定数（grind65_precompute.js = 公刊エンジンのスクラッチ拡張・buildPrimitives(20) は接頭和不変を P(65..70) アンカー assert が保証）:
  - **P(64) = 238,546,349,125,276**・Lmax = BUD_2(65) − P(64) = **16,282,082,247,273** → ドメイン **l²≤265・504 要素**（境界 clean・逆元閉）
  - **0435z 予想の訂正**: 「Lmax=14.45e12→len²≤205相当」は 66盤 Lmax66B との混同
  - 窓幅 9,279,561,724,977/9,865,346,038,702/10,451,130,352,428（k4/3/2）・t構造 840/1,169/1,655・割当 **565,278**（k4 96,554/k3 172,775/k2 295,949）
- ワークロード・センサス（全 565,278 割当・5 ページ 173 秒・決定性確認）: **総列挙 4,218,855,878,118,032**・zero 8,056・[1,1e6) 493,106・[1e6,1e9) 56,674・[1e9,1e12) 7,209・**≥1e12 233 割当（92.91%）**・最大 idx 269,329（k=2・extras=[]）= 1,029,816,560,841,112（24.4% 単独）
- **戦略的結論**: 実測 155M 列挙/秒換算で直接グラインドは**約 315 日/1コア**（m=66-on-66 の約 29 倍）。whale 層が支配的なため、grind 着手には構造的改善（whale 枝刈り強化・対称性圧縮・forcePrefix スライス設計）が先決。
- 独立 Python xr6565_xcheck.py（自前原始表・エンジンとコード非共有）: 全定数・t構造数・割当数一致・XR2 サンプル **32/32 厳密一致**（whale 3 種含む）。
- kit: `research/experiments/circle-65-m65-grind-groundwork-0635z-20261217/`（README・MANIFEST・REGENERABLE・scripts 2・output 3）。全 565,278 行表（16MB）は sha256 8df102ba… を記録し kit 外（REGENERABLE.md に再生成コマンド）。

## 実装修正・開示

- grind65_precompute.js の census65on65 モード初版に `+args[ai+1]`（`bi` の誤り）タイポがあり to=0 で全行 skip——デバッグ print で特定し修正。出版前に発見・影響なし（他モードは公刊コードの正しい `args[bi+1]` を使用）。
- slice_verify_driver.py 初版はウィンドウ打ち切りをスライス間のみで判定し d=128（204M nodes・約107秒）起動で bash 300 秒上限を超過——エンジンの per-slice nodes からのコスト推定つき判定に変更し以降超過なし。

## 技術 lesson

- 偏差点分解は「巨大ケースの resume」だけでなく「per-slice 交叉検証」に使える: エンジンは 1 スライス 17 秒で表を作れるため、検証器の全スライス再実行と per-slice 比較が可能（総和一致より強い）。
- 公刊 Python 検証器の実速度は約 2M nodes/s（Python 3.12・closure_indep の sort-based suffix tables は setup 含め軽量）。1.89G nodes の whale も約 6 分で検証可能。
- m=66-on-66 との比較で grind の重さは「窓幅 × ドメイン」の組合せ爆発で決まる: 窓 1.2 倍・ドメイン 1.21 倍（504/416）で総列挙 29 倍。
- buildPrimitives の R 拡張は接頭和の純追加なので P(m) アンカー assert が拡張の健全性を自動検証する（rmax=15→20 で確認）。

## エピステミック状態

- K2562（maxCircle(65) ≤ 65）: 大物含めキャンペーン全体が第三者検証済みになった（X0/X1 全件・X2 1,009/1,009 相当）。
- K2564: 設計定数とワークロードの有限計算。**maxCircle(65) ≤ 64 は open**（grind 未着手）。
- **11×11 空盤は UNKNOWN（不変）**。verdicts 不消費。check.py/build.py 未実施（repo checkout なし・慣例開示）。PC 到達不可（scheduled task）。

## 次回レジューム

1. **K2556 バッチ2再開**（0425z 引き継ぎ・公刊 2,183/9,733 割当から resume・残り約 7,550 割当・約11ウィンドウ）。各2〜3ウィンドウ毎に累積 compact 表を push して進捗保護。
2. m=65-on-65 whale 233 割当の構造解析（extras=[] の 3 割当の幾何・対称性による割当圧縮の可能性・forcePrefix スライス設計）——grind 着手前の構造的改善。
3. idx 153/421 のスライス表自体の第三者検証（本セッションはエンジン拡張と公刊検証器の2 vantage。3つ目の独立実装があれば更に強い）。

## 並走状況

- 開始時 HEAD 0de3c38b（0435z 長期レーン・K2562 出版）。0425z 長期レーンは K2556 バッチ2部分完了（2,183/9,733）で終了、バッチ2の resume は次回（上記レジューム1）。push 前に最新 main を再取得して競合確認。
