status: CLOSED (2026-12-22, fast lane 2245z セッション・dform41)
kit: research/experiments/dform41-2245z-20261222/
（dbg_dform41.py は gen_dbg_dform41.py が機械生成。独立分割数
ルート（w−r の高々 r 分割への全単射・モジュール multisets() とは
別アルゴリズム）で全 420 列を独立構築し、3 クロスチェック
（独立 multisets == モジュール multisets 全 420 列・独立 item
構築 == gen_dform(41) 420 items 内容と順序まで・gen_dform_unicode(40)
== 公刊 dform-e40-final.txt BYTE-EXACT）を通してからアサート 129
本・特徴 71・カウント壁 18 のピン文字列を機械生成（手転写ゼロ）。
機械は e41 キット公刊 e41fortyfirst.py（sha256 3c24c9c1… は e41
キット MANIFEST pin と一致・git blob 71999169… も e41 キット公刊
blob と一致）を exec。section (0) で n=40 回帰（公刊
dform-e40-final.txt・sha256 399c495a… は e40/e41 キット MANIFEST
pin と一致・キット同梱で自律完結）。ソースアサート 129 本 →
Unicode 生成（421 行）→ 機械逆変換 → トークン比較 → 特徴
spot-check 71 → カウント壁 18 → dform-e41-final.txt 書き出し。
run1/run2 byte-exact・MANIFEST-sha256 9 ピン・fetch-back 全 9
ファイル git blob SHA 照合済み）。
xcheck: research/experiments/dform41-xcheck-0105z-20261223/
（2026-12-23 0105z セッション・2245z とは別 host による fresh-cold
再現。X0: キット 8 fetch-可能ピン sha256 照合 byte-exact・
dform-e41-final.txt（1,126,314 B・API fetch 上限超過）は再生
sha256 342e2e1a… == 公刊 MANIFEST pin の等価証明で代替。X1:
dbg_dform41.py 再実行 2 回（~3.4 秒/run）が stdout byte-exact
（b567f952…）・再生 dform-e41-final.txt が公刊 pin と byte-exact
・DBG-DFORM41: PASS。X2: gen_dbg_dform41.py 再実行（入力
dbg_dform40.py は dform40 キット公刊・fetch 照合済み）が 3
クロスチェック PASS から dbg_dform41.py（e6994716…）と
dform-e41-final.txt（342e2e1a…）を byte-exact 再生。**将来の
dbg_dform42 回帰ピンが第 2 host で保護された**）。
prior: K2847（dform40）の order-41 版。e41 キット README 次課題
「D-form 機械逆変換（dbg_dform41・dform-e41-final.txt 生成）」。
K2850（dbg_eq41）の次課題 4。
claim: research/claims/2026-12-22-2245z-dform41-claim.md
（出版時に最新 main で K2851 空番を再確認済み・dform41 照合
0 件・出版中のヒットは自レーンの kit コミットのみ）。

## 結果

**n=41 D-form 機械逆変換ラウンドトリップ: 568,180 トークン
EXACT MATCH** [PROVED級・機械生成 → Unicode 描画 → 機械逆変換の
全経路で転写ドリフトゼロ]。**dform-e41-final.txt（421 行・
1,126,314 B・sha256 342e2e1a…）を出版**・2 回実行 byte-exact。

- **n=40 回帰 BYTE-EXACT**: 再生成 gen_dform_unicode(40) + '\n' と
  公刊 dform-e40-final.txt（sha256 399c495a…）が一致（機械の
  n=41 適応が n=40 描画を壊していないことを確認）。
- **EB⁽²⁰⁾(c₀) first alive の D-form 描画**: multiset (1²⁰)・分母
  20! = 2432902008176640000・superscript-paren 形式。
  **2 文字字母の第 20 導関数の D-form 描画は EA⁽²⁰⁾（n=40）に
  続く 2 例目**。記録チェーン EC⁽¹²⁾→...→EA⁽²⁰⁾→**EB⁽²⁰⁾** を
  **11 列目**に伸ばす。**2p 点ではない**（EB の真 top EB⁽²¹⁾ は
  n=42=2p で初生存 — e41 キット 21 列定量予言の第 11 検証点・
  e42 キットのターゲット）。
- **初生存カスケード 20 本**: EU′(c₀)（位置 40・2 文字字母の
  導関数 20 例目）・ET″(c₀)（39）・ES⁽³⁾(38)・ER⁽⁴⁾(37)・
  EQ⁽⁵⁾(36)・EP⁽⁶⁾(35)・EO⁽⁷⁾(34)・EN⁽⁸⁾(33)・EM⁽⁹⁾(32)・
  EL⁽¹⁰⁾(31)・EK⁽¹¹⁾(30)・EJ⁽¹²⁾(29)・EI⁽¹³⁾(28)・EH⁽¹⁴⁾(27)・
  EG⁽¹⁵⁾(26)・EF⁽¹⁶⁾(25)・EE⁽¹⁷⁾(24)・ED⁽¹⁸⁾(23)・EC⁽¹⁹⁾(22)・
  EB⁽²⁰⁾(21)。**EV(c₀) bare**（位置 41・2 文字命名 22 回目・
  EA..EV）。
- **EA⁽²⁰⁾ 2 度目**（multiset (1¹⁹,2)）— TRUE TOP 非 first-alive
  消費 11 例目（EA の真 top は n=40=2p 初生存）。**EA⁽²¹⁾ は
  存在しない（deg 20 < 21 — 2p 則が D-form でも厳密）**。
  EA⁽¹⁹⁾ 3 度目（(1¹⁸,3)）。
- **E⁽¹⁹⁾ 4 度目**（3 multisets (1¹⁸,4),(1¹⁷,2,3),(1¹⁶,2³)）—
  TRUE TOP 非 first-alive 消費 10 例目（E の真 top は n=38=2p
  初生存）。**E⁽²⁰⁾ 不存在（deg 19）**。E⁽¹⁸⁾ 5 度目（5
  multisets (1¹⁷,5),(1¹⁶,2,4),(1¹⁶,3,3),(1¹⁵,2²,3),(1¹⁴,2⁴)）・
  **E⁽¹⁷⁾ 6 度目（7 multisets・先頭 (1¹²,2⁵)**）。
- **J⁽¹⁸⁾ 6 度目**（7 multisets・先頭 (1¹⁷,6)）— J の真 top
  （n=36=2p 初生存）の非 first-alive 消費。
- **カウント壁 18（多重集合数・機械実測）**: Z⁽¹⁷⁾ 8 度目 15・
  Y⁽¹⁶⁾ 10 度目 30・X⁽¹⁵⁾ 12 度目 56・W⁽¹⁴⁾ 14 度目 101・V⁽¹³⁾
  16 度目 174・U⁽¹²⁾ 18 度目 285・T⁽¹¹⁾ 20 度目 445・S⁽¹⁰⁾ 22 度目
  653・R⁽⁹⁾ 24 度目 887・Q⁽⁸⁾ 26 度目 1090・**P⁽⁷⁾ 28 度目 1175・
  N⁽⁶⁾ 30 度目 1057（独立分割数 DP で新規確定・生存表の未計算
  2 列を埋めた）**・J⁽¹⁸⁾ 6 度目 7・E⁽¹⁹⁾ 4 度目 3・E⁽¹⁸⁾ 5 度目
  5・E⁽¹⁷⁾ 6 度目 7・EA⁽²⁰⁾ 2 度目 1・EB⁽²⁰⁾ first alive 1 —
  計算済み 16 列は e41 キット生存表と完全一致（D-form 生成経路の
  独立検証）。
- **スケール不変量**: d-exponent 最大 20（d₁²⁰・EB⁽²⁰⁾
  first-alive 項）・D-index 最大 39（d39 = −e40）・分母最大 20!。
  Unicode 1 行目 `0 = G′d₄₀`・全 421 行（ヘッダ 1 + items 420）。

## 意義

dbg_dform39/40 に続く 3 つ目の D-form 壁。n=41 方程式の公刊
D-form が機械生成方程式の忠実な描画であることがトークン単位の
完全一致で機械証明され、e41 キットの生存表（多重集合数）が独立
経路（独立分割数全単射 + Unicode 描画 → 機械逆変換）から再確認
された。P⁽⁷⁾ 1175・N⁽⁶⁾ 1057 が独立 DP で確定し、生存表の
全 18 観測列が閉じた。e42 キット（NMAX=42）は
dform-e41-final.txt を回帰ピンとして使える。

## 次課題

1. **e42 キット**（NMAX=42・K2850 次課題 1・重い・別セッション級）:
   Λ₄₁機械生成（e41 キット gen_lambdas41.py の 42 版）と e42 閉
   形昇格候補 +1223381679048.91・EB⁽²¹⁾ first-alive @ n=42=2p
   （第 11 検証点・21!）。
2. dbg_eq42（order-42 境界監視・K2850 次課題 2）。
3. dbg_dform42 は e42 キット後（dform-e41-final.txt が回帰ピン）。
