# 2d diagonal chain ext 1958z — 対角連鎖 a=65..69 構成 + S₆₉ スライディングウィンドウ制限 318面下限更新

高速レーン（2026-12-12 1958z セッション・20:02Z開始）。前キット
`2d-diagonal-chain-ext-1830z-20261212`（連鎖 a=59..64・S₆₄ 窓制限334面）の
直接の続き。seed は出版 a=64 証人（1830z キット output/extdiag_64x64_71.json・
sha256 28a5699f…・blob取得検証済み）。

**並走2015zレーン（20:27:33Z・commit 6043355e）が a=65..66 と S₆₅/S₆₆ 21面を
先着出版**。本キットはそれと独立に生成した a=65..66 証人が**byte単位で完全一致**
（witness 配列・method・quadsScanned 全同・クロスレーン決定性の確認）しており、
a=67..69 と S₆₉ 窓制限が本キットの独自成果。21面は S₆₉ 表の値と**21/21 同値・
0超え**（独立再確認）。下記の通り、最新 main を完全 baseline に組み込んだ
監査での新規面は **318面**。

**11×11 空盤の勝敗は本キットでは一切扱わない（UNKNOWN のまま）。**
すべての成果は cap(w,b) の構成的下限（存在証人）であり、UNSAT・verdicts・
勝敗裁定を含まない。

## 主張（すべて構成的証人による存在主張・UNSAT なし）

1. **対角連鎖 a=65..69**: 各ステップ a→a+1 で phase1 (+1点) 拡張に成功
   （5/5・各87〜110秒・決定的・単一コア）。対角線列は a=65..69 で T=a+7
   （72..76）。**cap(a,a) ≥ a+7 は a=8..69 の62連続値**に拡大。
2. **タイトボックス**（dihedral 8変換の最小矩形・output/nesting_boxes_out.json）:
   a=65→34×65・a=66→34×66・a=67→**36×66**・a=68→36×68・a=69→36×69。
   **幅の階梯 34→36 が新出**（既知の階梯
   9→11→13→15→19→22→24→25→27→29→32→33→34 の延長）。
3. **S₆₉ スライディングウィンドウ制限・318面の下限更新**:
   S₆₉ := witness(69)（76点）の dihedral 8 × 全平行移動の w×b 部分矩形
   最大値表（w=1..69, b=w..69・2415エントリ・2D累積和・決定的）が
   **完全 baseline**（下記・2015z 21面を含む）を 318面で上回る
   （output/sw69_newfaces.json・各面の窓証人 output/swfaces69/ 318ファイル）。
   - 内訳: Δ+1 が315面・Δ+2 が3面（(33,69) 71→73・(34,69) 73→75・
     (35,69) 73→75・最大改善 +2）。
   - バンド: b≥59 が195面（うち新領域 b=65..69 が36面）・b=33..58 が123面。
   - **対角13面**: cap(53,53)≥63・cap(54,54)≥64・cap(55,55)≥64・
     cap(56,56)≥66・cap(57,57)≥67・cap(58,58)≥68・**cap(59,59)≥69（a+10）**・
     cap(60,60)≥69・cap(61,61)≥70・cap(62,62)≥71・cap(63,63)≥71・
     cap(64,64)≥72・**cap(65,65)≥73（a+8・box:chain65 の 72 を上回る）**。
   - baselineSrc 内訳（overclaim チェック・機械記録）: 1830z 175・sw64 107・
     box:chain65 30・box:chain66 4・2015z 2。
   - w<7 の改善は 0（report-only 0件）— K2177 行1..6 完結表が S₆₉ の窓も
     w<7 で支配（1915z レーンの全証人族支配観測の拡張確認）。
4. **入れ子構造の継続**（K2214 の成長集合）: witness(a) ⊂ witness(a+1) が
   64→65..68→69 の5ステップすべてで成立（差は method 記録の追加点1点のみ・
   5/5 matchesMethod・nesting_boxes65.py で機械検証）。追加点:
   a=65: (24,64)・a=66: (21,65)・a=67: (35,52)・a=68: (32,67)・a=69: (32,68)。
   成長集合 S は a=28..69 の41ステップすべてで入れ子機械検証済み
   （28→29 は 1645z X5・29→58 は 1735z・58→64 は 1830z・64→66 は 2015z・
   64→69 は本キット）。S₆₉ は出版 S₆₄ を部分集合として含み、窓表は単調に
   更新された（sw64 表2080エントリとの重複で単調性違反 0・1798一致・282超え）。

## 2015zレーンとの競合解消とクロスレーン決定性

- 本キットの a=65・a=66 証人は、2015zレーンが出版した証人と**完全一致**
  （witness 配列・method・quadsScanned・colProfile 全同）。同一の出版
  エンジン（extdiag_fast.js 1d593d7c + ablib.js 04d82a10）と同一 seed からの
  決定的計算が、別コンテナ・別セッションで byte単位の同一出力を与えた
  （クロスレーン決定性の実証）。
- 2015zの S₆₅/S₆₆ 21面は、S₆₉ 表の該当面の値と**21/21 同値・0超え**
  （S₄ ⊂ S₆₉ の入れ子と整合・独立計算による再確認）。
- **単調被覆の教訓**: 2015z 21面を baseline に組み込むと、21面そのもの
  だけでなく、(w,b) ⊇ (w₀,b₀) となる上位面も覆われる（窓主張の単調性）。
  2015z出版前の監査で得ていた 373面の候補のうち 55面がこの被覆で非新規と
  なり、最新 main に対する厳密な新規面は **318面** と確定した
  （373−55=318・うち21面は2015zそのものと同値・残余34面は2015z 21面の
  単調被覆）。

## baseline（完全 baseline・1915z 定義 + 2015z 21面 + 本キットの新ボックス）

`scripts/sw69_audit.js` が構成する baseline は、1915z キット
`2d-window-restriction-complete-baseline-1915z-20261212` の完全 baseline
（face 表7種 1520z/1555z/1645z/1710z/1735z/1805z/1830z + 1915z 81面 + 
boxes.json chain8..17+extras15..40+pub a=7 + chain boxes 29..51/52..58/59..64 + 
base 3 + a7-row 2 + K2160 row6 + K2177 行1..6 完結表・ストリップ定理 + 
sw58 表1711 + sw64 表2080）に、**2015zレーンの S₆₅/S₆₆ 21面**
（commit 6043355e・lane2015_sw65/sw66_newfaces.json）と**本キットの
chain 65..69 タイトボックス**（nesting_boxes_out.json から計算）を加えた
もの（計5,483源）。318面はすべてこの baseline への厳密改善。

## 方法

- `scripts/extdiag_fast.js`（出版キットと同一ファイル・sha256 pin
  1d593d7c…）+ `scripts/ablib.js` (04d82a10)。出発点は出版 a=64 証人。
  輸送検証: 取得ファイルの sha256 が1830zキット MANIFEST と全一致。
- 各連鎖証人: エンジン内蔵の両述語 C(T,4) 全組検査違反 0
  （witnessVerified=true・quadsScanned 1,028,790..1,282,975 記録）+
  出版独立述語 `verify_witness.py` で **5/5 WITNESS-OK**
  （output/verify_witness_65to69.txt）。
- 窓表・監査: `scripts/sw69_audit.js`（窓機械は1915z windowlib.js から
  verbatim・同キットの tables_check で出版 sw58/sw64 表と 0ミスマッチ検証
  済みの実装）。**較正**: 本キット実行時に出版 sw64 表2080エントリを
  witness(64) から再計算し **値 0ミスマッチ**
  （output/calib_sw64.json・argmax は23エントリで同値タイの順序差のみ）。
- **独立検証（新規コード・出版レーンと無共有）**:
  `scripts/indep_sw69_verify.js` — float64 厳密行列式
  det[[x²+y²,x,y,1]]（座標 ≤69 で中間値 < 2^53・|det| ≤ 3.5e12）で
  318面の窓証人を全組検査 → **318/318 WITNESS-OK**
  （output/indep_sw69_verify.json）。
- **第二系統**: 出版独立述語 `verify_witness.py`（Python 完全整数・
  `scripts/verify_all69.sh`）で **318/318 WITNESS-OK・BAD 0**
  （output/verify_swfaces69.txt）。2015z出版前の監査候補373面に対して
  単一コア約23分の完了走行があり 373/373 WITNESS-OK・BAD 0
  （全ログ output/verify_swfaces69_full373.txt）。再監査で新規318面に
  確定した後、318窓証人ファイルが完了済み373走行の対応ファイルと
  **byte単位で同一**（機械確認 318/318・0不一致・0欠落）であるため、
  第二系統検証はこの走行から厳密に継承される（窓表・窓証人の生成は
  決定的）。
- 単一実行による結果（較正済みエンジン・決定的）。check.py/build.py は
  未実行（repo checkout なし・慣例開示）・パソコン到達不可（scheduled task）。

## エピステミックな区分

- 構成的証人（存在主張）: 連鎖 a=65..69・318面の窓証人・chain 65..69
  タイトボックス。UNSAT なし。
- 全称定理: なし（∀a≥8 で cap(a,a) ≥ a+7 は未証明・62連続値の観測のみ。
  無限成長集合の構成は K2214 未解決②）。
- ヒューリスティック/観測: 追加点位置（5ステップ中4つが最上段 y=a−1・
  a=67 は内部行 (35,52)）・幅の階梯 34→36 の外挿・クロスレーン決定性
  （同一 seed・同一コードでの再現という意味で決定的）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費。

## ファイル

- scripts/: extdiag_fast.js (1d593d7c)・ablib.js (04d82a10)・
  verify_witness.py (9c1346e3)・run_chainext65.sh・nesting_boxes65.py・
  sw69_audit.js（2015z 21面を含む完全 baseline）・indep_sw69_verify.js・
  verify_all69.sh
- output/: extdiag_{65..69} 証人5件・seed_extdiag_64x64_71.json・
  chainext_progress.txt・verify_witness_65to69.txt（5/5 OK）・
  nesting_boxes_out.json（入れ子5/5・boxes）・calib_sw64.json（0ミスマッチ）・
  sw69_table.json（2415）・mono_sw64.json（違反0）・sw69_newfaces.json
  （318面）・swfaces69/（窓証人318ファイル）・indep_sw69_verify.json
  （318/318 OK）・verify_swfaces69.txt（第二系統 318/318 OK・373走行から
  のbyte同一継承）・verify_swfaces69_full373.txt（2015z出版前監査の
  完了走行全ログ 373/373 OK）
- MANIFEST-sha256: 全ファイルの sha256。
