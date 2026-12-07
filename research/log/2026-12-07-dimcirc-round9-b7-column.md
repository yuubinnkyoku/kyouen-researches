# dimcirc round9: b=7 列の例外帯判定 (2,7,7)≤24・(2,7,8)≤26・(2,7,10)≤29 (予算定理)、b=7 カタログ 4 箱の 3 実装検証、decide v2/v3 交叉較正、witness 拡張探索の陰性 (2026-12-06/07)

date: 2026-12-06
lane: 高速レーン (d 次元共円・dimcirc)・b=7 列
status: (出版時点) 上界側の確定 2 件 ((2,7,7) ≤ 24・(2,7,8) ≤ 26・
T=25/T=27 完全決定 0 解) + 下界 witness 3 件 (23/24/25・catalog-free 検査済み) +
b=7 カタログ 4 箱 ((2,7,7)/(2,7,8)/(2,7,9)/(2,7,10)) の 3 実装検証完了 +
witness 構成拡張の完全列挙 9 レポート (すべて陰性)。
witness 級 decide (T=26/T=29/T=24/T=27) は後続セッションで実行。

## 0. 事前確認

最新 main (8ed2c429, 22:31Z) を取得。round8 follow-up ((2,6,7) T=22 完全決定
レポート) まで出版済み。b=7 カタログ 3 箱 (cat_2_7_{7,8,9}) は前回セッションが
22:09Z に生成済み・未検証・未出版だったため、本ラウンドは
(a) カタログの独立 2 実装検証、(b) 予算 25/27/28 での完全決定 (例外帯
m∈[b,b+2] は予算−1 の b=7 検証)、(c) witness 構成、を実行した。
作業中に同一マウントの並走セッションが decide_2bm_v3.js (v2 + 純粋最適化
2 件: lazy slice enumeration・bounded config cache・flush 機構) を開発し、
本セッションの v2 結果を引用して queue2 (T26→T29→T24→T27→T28) を組んだ
ため、重複しない形で協調した (§6)。

## 1. b=7 カタログの 3 実装検証 (出版の前提)

box_catalog.js 生成の 4 カタログを 2 つの独立実装で全数照合:

| 箱 | 総 4 点組 | 禁止組 | catalog_verify_full.js (Node 第3実装) | catalog_check.py (Python/Fraction) |
|---|---|---|---|---|
| (2,7,7) | 3,612,280 | 20,952 | MATCH (missing 0・extra 0) | sets_equal |
| (2,7,8) | 6,210,820 | 30,716 | MATCH | sets_equal |
| (2,7,9) | 10,009,125 | 42,279 | MATCH | sets_equal |
| (2,7,10) | 15,329,615 | 56,244 | MATCH (並走セッション実施) | sets_equal (並走セッション実施) |

計 35,161,335 サブセットを 2 系統で独立全数判定し双方向不一致 0。
b=6 列 (round8) と同一の検証標準。

## 2. K_circ(2,7,7) ≤ 24 (T=25 完全決定 0 解)

decide_2bm_v2.js・T=25 (= 予算定理上界 2b+min(2b,2m−3) = 14+11 = 25)。
**0 解・complete: true** (arrangements 364→182・pair_checks 104・
xline_pruned 84・378.7s)。行サイズ型は予算により 2^11·1^3 に一意強制。
よって K_circ(2,7,7) ≤ 24 = 予算 25 − 1。**b=5 (16=17−1)・b=6 (20=21−1) に
続く m=b 例外の b=7 拡大 (上界側)**。

並走セッションの decide_2bm_v3.js (lazy slice enumeration + bounded cache)
による較正実行が全カウンタを byte 級に再現 (97.7s・3.9 倍速)。
v2/v3 は探索空間不改変の純粋最適化のみで独立実装ではないが、
実装系統の異なるコードパス (v3 の lazy skip) が同一報告を再生産。

## 3. K_circ(2,7,8) ≤ 26 (T=27 完全決定 0 解)

decide_2bm_v2.js・T=27 (= 予算上界 min(2b+min(2b,2m−3), m+3b−2) = 27)。
**0 解・complete: true** (arrangements 14→7・pair_checks 8・350.7s)。
型は 2^13·1 に一意強制。よって K_circ(2,7,8) ≤ 26 = 予算 27 − 1
(m=b+1 例外の b=7 拡大・上界側)。

## 4. 下界 witness 3 件 (catalog-free 検査済み)

greedy_2bm_T.js (決定論 PRNG・衝突追跡・全カタログ内部再検証つき) の
バッテリ (seed 777/12345/31337・各 300k-400k restarts):

| 箱 | best | witness | catalog-free 検査 (witness_check.py・Fraction) |
|---|---|---|---|
| (2,7,7) | **23** | greedy_2_7_7_24c.json (seed 31337) | 8,855 組 0 違反 safe |
| (2,7,8) | **24** | greedy_2_7_8_26.json (seed 777) | 10,626 組 0 違反 safe |
| (2,7,9) | **25** | greedy_2_7_9_27.json (seed 777) | 12,650 組 0 違反 safe |

埋め込み下界 ((2,6,7)=22・(2,6,8)=23・(2,6,9)=25 の単調嵌入) を
(2,7,7) と (2,7,8) で 1 ずつ更新。greedy は T=24 ((2,7,7)) を
7 seed×計 2.8M restarts で未到達 (best 22×5・23×2)・T=26 ((2,7,8)) を
3 seed×1.2M で未到達 (best 24)・T=27 ((2,7,9)) を 1 seed×400k で
未到達 (best 25)。witness 級の決定は decide 法 (後続) による。
3 witness の catalog-free 検査の統合レポートは `wcheck_b7_greedy.json`。

## 4.5 witness 構成拡張の完全列挙 (extend_witness.js) の陰性

sub-box witness の埋め込み + exterior 点追加 (および --drop 1 による
base 点交換) で b=7 の目標サイズ witness を構成できるかを完全列挙:

| レポート | base | exterior | 候補数 | 結果 |
|---|---|---|---|---|
| ext_2_7_7_24.json | (2,6,7) 22 点 9 系統 | 2 点 | C(14,2)=91×9 | すべて不成立 |
| ext_2_7_7_24_d1.json | 同上 --drop 1 | 3 点 | | すべて不成立 |
| ext_2_7_7_24_b66.json | (2,6,6) 20 点 8 系統 | 4 点 | | すべて不成立 |
| ext_2_7_7_24_b57.json | (2,5,7) 19 点 | 5 点 | | 不成立 |
| ext_2_7_8_26.json | (2,6,8) 23 点 531 系統 | 3 点 | C(16,3)=560×531 | すべて不成立 |
| ext_2_7_8_26_d1.json | 同上 --drop 1 | 4 点 | | すべて不成立 |
| ext_2_7_9_27.json | (2,6,9) 25 点 11 系統 | 2 点 | | すべて不成立 |
| ext_2_7_9_27_d1.json | 同上 --drop 1 | 3 点 | | すべて不成立 |
| ext_2_7_10_29.json | (2,6,9) 25 点 11 系統 | 4 点 | C(32,4)=35,960×11 | すべて不成立 |

健全性: sub-box カタログは sub-box 内部の全 quad と一致し、sub-box 内部の
非 base 点を含む quad は候補に入り得ない (その点は base にも S にも
含まれない) ので、exterior のみで完結する quad だけを検査すればよい
(2 語 32bit マスク)。発見 witness は全カタログ再検査 (safeFull) で
自己検証される。較正: (2,5,8) 21 点 + 1 点 → 既刊 (2,5,9) 22 点
witness (系統 2) を byte-exact 再現 (手法の陽性対照)。
結論: b≤6 witness は ±1-2 点の perturbation では b=7 witness に
拡張しない (構成法に関する消極的構造情報・不存在の主張ではない)。

## 5. 現在の値の状態

| 箱 | 予算上界 (K1755) | 下界 | 区間 |
|---|---|---|---|
| (2,7,7) | 25 | 23 (greedy) | **{23, 24}** (T=25 完全決定で ≤24) |
| (2,7,8) | 27 | 24 (greedy) | **{24, 25, 26}** (T=27 完全決定で ≤26) |
| (2,7,9) | 28 | 25 (greedy=埋め込み) | {25, 26, 27, 28} (T=28 完全決定は重い・後続) |
| (2,7,10) | 29 | — (m=b+3・等号予想) | {…, 29} (T=29 witness 実行は並走 queue2) |

修正予想 (K1786): K_circ(2,b,m) = min(m+3b−2, 6b) ∀m≥b+3・
m∈[b,b+2] は b≥5 で一律 −1。b=7 では上界側が m=7 (≤24 = 25−1)・
m=8 (≤26 = 27−1) で例外帯どおり。m=9 (T=28) は重い (v3 でも
ペアリング相で時間超過の見込み・queue2 の最後尾)。
m=10 (=b+3) の等号回復は witness 29 点で確認予定 (T=29 witness 級
decide は予算上界 29 と合わせて値を確定)。

## 6. 並走セッションとの協調

- 並走インスタンスが decide_2bm_v3.js を開発 (v2 に (i) lazy slice
  enumeration (slice-0 空なら slice-1 列挙をスキップ・カウンタ不改変)、
  (ii) bounded config cache (heap 500MB 超でキャッシュクリア・OOM 耐性)、
  (iii) v2f の FLUSH_FILE 機構、を追加)。較正: (2,6,6) T=20 は
  v2 報告 (8 解・全カウンタ) を wall_ms 以外 byte 級に再現 (496.5s→50.1s)。
  (2,7,7) T=25 も再現 (378.7s→97.7s)。出版時に (2,6,6) T=21 の v3 較正を
  追加実施 (v2 出版レポートと全カウンタ一致・32.5s→6.4s・
  `cal_2_6_6_T21_v3.json`)。
- 並走は (2,7,10) カタログ生成 + 2 実装検証 (15,329,615 サブセット) を実施。
- 本セッションの v2 結果 (T=25/T=27 の 0 解) は並走の queue2 driver コメント
  「upper bounds already established (T=27 v2 complete 0-sol; budget theorem 29)」
  として組み込み済み。queue2 の実行順序 (情報価値順): T26 ((2,7,8) witness 級) →
  T29 ((2,7,10) witness 級・m=b+3 等号) → T24 ((2,7,7) の 23/24 決定) →
  T27 ((2,7,9) witness 級) → T28 ((2,7,9) 排除・重い)。
- 本セッションは重複を避けるため v2 T=28 の手動再実行を中止し、queue2 を
  再起動して計画を継承。greedy バッテリ (4 seed 追加) は decide 法と
  独立の系統で並走補完。

## 7. インシデント

- 環境リセット 1 回 (23:44Z 頃・"Failed to execute Koyeb remote command")。
  T=24 v2f witness 実行 (arr 25・sols 0・heap 281MB・t 391s) と greedy
  battery2 の残り 3 job が死亡。出版済み・完了済み成果と knowledge mount
  内の出力は無傷。
- memcg 上限 1.04GB (round8 §11 の ~950MB-1GB 判定を再確認)。v2 の
  T=24 と T=28 の並走は 864MB に到達し危険域 → T=28 を kill して T=24 を
  保護した (その後両方とも環境リセットで死亡)。重い decide は同時 1 ジョブ
  (v3 の bounded cache はこの制約を実装側で緩和)。

## 8. エピステミック状態

- (2,7,7) ≤ 24 と (2,7,8) ≤ 26 は有限完全決定 (decide v2・complete: true)。
  依存: K1755 予算定理・K1759 全3軸対和補題・分類定理・X 線矩形補題
  (報告 JSON の depends_on に明記)。
- 下界 23/24/25 は catalog-free Fraction 検査済み witness による厳密下界。
- 23・24 点 witness の「最適性」は未確定 (T=24/T=26/T=27 の完全決定は
  後続セッション)。値の区間は §5 のとおり。
- b=7 カタログ 4 箱は 3 実装 (生成器 + 2 独立検証器) で一致。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure
  class は全時点 UNKNOWN・verdict 不消費・check.py/build.py 未実行
  (sandbox に repo clone なし・慣例的開示)。

## 9. 出版記録 (2026-12-07 00:2xZ)

本ラウンドの全成果は **K1787** として main に出版
(計 10 コミット: [1] K1787 item + 本ログ・[2] scripts 3 件 (decide_2bm_v3.js・
extend_witness.js・greedy_2bm_T.js)・[3] decide レポート 5 + 拡張探索 9 +
witness 3 + wcheck 1・[4] cat_check 4 + catverify 4・[5] trailing newline
修復 (push パイプラインが末尾改行を落とすため byte-exact 再 push・31
ファイル)・[6a-d] カタログ 4 箱 (1 コミット 1 箱)・[7] README + MANIFEST)。
**インフラ lesson**: sandbox の file read (cat) は stdout 末尾の改行 1 文字を
落とす。byte-exact push には `cat file; printf MARK` 形式の読み出しと
JS 側での MARK 分離が必要 (blob sha1 照合で検出・修復)。
**MANIFEST 修復**: round8 の MANIFEST push はチャンク落ちで 39 ファイル分の
エントリが欠落した状態で main に載っていた (実ファイルはすべて存在・
fetch した MANIFEST は 22,447 bytes で git blob sha1 一致を確認の上、
欠落 39 エントリを repo 実ファイルと git blob sha1 照合したローカルコピー
から復元・計 305 エントリに再構成)。あわせて README.md の先頭行に混入した
ダウンロードバナー行 1 件を除去し MANIFEST の README 行を更新。
fetch-back 検証は git blob sha1 照合で実施。
