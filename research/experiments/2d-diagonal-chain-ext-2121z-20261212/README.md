# 2d diagonal chain ext 2121z — 対角連鎖 a=70..73 構成 + タイトボックス（幅階梯 36→37→38）

高速レーン（2026-12-12 2121z セッション）。前キット
`2d-diagonal-chain-ext-1958z-20261212`（連鎖 a=65..69・S₆₉ 窓制限318面）の
直接の続き。seed は出版 a=69 証人（1958z キット output/extdiag_69x69_76.json・
sha256 5c35697c…・blob取得検証済み・2015zレーンの証人と byte 同一）。

**11×11 空盤の勝敗は本キットでは一切扱わない（UNKNOWN のまま）。**
すべての成果は cap(w,b) の構成的下限（存在証人）であり、UNSAT・verdicts・
勝敗裁定を含まない。

## 主張（すべて構成的証人による存在主張・UNSAT なし）

1. **対角連鎖 a=70..73**: 各ステップ a→a+1 で phase1 (+1点) 拡張に成功
   （4/4・各125..150秒・決定的・単一コア）。対角線列は a=70..73 で T=a+7
   （77..80）。**cap(a,a) ≥ a+7 は a=8..73 の66連続値**に拡大。
   追加点: a=70: **(36,23)**・a=71: **(37,49)**・a=72: (37,71)・a=73: (34,72)。
   a=70/71 は内部行かつ新列（x=36/37 の初出）・a=73 は最上段のギャップ列
   （x=34 は a=72 以前で空列）。
2. **タイトボックス**（dihedral 8変換の最小矩形・出版規約 幅優先→高さ・
   output/nesting_boxes_out.json）:
   a=70→**37×69**・a=71→**38×69**・a=72→38×72・a=73→38×73。
   **幅の階梯 36→37→38 が2ステップ連続で +1**（既知の階梯
   9→11→13→15→19→22→24→25→27→29→32→33→34→36 の延長・+2ジャンプ
   （a=67）後の連続単調増加は初観測）。a=70/71 では高さが69で頭打ち
   （追加点が新列側）→ a=72 で高さ 69→72 に回帰。
3. **ボックス面の下限更新**（output/boxfaces_70to73.json・機械記録）:
   - **cap(37,69) ≥ 77**（S₆₉表 76 → +1）・**cap(38,69) ≥ 78**（76 → +2）
     （witness(70)/(71) のタイトボックス埋め込み・出版 S₆₉ 窓表との
     比較は機械実施）。
   - **cap(38,72) ≥ 79**・**cap(38,73) ≥ 80**（b=72/73 バンドは全出版
     窓表の範囲外・単調被覆で cap(38,69) ≥ 76 が最強出版値 → +3/+4）。
   - 対角面: cap(70,70) ≥ 77・cap(71,71) ≥ 78・cap(72,72) ≥ 79・
     cap(73,73) ≥ 80（ボックス面の単調被覆）。
   - 注意: b>69 面の baseline は「S₆₉ 表 (38,69)≥76 の単調被覆」との
     比較のみ（1915z 完全 baseline 定義に対する全ソース監査は S₇₃ 窓表
     セッションで実施予定・過大主張回避のため本文では S₆₉ 表との
     比較を明示）。
4. **入れ子構造の継続**（K2214 の成長集合）: witness(a) ⊂ witness(a+1) が
   69→70..72→73 の4ステップすべてで成立（差は method 記録の追加点1点のみ・
   4/4 matchesMethod・nesting_boxes70.py で機械検証）。成長集合 S は
   a=28..73 の46ステップすべてで入れ子機械検証済み（28→29 は 1645z・
   29→58 は 1735z・58→64 は 1830z・64→69 は 1958z・69→73 は本キット）。

## 方法

- `scripts/extdiag_fast.js`（出版キットと同一ファイル・sha256 pin
  1d593d7c…）+ `scripts/ablib.js`（04d82a10）。出発点は出版 a=69 証人。
  輸送検証: 取得ファイルの sha256 が1958zキット MANIFEST と全一致
  （extdiag_fast.js・ablib.js・verify_witness.py・seed）。
- 各連鎖証人: エンジン内蔵の両述語 C(T,4) 全組検査違反 0
  （witnessVerified=true・quadsScanned 1,353,275..1,581,580 記録）+
  出版独立述語 `scripts/verify_witness.py`（Python 完全整数・行列式
  述語族）で **4/4 WITNESS-OK**（output/verify_witness_70to73.txt）。
- 入れ子・ボックス: `scripts/nesting_boxes70.py`（出版 nesting_boxes65.py
  と同一論理・範囲を a=69..73 に適合・出版規約のボックス選択を不改変）。
- ボックス面の S₆₉ 表比較: `scripts/boxfaces_70to73.js`（出版 sw69 表を
  読み当面の比較値を機械記録）。
- 実行手順: `scripts/run_chainext70.sh`（パスは環境に合わせる）。
  各ステップの生ログ: output/step_70.log..step_73.log。
- 単一実行による結果（較正済みエンジン・決定的）。check.py/build.py は
  未実行（repo checkout なし・慣例開示）・パソコン到達不可（scheduled task）。

## エピステミックな区分

- 構成的証人（存在主張）: 連鎖 a=70..73・ボックス面・タイトボックス。
  UNSAT なし。
- 全称定理: なし（∀a≥8 で cap(a,a) ≥ a+7 は未証明・66連続値の観測のみ。
  無限成長集合の構成は K2214 未解決②）。
- ヒューリスティック/観測: 追加点位置（a=70/71 の内部行新列・a=72 最上段
  回帰・a=73 ギャップ列）・幅の階梯 36→37→38 の外挿。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費。

## ファイル

- scripts/: extdiag_fast.js (1d593d7c)・ablib.js (04d82a10)・
  verify_witness.py (9c1346e3)・nesting_boxes70.py・boxfaces_70to73.js・
  run_chainext70.sh
- output/: extdiag_{70..73} 証人4件・seed_extdiag_69x69_76.json・
  step_{70..73}.log・chainext_progress.txt・verify_witness_70to73.txt
  （4/4 OK）・nesting_boxes_out.json（入れ子4/4・boxes）・
  boxfaces_70to73.json（S₆₉表比較つきボックス面）
- MANIFEST-sha256: 全ファイルの sha256。
