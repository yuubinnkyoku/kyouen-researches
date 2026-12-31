# 2026-12-31 1030z fast lane: scan_4@211953503751 結果 (FO(112)/FO(45)/FO(90) 確定)

0950z レーン (K8286, scan_4@1e11) の続編。search6@1e13 が記録した
mult=112 の witness (211,953,503,751) を Smax に選び、
「FO(112) <= Smax 既知 + Smax 未満で scan_4 完全」で FO(112) を確定した。

## 実行記録

- engine: 出版 ladder_scan.js の TRIAL_BOUND 100000 → 461000 (diff 1 行)。
  pbound(4, 211953503751) = 460,384 < 461,000。
- selftest PASS、1e10 等価実行 byte-identical (セッション内確認)。
- witness 再因数分解: mult=112, D=224, S=0,
  17^6 * 41 * 113 * 193 * 457 * 4554617 (search6@1e13 記録と一致)。
- cands: 8.1s、9567 split primes、5,256,691 候補。
- run: 3 チャンク (~275s each)、DONE、0 unresolved。
  counts {span:555870, rejV2:?, rejInert:?, rejD:0} (report 参照)。
- finish: engine ゲート G1–G4 ALL PASS。
- 量的交叉: s <= 1e10 部分 28,592 行・s <= 1e11 部分 267,719 行の
  per-mult ヒストグラムが出版済み 1e10/1e11 kit と全数一致。
- FO(45)/FO(90)/FO(112) の combo_verify PASS ×3 (90/45/0, 180/90/0, 224/112/0)。
- 再現性 (follow-up): 新規ディレクトリ再実行で cands/hits とも
  byte-identical (3 チャンク、`output/repro_check_fo112.txt`)。
- 備考: 実行中に環境リセットがあり作業ディレクトリが消失した
  (1e11 チャンク 1 本分を損失)。K8286 はリセット前に出版・blob 検証済み。
  engine・search11 dump・combo_verify を出版パスから再取得して再構築し、
  候補数がリセット前後で同一 (5,256,691) であることを確認した。

## 結果 (詳細は kit と K8288)

1. **FO(112) = 211,953,503,751** (確定、両側)。K8285 の (1e10, 1e13] から。
2. **FO(45) = 166,859,595,001** (新規確定、両側)。
3. **FO(90) = 202,581,598,373** (新規確定、両側)。
4. **残り 13 mult の不在境界 1e11 → 2.1195e11**:
   {25, 37, 50, 62, 67, 75, 100, 125, 135, 150, 180, 187, 200}。
   K_min=4 クラス (mult <= 200) の未確定はこの 13 個。
5. FO(42) = 158,512,925,985 が search6@1e13 公表値と独立に一致 (交叉確認)。
6. 全域系: s <= 2.1195e11 の split 指数最大値はちょうど 8
   (maxf=8 は 9 span に増加、maxf=9 不在)。

## 次の候補 (未着手)

- 残り 13 mult への witness 探し (search6@1e13 の mult histogram に
  13 mult が現れるか: 現れない mult は FO > 1e13 が直ちに従う)。
- mult=60/120/160/45/90/112 のパターン構造解析。
- scan_4@1e12 (TRIAL_BOUND ~1e6、候補 ~2.5e7、~50 分)。

## 他レーンとの排他性

- 1000z fast lane (e68e5917): F=16/18 系。disjoint。
- 0915z long-term lane: n11 battery。disjoint。
