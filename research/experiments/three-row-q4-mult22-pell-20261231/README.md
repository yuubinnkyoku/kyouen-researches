# three-row q=4: mult=22 初出 7.04e13（36 span ≤ 1e15）、Pell 家族 16 メンバー構造検証、mult=40 候補（2026-12-31 0330z fast lane 継続）

前レーン（K8273、mult=17 初出）で残った「初出不明の最小 mult」22 の初出を
網羅走査で確定し、さらに 1e15 まで全数走査で 36 span の全数リストを確定した。
あわせて Pell 家族（K8274 帰結の実現例）16 メンバーすべてを構成的に検証し、
mult=121/364/1093/9841/40 の初出上界を確立した。

## 主結果

1. **mult=22 の初出: s\* = 70399707668469**（≈7.04e13、構成的検証済み）。
   - s\*²+8 = 17¹⁰·75337·32632036313
     （両素数とも ≡ 1 mod 8、MR 12 底の決定的範囲 < 3.317e24 内）。
   - D = (10+1)(1+1)(1+1) = 44、S = 0（指数 10 が奇数側）→
     mult = (44−0)/2 = 22。パターン {10,1,1}。
   - 構成的検証（combo_verify_big.js、K8273 kit G4 と同一基準）PASS:
     combos=44=D、hits=22=mult、selfConj=0=S、正準方程式
     a2(s−a2) = 2a1(s−a1)+2 を BigInt 全解検証、22 解は互いに相異なり
     境界 a1 ≥ 0、1 ≤ a2 < s/2 を満たす。
2. **mult=22 span は 1e15 以下に 36 個**、すべて構成的検証済み
   （6 s-cell 合計 ~750 秒）。すべて {10,1,1} パターン・17^10 進行:
   - 1e14 以下 4 個: 70399707668469 = 17¹⁰·75337·32632036313、
     74751853163859 = 17¹⁰·6179113·448568297、
     86847816566553 = 17¹⁰·1371217·2728490249、
     98943779969247 = 17¹⁰·232073·20924889121
   - (1e14, 1e15] に 32 個（全リストは output/mult22_spans_1e15.json）。
     例: 106687597876551 = 17¹⁰·1480001·3814842841、
     122815549080143 = 3²·17¹⁰·1140289·729054593、
     471902651552312 = 2³·3²·17¹⁰·281·5459800890889、
     994045071768603 = 17¹⁰·97·5053022185201889。
   - 36 個すべて独立検証 PASS: 積検証 (Πp^e = s²+8)、全素数 MR 12 底
     （決定的範囲 < 3.317e24 内、最大 cofactor 5.05e15）、K8269 閉形式で
     mult=22/D=44/S=0、構造検証 combos=44/hits=22/selfConj=0。
3. **s\* 未満の不在は完全**（標本でない、初出定理）:
   mult=22 ⟺ (D,S) ∈ {(44,0),(45,1)} ⟺ 8 パターン
   {44},{14,2},{8,4},{4,2,2}（D=45）/ {43},{21,1},{10,3},{10,1,1}（D=44）。
   8 パターンすべてを Smax = 1e15 まで網羅走査し hits = 0（1e13、11.5 秒）
   → 4 hits（1e14）→ 36 hits（1e15）。棄却はすべて不在に対して健全
   （下記手法）。
   - {4,2,2}: 2-prime walk（p⁴q²、split q ≤ 1e5）+ 第 3 素数 r は
     小素数パス（r ≤ 10⁴）または cofactor 平方テスト（r > 10⁴）。
     平方テストの健全性: D_partial は 15 の倍数で 15 ∤ 44（D=44 到達不能を
     含意）、D=45 側は cofactor 指数が全偶数 ⇒ 平方。p=17 の qcap
     （1e13: 1.86e5、1e14: 5.88e5）が sieveB を超える取りこぼしを
     発見し sieveB に qcap17 を組み込んで再実行（結果不変、hits=4 のまま）。
   - {10,3},{10,1,1}: p¹⁰ walk + cofactor 完全因数分解（rho+MR）。
     健全性: D_partial ≥ 11 は 44 に到達しうるため平方棄却不可、全段階 rho。
   - {8,4},{14,2},{21,1},{43},{44}: これらの Smax では root check のみ
     （M > Smax で候補なし、p^43/p^44 ≤ Nmax は split p ≥ 17 で不可能）。
   - **エンジン v2（1e15 対応、1e14 では無操作）**: (i) {14,2} の q 上限
     isqrt(Nmax/17^14) が qcap17 を超える（Smax ≥ 1e15 で 2.44e6 > 1.86e6）
     ため sieveB に QB14 を追加、(ii) q > 1e5 ループで M ≤ Smax の場合は
     root check でなく walk（Smax ≥ 8.4e14 で p=17, q ∈ (1e5, 1.0945e5] に
     発現）、(iii) s-cell 分割 (smin, Sbound): 全セルが同一のペア集合を
     見るよう sieveB/Nmax/p 上限を Sbound で計算、(iv) 診断用 raw Set を
     除去（12M members で OOM）。1e14 フル走査の完全再現
     （members46/steps46/roots46/hits 全一致）と 1e14 での s-cell 分割検証
     （hits 0+4 = 4、stats 差 1043 は既知の良性 root-check 二重計上）で
     検証済み (output/mult22_scan_v2_regression.txt)。
4. **Pell 家族 16 メンバー全構造検証 PASS**（pell_span_verify.js）:
   k ∈ {18,30,34,36,42,45,46,48,50,51,54,55,56,57,58,60} の各 s_k について
   W_k を完全因数分解（trial+rho+MR、積検証付き）し、 combos=D、
   hits=mult、selfConj=1=S を確認。mult 値の内訳:
   - mult=40: k=18 (s=8.52e13), k=51 (1.56e39), k=56 (1.05e40), k=57 (6.12e40)
   - mult=121: k=30 (1.31e23), k=42/45/46/48/55
   - mult=22: k=34 (1.51e26) — 成果 1 の s\* とは別 span（D=45/S=1 側）
   - mult=364: k=36 (5.13e24), k=58 (3.57e26)
   - mult=1093: k=50 (2.68e26), k=60 (1.21e46)
   - mult=9841: k=54 (3.09e35)
   これにより **mult=121 の初出 ≤ 1.31e23、mult=364 ≤ 5.13e24、
   mult=1093 ≤ 2.68e26、mult=9841 ≤ 3.09e35**（いずれも初出上界であって
   exact な初出確定ではない。K8270 の 1e13 全数探索との整合済み。
   最小 modulus 議論（例: mult=121 の {2,2,2,2,2} は最小 modulus
   ~1.9e17）による下側の不在拡大は次回レーン候補）。
5. **mult=40 候補の構造検証**: K8270 search6 候補
   s = 1464545488713 = 17⁹·73·3769·65737993（D=80、S=0）を構造検証 PASS
   （combos=80、hits=40、selfConj=0）→ **mult=40 の初出 ≤ 1.46e12**
   （ただし初出確定ではない: {4,1,1,1,1} パターンの 1.46e12 以下網羅が
   未実行、下記ブロッカー参照）。

## 手法

- mult22_scan.js: 8 パターンを超集合 walk で列挙し、メンバーごとに
  K8269 閉形式（factorS/multFromFac）で正確な mult を評価。
  Number 両精度（s ≤ 2^53、Smax ≤ 1e14 で安全）。棄却基準:
  D_partial > 45 即時棄却（D 単調増加）、inert 3 mod 8 素数の奇数指数
  ⇒ mult=0、D=45 側 walk の cofactor 非平方 ⇒ mult ≠ 22、
  p¹⁰ walk は cofactor 完全因数分解。
- 1e13 走査: split=4187、members46=724824、steps46=721794、
  roots46=5408344、hits=0（11.5 秒）。
  1e14 走査: split=12005、members46=7236890、steps46=7229736、
  roots46=15365354、hits=4（70.1 秒）。
- pell_span_verify.js: pell46.js の W_k 因数分解を再現し、各 s_k に
  対して combo_verify_big.js の verifySpanBig を実行（fac の指数は
  Number 型で渡す点に注意）。

## 検証ゲート（すべて PASS）

- G1: evaluateFull vs factorS/multFromFac、既知 11 span + 乱数 2000 件
  完全一致。G1b: 乱数 3000 件で false positive なし。
- G2（非自明、1e12 で実施）: {4,2,2} の 3-prime メンバー 316 件が
  2-prime raw walk の部分集合（miss=0、roundtrip 込み）。
  1e13/1e14 の in-file G2 は vacuous（3-prime メンバー 0）。
- G3/G3b: 2-prime walk メンバー 71774 件（1e12）の CRT roundtrip、
  p⁴ | s²+8 かつ q² | s²+8 を BigInt 再検証、fails=0。
- 構成的検証: 4 span（mult=22）+ 16 Pell メンバー + mult=40 候補、
  すべて combos=D、hits=mult、selfConj=S。
- セッション中に発見・修正したテスト側バグ: G2/G3b テストのインライン
  CRT で m1 の逆数べき所に a1 の逆数を計算していた（scan 本体は無関係、
  修正後 PASS）。{4,2,2} の p=17 qcap 取りこぼし（sieveB 組み込みで
  解決、結果不変）。verifySpanBig への fac 指数は Number 型必須。

## 次回ブロッカー（コスト解析付き）

- **mult=40 初出確定**は {4,1,1,1,1}（D=80）でブロック: 1.46e12 以下で
  ~6.2e7 walk steps、cofactor に奇数指数 split 素数が必須のため平方
  テスト不可、全段階 rho 必要（推定数時間）。
- **mult=121/364/1093/9841 の初出証明**は {2×j} 系パターンでブロック:
  根 check に 4/5-tuple 列挙（~4e10）が必要。
- **mult=22 の 1e16 延長**: 1e15 の ~10 倍（members ~720M、~2 時間、
  s-cell 20 分割 + 2^53 までの余裕あり）。

## ファイル

- `scripts/mult22_scan.js` — mult=22 網羅スキャンエンジン v2
  （gates / scan <Smax> [pmin] [pmax] [smin] [Sbound] / selftest）
- `scripts/pell_span_verify.js` — Pell メンバー構造検証
  （引数: k のカンマリスト）
- `scripts/first_occurrence.js` — K8270/mult17 kit から verbatim
  （分類器・Hensel・multFromFac の正本）
- `scripts/combo_verify_big.js` — 構成的検証 BigInt s 版（同 kit から verbatim）
- `scripts/pell46.js` — Pell 帰結の実装（同 kit から verbatim）
- `output/gates.txt` — G1/G1b/G2/G3 ログ（1e13/1e14、in-file）
- `output/gates_nonvacuous.txt` — G2/G3b の非自明版（1e12）
- `output/mult22_scan_1e13.txt` — 1e13 走査ログ（hits=0）
- `output/mult22_scan_1e14.txt` — 1e14 走査ログ（hits=4 + 構造検証 + JSON）
- `output/mult22_scan_1e15_cell1..6.txt` — 1e15 走査 6 s-cell ログ
  （hits 7+2+10+7+6+4、各構造検証付き）
- `output/mult22_spans_1e15.json` — 36 span の因数分解付き全数リスト
- `output/mult22_scan_v2_regression.txt` — v2 エンジンの 1e14 回帰・
  s-cell 分割検証ログ
- `output/pell_span_verify.txt` — Pell 16 メンバー検証ログ + JSON
- `output/mult40_candidate.txt` — mult=40 候補検証ログ

再現: `node scripts/mult22_scan.js gates`、
`node scripts/mult22_scan.js scan 10000000000000`（≈12 秒）、
`node scripts/mult22_scan.js scan 100000000000000`（≈70 秒）、
`node --max-old-space-size=2048 scripts/mult22_scan.js scan 166666666666666 0 Infinity 0 1000000000000000`
（1e15 cell 1、≈126 秒; 残りセルは smin を 166666666666666, 333333333333333,
500000000000000, 666666666666666, 833333333333333 に変えて実行）、
`node scripts/pell_span_verify.js 18,30,34,36,42,45,46,48,50,51,54,55,56,57,58,60`。

## 規約開示

- K 番号は仮番号（K8276–K8277、統合時に再採番）。
- verdicts 不消費、11×11 空盤 UNKNOWN 不変、WIN/LOSS 判定は
  chain-owner 専権。
- check.py / build.py は未実行（実行環境がユーザー PC に到達不能のため、
  AGENTS.md の開示規約に従い明記）。
- 素数判定: MR 12 底（決定的範囲 < 3.317e24、本 kit の全 cofactor は
  範囲内: 最大 cofactor は Pell k=54 の ~1e18 台および mult=22 span の
  ~2e10 台）。
- Number 両精度: s ≤ 2^53 の経路のみ厳密（Smax ≤ 1e15 で保証）。
- Pell メンバーの mult 値はすべて本 kit で構造検証済み（K8273 kit では
  「候補値」としていた 22/40/121/364/1093/9841 を検証確定に昇格）。
