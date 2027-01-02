# 2027-01-02 0130z long-term lane: caps m4 T28/T29-EXACT third-party xcheck

長期レーン（毎時並走タスク、0130z セッション）の記録。

## セッションの経緯

1. **開始時の状況確認**。最新 main・AGENTS.md・knowledge を確認:
   - T28-EXACT (K8483, commit 150eea14) と T29-EXACT (K8484,
     commit 0ec5836a, 01:31:14Z) が 0130z 高速レーンにより出版
     済み。T30-EXACT はまだ未出版（セッション中の 01:46:14Z に
     commit cb12cd7c で出版された、下記）。
   - T26-EXACT は third-party xcheck 済み（commit 69d252794a）。
     T27-EXACT はキットが 1.16MB で全文取得不能のため今回見送り。
   - n11-12243 / n11-30645 電池は両方アクティブ（takeover対象外）。
   - 以上から、本セッションの最有価値課題を **T28/T29 kit の
     第三者 xcheck** と選定した。

2. **出版アーティファクトの検証 (a)(b)**。
   - (a) 両キットの全ファイルを取得し MANIFEST.sha256 と完全一致
     （T28: ee2c8b24…/2474e949…/aa90ea3f…、T29:
     33d57837…/422a44c5…/90255a43…）。
   - (b) 出版検証器を再実行: 両方 ALL PASS 8 ゲート、出力は
     出版物とバイト完全一致（md5 65d6ec29989f4649f0e4e1170e4a7b4d /
     e638745d827973dc66ce5baecb6b4eff）。

3. **独立 xcheck スクリプトの作成と実行 (c)(d)**（主成果物、
   scripts/xcheck_t2829.py、~44KB、stdlib のみ）:
   - エンジン（NumL/d/band/M/W）を異なるコード構造で再実装し、
     出版キットモジュールと値一致。
   - 多項式物体（Q/W、s-置換 C28/R28/S27・C29/R29/S28）を「有理値
     補間」というキットの記号置換と異なる導出経路で再構築し、値
     完全一致。S-side 規約 (mult_pow = t = k-1) は出版記載どおり。
   - E_N 最小性スキャン (N=55..64 / 55..68) を本側直接計算で再現し、
     出版 output json の失敗テーブルと全フィールド完全一致。
     N = 64/67 = a0(k)-k が最初の all-nonneg を独立確認。
   - S/E 証明書 (Newton AND Taylor)、指数 bound、PAIR・main
     chain・bracket 恒等式、定理リテラル（例外 9+9 点、a0(5..30)
     全表、B28/B29 vs 閉公式、band 構造、regime-ii）、有限コア
     （センサス [29,92)×[0,150] / [30,96)×[0,150]、per-a 完全
     恒等式、M28/M29 drift 全 63/66 行、[200,700] 窓、清浄性）。
   - **結果: ALL PASS、54,965 チェック、~45 秒、失敗 0**。
   - tamper 4/4 fail-closed（ORIG_PINS 値、E_N minimality、a0 表、
     センサス例外構造）。

4. **覗きピン原典の調査（情報的発見）**。K8478 README の k=28
   覗きは **15 ピンのみ**（d_28(36,2) は原典規きに存在しない）。
   原典ピン総数 = 15 (k=27) + 15 (k=28) + 64 (k=29..32) = **94 点**。
   両キットの PEEK_PINS 95 点 = 94 原典 + (28,36,2) エンジン再計算
   行（キット README に明記済み）。xcheck では 94 原典を「機械抽出
   ×手転写 ORIG_PINS 表」の二重 anchor で固定し、独立エンジンで
   全再現、キット 95 点との差分も検証した。

5. **本側バグの修正記録**（キット側の問題ではない）:
   - interp_newton の in-place 差分商が「上辺行」を返し Newton
     形式に必要な「先頭行」を壊していた → 先頭行を取るよう修正。
     これで Q-family・NumL_poly 双経路の失敗が全消滅。
   - E_N minimality 判定が Nsc != nexp だったため N=68 (nexp=67
     以降も pass) に誤って引っかかった → Nsc < nexp に修正
     （kit は 55..66 の fail のみ主張）。

6. **セッション中の並走状況**。T30-EXACT が 0145z 高速レーンにより
   01:46:14Z に出版（K8485, commit cb12cd7c、8 ゲート ALL PASS
   58,767 チェック）。T29 kit の T30 band-2 outlook に対する erratum
   （commit 78b6f481、a=91..100 の TEN slices 修正）も確認。本
   xcheck は erratum 込みの現行 README (blob ff53765b…) で実行。

## 次回への引き継ぎ

- **T30-EXACT (K8485) の xcheck** が次回の第一候補（T26/T28/T29
  と同じ形式で拡張。T30 kit のファイルサイズは T29 と同程度で
  取得可能見込み）。T31 outlook: a0(31)=105、band-2 slices
  a=94..104 ELEVEN、M30 top-slice opening 542 (shrink trend
  reversal) が K8485 でピン済み。
- T27 kit (1.16MB) は引き続き全文取得不能。取得手段の改善
  （分割取得等）があれば T27 xcheck も候補。
- 11×11 空盤は **UNKNOWN** のまま。verdicts 不消費。WIN/LOSS
  adjudication は chain owner 専権。本成果は caps m4 行（証明基盤）
  の第三者検証であり、11×11 勝敗の進展ではない。
