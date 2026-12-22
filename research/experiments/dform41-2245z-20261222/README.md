# dform41-2245z-20261222 — n=41 D-form 機械逆変換ラウンドトリップ（K2851）

高速レーン 2026-12-22 2245z セッション（2110z e41fortyfirst キット・
2220z dbg_eq41（K2850）に続く継続実行）。K2847（dform40）の order-41 版。
e41 キット README 次課題「D-form 機械逆変換（dbg_dform41・
dform-e41-final.txt 生成）」を解決。

**主結果: n=41 方程式（multiset route・gen_dform(41)・420 items）の
Unicode D-form（421 行）を機械生成し、Unicode → ASCII 機械逆変換で
ソース式とトークン単位比較 — 568,180 トークン EXACT MATCH**。
公刊 D-form が機械生成方程式の忠実な描画であることが、双方向の
転写ドリフトゼロで機械証明された（dbg_dform39/40 に続く 3 つ目の壁）。

## 生成ルートの独立性

`gen_dbg_dform41.py` は壁本体を機械生成するジェネレータで、
e41fortyfirst.py の `multisets()` とは**異なるアルゴリズム**
（w−r の高々 r 分割への全単射 + 辞書式ソート）で全 420 列の多重集合
を独立構築し、dterm レンダリングも独立実装。生成前に 3 クロス
チェックを課した:

1. 独立 multisets == モジュール multisets（全 420 列 EXACT）
2. 独立 item 構築 == gen_dform(41)（420 items・内容と順序まで EXACT）
3. gen_dform_unicode(40) == 公刊 dform-e40-final.txt（BYTE-EXACT）

アサート 129 本・特徴 71・カウント壁 18 のピン文字列はすべて
機械実測に対照済み（手転写ゼロ）。

## 回帰・決定性

- **n=40 回帰**: 再生成 gen_dform_unicode(40) + '\n' と公刊
  dform-e40-final.txt（sha256 399c495a...・e40/e41 キット MANIFEST pin）
  が **BYTE-EXACT**（section (0)・キット同梱の dform-e40-final.txt で
  自律完結）。
- **dform-e41-final.txt（421 行・1,126,314 B・sha256 342e2e1a...）を出版**
  ・2 回実行で byte-exact（決定的・outputs run1/run2 同一 sha256）。

## n=41 の新機能（アサート 129 本・特徴 spot-check 71・カウント壁 18）

- **EB⁽²⁰⁾(c₀) first alive**: 2 文字字母の第 20 導関数（multiset (1²⁰)・
  分母 20! = 2432902008176640000・superscript-paren 描画）。
  EC⁽¹²⁾→...→EA⁽²⁰⁾→**EB⁽²⁰⁾** の記録チェーンを **11 列目**に伸ばす
  （EA⁽²⁰⁾（n=40）に続く 2 つ目の第 20 導関数）。**2p 点ではない**
  （EB の真 top EB⁽²¹⁾ は n=42=2p で初生存 — e41 キットの 21 列定量
  予言の検証点）。
- **初生存カスケード**: EU′(c₀)（位置 40・2 文字字母の導関数 20 例目）・
  ET″(c₀)（39）・ES⁽³⁾(38)・ER⁽⁴⁾(37)・EQ⁽⁵⁾(36)・EP⁽⁶⁾(35)・
  EO⁽⁷⁾(34)・EN⁽⁸⁾(33)・EM⁽⁹⁾(32)・EL⁽¹⁰⁾(31)・EK⁽¹¹⁾(30)・
  EJ⁽¹²⁾(29)・EI⁽¹³⁾(28)・EH⁽¹⁴⁾(27)・EG⁽¹⁵⁾(26)・EF⁽¹⁶⁾(25)・
  EE⁽¹⁷⁾(24)・ED⁽¹⁸⁾(23)・EC⁽¹⁹⁾(22)・EB⁽²⁰⁾(21)。
- **EV(c₀) bare**（位置 41・2 文字命名 22 回目・EA..EV）。
- **EA⁽²⁰⁾ 2 度目**（multiset (1¹⁹,2)）— TRUE TOP の非 first-alive
  消費 11 例目（EA の真 top は n=40=2p 初生存）。**EA⁽²¹⁾ は存在しない**
  （deg 20 < 21 — 2p 則が厳密に成立）。EA⁽¹⁹⁾ 3 度目（(1¹⁸,3)）。
- **E⁽¹⁹⁾ 4 度目**（3 multisets (1¹⁸,4),(1¹⁷,2,3),(1¹⁶,2³)）— TRUE TOP
  非 first-alive 消費 10 例目（E の真 top は n=38=2p 初生存）。
  **E⁽²⁰⁾ は存在しない（deg 19）**。E⁽¹⁸⁾ 5 度目（5 multisets
  (1¹⁷,5),(1¹⁶,2,4),(1¹⁶,3,3),(1¹⁵,2²,3),(1¹⁴,2⁴)）・E⁽¹⁷⁾ 6 度目
  （7 multisets・先頭 (1¹²,2⁵)）。
- **J⁽¹⁸⁾ 6 度目**（7 multisets・先頭 (1¹⁷,6)）— J の真 top
  （n=36=2p 初生存）の非 first-alive 消費。
- **カウント壁（多重集合数・機械実測 = e41 キット生存表と完全一致）**:
  Z⁽¹⁷⁾ 8 度目 15・Y⁽¹⁶⁾ 10 度目 30・X⁽¹⁵⁾ 12 度目 56・W⁽¹⁴⁾ 14 度目
  101・V⁽¹³⁾ 16 度目 174・U⁽¹²⁾ 18 度目 285・T⁽¹¹⁾ 20 度目 445・
  S⁽¹⁰⁾ 22 度目 653・R⁽⁹⁾ 24 度目 887・Q⁽⁸⁾ 26 度目 1090・
  **P⁽⁷⁾ 28 度目 1175・N⁽⁶⁾ 30 度目 1057（独立分割数 DP で新規確定）**・
  J⁽¹⁸⁾ 6 度目 7・E⁽¹⁹⁾ 4 度目 3・E⁽¹⁸⁾ 5 度目 5・E⁽¹⁷⁾ 6 度目 7・
  EA⁽²⁰⁾ 2 度目 1・EB⁽²⁰⁾ first alive 1。
- **d-exponent 最大 20（d₁²⁰・EB⁽²⁰⁾ first-alive 項）・D-index 最大
  39（d39 = −e40）・分母最大 20!**。Unicode 1 行目 `0 = G′d₄₀`・全 421 行。

## ファイル

- `dbg_dform41.py` — 壁本体（section (0) n=40 回帰 → ソースアサート
  129 本 → Unicode 生成 → 機械逆変換 → トークン比較 → 特徴 71 →
  カウント壁 18 → dform-e41-final.txt 書き出し）。
- `gen_dbg_dform41.py` — 壁本体のジェネレータ（独立分割数ルート・
  3 クロスチェック・アサート/特徴/壁ピンの機械生成）。
- `dform-e41-final.txt` — 出版 n=41 D-form（421 行・2 回実行 byte-exact）。
- `dform-e40-final.txt` — n=40 回帰ピン（e40/e41 キット出版と同一
  sha256 399c495a...）。
- `e41fortyfirst.py` — 機械（e41 キット出版と同一 sha256 3c24c9c1...）。
- `outputs/out-dbg-dform41-run1.txt`, `run2.txt` — 2 回実行
  （byte-identical・両方 DBG-DFORM41: PASS）。

実行: `python3 dbg_dform41.py`（キット内で自律完結・約 4 秒）。
