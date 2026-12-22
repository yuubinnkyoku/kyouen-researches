status: CLOSED (2026-12-22, fast lane 2050z セッション・dform40)
kit: research/experiments/dform40-2050z-20261222/
（dbg_dform40.py = e39 キット公刊 dbg_dform39.py（K2842）の n=40
適応。機械は e40 キット（K2844）公刊 e40fortieth.py（sha256
d3dae74b… は e40 キット MANIFEST pin と一致）を prec62 で exec。
section (0) で n=39 回帰（公刊 dform-e39-final.txt・sha256 f5389ab0…
は e39/e40 キット MANIFEST pin と一致・キット同梱で自律完結）。
ソースアサート 123 本 → Unicode 生成（401 行）→ 機械逆変換 →
トークン比較 → 特徴 spot-check 71 → カウント壁 16 →
dform-e40-final.txt 書き出し。run1/run2 byte-exact・
MANIFEST-sha256 7 ピン・dform-e39-final.txt と e40fortieth.py を
同梱でキット自己完結）。
prior: K2844 次課題 3「D-form 機械逆変換（dbg_dform40・
dform-e40-final.txt 生成）」。K2846（lambda39）の引き継ぎ課題。
claim: research/claims/2026-12-22-2050z-dform40-claim.md
（出版時に最新 main で K2847 空番を再確認済み・search_commits で
K2847 照合 0 件（出版開始時点）・dform40 照合 0 件・出版中の
ヒットは自レーンの kit コミットのみ）。

## 結果

**n=40 D-form 機械逆変換ラウンドトリップ: 469,096 トークン
EXACT MATCH** [PROVED級・機械生成 → Unicode 描画 → 機械逆変換の
全経路で転写ドリフトゼロ]。**dform-e40-final.txt（401 行・
927,713 B・sha256 399c495a…）を出版**・2 回実行 byte-exact。

- **n=39 回帰 BYTE-EXACT**: 再生成 gen_dform_unicode(39) + '\n' と
  公刊 dform-e39-final.txt（sha256 f5389ab0…）が一致（機械の
  n=40 適応が n=39 描画を壊していないことを確認）。
- **EA⁽²⁰⁾(c₀) first alive の D-form 描画**: multiset (1²⁰)・分母
  20! = 2432902008176640000・Unicode は superscript-paren 形式
  （E⁽¹⁹⁾ で実績のある経路の 20 への拡張を機械が処理）。
  **2 文字字母の第 20 導関数の D-form 描画史上初**（EC⁽¹²⁾→EB⁽¹³⁾→
  EA⁽¹⁴⁾→EA⁽¹⁵⁾→EA⁽¹⁶⁾→EA⁽¹⁷⁾→EA⁽¹⁸⁾→EA⁽¹⁹⁾→EA⁽²⁰⁾ の
  **9 キット連続**新記録を D-form 側でも 1 段更新）。
- **初生存カスケード**: ET′(c₀)（位置 39・2 文字素の導関数 19 例目）・
  ES″(c₀)（38）・ER‴(c₀)（37）・EQ⁽⁴⁾(c₀)（36）から EA⁽²⁰⁾(20)
  まで 20 本・EU(c₀) bare（位置 40・2 文字命名 21 回目・EA..EU）。
  各 2 文字列の appearance 構造（ES′ 2 度目 … EJ′ 11 度目・EA⁽¹⁹⁾
  2 度目・EA⁽¹⁸⁾ 3 度目・EA⁽¹⁷⁾ 4 度目・EA⁽¹⁶⁾ 5 度目）を
  アサートで機械固定。
- **E⁽¹⁹⁾ 3 度目**（multisets (1¹⁸,3),(1¹⁷,2²)・分母
  6402373705728000 と 711374856192000）— E の真 top（19 次・
  n=38=2p 初生存）の再消費。**E⁽²⁰⁾ 不存在で 2p 則が D-form でも
  厳密**。E⁽¹⁸⁾ 4 度目（3 multisets）・E⁽¹⁷⁾ 5 度目（5 multisets）。
- **J⁽¹⁸⁾ 5 度目**（5 multisets (1¹⁷,5),(1¹⁶,2,4),(1¹⁶,3,3),
  (1¹⁵,2²,3),(1¹⁴,2⁴)）— 非 first-alive 真 top 消費。
- **カウント壁 16（多重集合数・機械実測）**: Z⁽¹⁷⁾ 7 度目 11・
  Y⁽¹⁶⁾ 9 度目 22・X⁽¹⁵⁾ 11 度目 42・W⁽¹⁴⁾ 13 度目 77・V⁽¹³⁾
  15 度目 134・U⁽¹²⁾ 17 度目 224・T⁽¹¹⁾ 19 度目 355・S⁽¹⁰⁾ 21 度目
  530・R⁽⁹⁾ 23 度目 732・Q⁽⁸⁾ 25 度目 919・P⁽⁷⁾ 27 度目 1009・
  N⁽⁶⁾ 29 度目 931・J⁽¹⁸⁾ 5 度目 5・E⁽¹⁸⁾ 4 度目 3・E⁽¹⁷⁾ 5 度目
  5・E⁽¹⁹⁾ 3 度目 2 — **K2844 生存表（n=40 方程式）の数値と
  完全一致**（D-form 生成経路の独立検証）。
- **スケール不変量**: d-exponent 最大 20（d₁²⁰）・D-index 最大 38
  （d38 = −e39）・分母最大 20!。Unicode 1 行目 `0 = G′d₃₉`
  （d39 = −e40）・全 401 行（ヘッダ 1 + items 400）。

## 意義

dbg_dform38/39 に続く 3 つ目の D-form 壁。n=40 方程式の公刊 D-form
が機械生成方程式の忠実な描画であることがトークン単位の完全一致で
機械証明され、K2844 の生存表（多重集合数）が独立経路（Unicode 描画
→ 機械逆変換）から再確認された。e41 キット（NMAX=41）は
dform-e40-final.txt を回帰ピンとして使える。

## 次課題

1. **e41 キット**（NMAX=41・K2844 次課題 4・重い・別セッション級）:
   Λ₄₀ 機械値（K2846 bonus 弱予言 ≈ −7.5551839582e10 の昇格）と
   e41 閉形式。機械経路は EU′(c₀) = n=41 級が必要。
2. dbg_dform41 は e41 キット後（dform-e40-final.txt が回帰ピン）。
