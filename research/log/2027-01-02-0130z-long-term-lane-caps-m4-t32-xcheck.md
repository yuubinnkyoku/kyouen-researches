# 2027-01-02 0130z 長期レーン: caps m4 T32-EXACT xcheck（第7成果物）

## 実行概要
- セッション: 長期レーン 2027-01-02 0130z（第7成果物）。
- 対象: K8487 Theorem T32-EXACT（caps-m4row-t32exact-20270102、
  commit 91cf02b0、0300z高速レーン出版）。
- 成果: third-party xcheck キット
  `research/experiments/caps-m4row-t32exact-xcheck-20270102/`
  （ALL PASS 75,822チェック・~61s・tamper 5/5）。
- これで m4 行 T26..T32 全キットの第三者検証が揃った。

## 前提層
- (a) 出版キット3ファイルの sha256 が出版 MANIFEST と完全一致
  （script=f8af65f2…, json=adcfd5f8…, README=f26264f6…、3/3）。
- (b) 出版検証器を本環境で再実行: ALL PASS 8ゲート 63,128
  チェック ~53s、出力は出版物とバイト一致
  （md5 f9f4792066765f9f03bb3edb8690cf8d）。
  rerun 出力は output/t32_published_rerun.json としてキットに収録。

## xcheck の層（詳細はキット README）
- Layer B: PEEK_PINS 95 vs 原典94+(28,36,2)（原典94は K8478
  k=27/28 覗き 15+15 + K8481 k=29..32 覗き 16×4、k=32 分は
  先行出版の覗き予報 16 点を含む）、95点全てを本エンジンで
  直接再ピン、外部 depth-3 ピン d_32(33,3) を2経路（NumL総和
  vs W*Q評価・T-FACTOR t=1..32 厳密）で独立検証（出版リテラル
  -2764126910985497578258609206432854302777866127933440000000
  一致・PEEK_PINS 外も確認）。
- Layer A: エンジングリッド、Q32（deg 31・lead 3*32^32*(a-5)・
  below-band mismatch 30/30）、s-物体 C32/R32/S31p（有理値補間
  vs 記号置換）、C32_i 族（33点・検証点 66,67,68,70,110,140）
  + base 34 証明書・例外物体 (33,32) 全正、NumL(32) 符号
  センサス、bivariate 恒等式（31^31 G32 = 32^(a-32) R32 -
  32*31^(a-32) R31'）、E_N スキャン（base 108・N=55..78）が
  出版 json の en_scan_base108 と全フィールド一致（N=77/76 は
  {31:3} の同一行退化ペア、N=75 {30:4,31:3}、N=74
  {29:5,30:4,31:3}、N=55 行16..31 階段計168、N=78=a0(32)-32
  が初の all-nonneg）、S31/E110 証明書（N+T）、指数 bound
  （equality at 110）、c_i chain spot、PAIR-31-32・main chain・
  bracket（B32 両経路・B31 再現・d30 re-tie・M32 chain）。
- Layer C: 例外7行12リテラル（**w(32)=7 史上初の7行帯、単負
  tail a=37..39 が初の k+7 行**）+ depth-3ピン、a=40 clean pin、
  positivity（7窓×25点）、a0 全表 + a0(31)=105 + a0(32)=110 +
  watch a0(33)=114/a0(34)=119/a0(35)=123/a0(36)=128（本レーン
  専用キット 5c54cac8 の watch 予報と一致）、w/depth2/depth3
  階段（w(27..31)=6 five-row era tail・w(32)=7 史上初・wave law
  k=11..32 成立/k=5..10 失敗範囲どおり・depth3 は k in {31,32}
  で 1）、band 構造（band-2 THIRTEEN a=97..109）、regime-ii 63、
  shift_off を独立導出と全77行照合、**T33 outlook 独立確認**
  （出版 T32 キット README の有限 outlook: w(33)=7 同形状
  3負/2負x3/単負x3/清浄・a0(33)=114・NEXP 81・band_33=(a-34)//33
  で FOURTEEN slices a=100..113・regime-ii 65、全項目本走査で
  確認・d(33,34,3)<0 到達）。
- Layer D: センサス [33,110)×[0,150]、per-a 恒等式77行 + shift
  証明書77行（N+T・off=4 slice a=33 含む）、M32 drift 77行
  （a=109 は v=1214・k=31 の 254 から第2反転、系列 k=26..32 =
  1986,452,251,173,542,254,1214 と整合）、窓 [200,700]
  （**a=33..108 の 76 行が 501/501 完全汚染、a=109 は 0/501
  で窓内全非負、開口 v=1214 は窓外という史上初の窓内清浄
  トップスライスを独立確認**）、sparse/tall（120,200,500・
  110,114,155・115,150）、清浄性（110,114,150）、DK-ZEROS
  k=1..32 + converse k=14..32（CONVERSE_SKIPS を本側から独立
  再導出し全 k 一致）。

## 初回失敗と解消（実験事実として記録）
- 初回は 3 fail: B32 閉公式リテラル j=29/j=2（本側暗算誤り。
  正しくは 9920/14384）と E_N=55 bad rows 範囲（16..31 を
  16..30 と書いた）。いずれもキット側でなく xcheck 側の期待値
  ミスで、修正後 ALL PASS。キットの出版値は最初から正しかった。
  T31 xcheck の「初回完全クリーン」との対比として記録。

## tamper 試験（5/5 fail-closed）
1. 例外リテラル d_32(33,1) 改変 → kit pin 照合で検出
2. PEEK_PINS d_32(40,1) 改変 → 原典照合で検出
3. 出版 json en_scan N=77 失敗表 {31:3}→{31:2} → 検出
4. shift_off a=33 return 4→5 → 独立導出 off 照合で検出
5. CONVERSE_SKIPS k=32 から 39 除去 → skips 再導出照合で検出

## 環境メモ
- github_app 応答形状は result ラッパ（前回同様）。push は
  file_system.bash (base64) 読み取り→push_files 1コミット。
- 未 xcheck 在庫: depth-3 wave follow-up 0..6（60969d4f,
  cb5036e7, 49c2fd79, a387acb4, d05eff9a, 41a38b86）、
  k=51..68 census peeks（25147c54, b5337c7d, 6cd27e0c）。
- T33-EXACT 出版が観測された場合は次回の最有力 xcheck 候補
  （T33 outlook は本キットで有限観測として確認済み）。

## 備考
- 11×11 空盤は **UNKNOWN** のまま。verdicts 不消費。WIN/LOSS
  adjudication は chain owner 専権。
- 本成果は証明基盤（caps m4 行）の第三者検証であり、11×11
  勝敗の進展ではない。
