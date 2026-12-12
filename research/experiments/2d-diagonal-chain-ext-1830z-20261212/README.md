# 2d diagonal chain ext 1830z — 対角連鎖 a=59..64 構成 + S₆₄ スライディングウィンドウ制限 334面下限更新

高速レーン（2026-12-12 1830z セッション）。前キット
`2d-diagonal-chain-ext-1710z-20261212`（連鎖 a=52..58・28面更新）と
`2d-chain-window-restriction-1735z-20261212`（S₅₈ 窓制限・298面更新）の
直接の続き。コンテナリセット（3度）で失われた 1550z セッションの
Chain A/B を再起動したセッションで、待ち時間に連鎖延長と窓制限を完走。

## 主張（すべて構成的証人による存在主張・UNSAT なし）

1. **対角連鎖 a=59..64**: 各ステップ a→a+1 で phase1 (+1点) 拡張に成功
   （6/6・各2〜3分・決定的）。対角線列は a=59..64 で T=a+7（66..71）。
   **cap(a,a) ≥ a+7 は a=8..64 の57連続値**に拡大。
   - a=59..64 は K2162 extras 表（a≤40）・1645z キット（a≤51）・
     1710z キット（a≤58）のいずれの範囲外。
     ただし窓制限（下記3）が a=50..61 の対角でさらに上回る
     （cap(59,59) ≥ 68 = a+9 など）ため、「既知最良」は a=62..64 のみ。
2. **タイトボックス**（dihedral 8変換の最小矩形・output/nesting_boxes_out.json）:
   a=59→33×58・a=60→34×58・a=61→34×61・a=62→34×62・a=63→34×62・a=64→34×64。
   **幅の階梯 32→33→34 が新出**（既知の階梯
   9→11→13→15→19→22→24→25→27→29→32 の延長）。
3. **S₆₄ スライディングウィンドウ制限・334面の下限更新**:
   S₆₄ := witness(64)（71点）の dihedral 8 × 全平行移動の w×b 部分矩形
   最大値表（w=1..64, b=w..64・2080エントリ・2D累積和・決定的）が
   baseline（出版 face 表4種 + faces_improved4 + extras 窓監査30面 +
   sw58 表 + chain boxes 29..58 + 新 boxes 59..64 + extras boxes の
   box-fit/窓最大値）を 334面で上回る（output/sw64_newfaces.json・
   各面の窓証人 output/swfaces64/ 334ファイル）。
   - 内訳: 新バンド b=59..64 が139面・旧バンド b≤58 が195面・対角11面。
   - **対角ハイライト**: cap(50,50) ≥ 61・cap(52,52) ≥ 62・cap(54,54) ≥ 63・
     **cap(56,56) ≥ 65・cap(57,57) ≥ 66**（delta +2）・
     **cap(59,59) ≥ 68（a+9）**・cap(60,60) ≥ 68・cap(61,61) ≥ 69。
   - 最大改善 delta +3: (23,64) 56→59・(28,64) 61→64。
   - sw58 表（S₅₈・1735z出版）との重複1711エントリで単調性違反 0
     （1383一致・328超え・S₅₈ ⊂ S₆₄ の入れ子と整合）。
4. **入れ子構造の継続**（K2214 の成長集合）: witness(a) ⊂ witness(a+1) が
   58→59..63→64 の6ステップすべてで成立（差は method 記録の追加点1点のみ・
   6/6 matchesMethod）。追加点: a=59: (32,55)・a=60: (33,16)・a=61: (20,60)・
   a=62: (4,61)・a=63: (33,58)・a=64: (22,63)。
   S₆₄ は出版 S₅₈ を部分集合として含み、窓制限値は単調に更新された。

## 方法

- `scripts/extdiag_fast.js`（出版キットと同一ファイル・sha256 pin
  1d593d7c…）+ `scripts/ablib.js` (04d82a10)。出発点は出版 a=58 証人
  （1710z キット output/extdiag_58x58_65.json・seed として
  output/seed_extdiag_58x58_65.json に同梱）。
- 環境再構築の検証: リセット後、エンジン8ファイルを GitHub から再取得し
  sha256 全一致を確認（colprof5 894cb0ff・ablib 04d82a10・
  twod_capacity3 86fc5e20・verify_witness.py 9c1346e3・satsearch e8c02278・
  geom e73cba0f・gen_instances ae072f6b・verify_new_witnesses 850489a1）。
  較正: colprof5 (7,7)@14 SAT 28,074n・(7,7)@15 UNSAT 686,004n・
  放物線 smoke n=25 k=9 13,953,590n（出版値と完全一致）。
- 各連鎖証人: エンジン内蔵の両述語 C(T,4) 全組検査違反 0
  （witnessVerified=true・quadsScanned 記録）+ 出版独立述語
  `verify_witness.py` で 6/6 WITNESS-OK
  （output/verify_witness_59to64.txt）。
- 窓表: `scripts/sw64_faces.py`（出版 sw58 表と同一手法・dihedral 8 ×
  全原点の 2D累積和・d ラベル規約は出版 extdiag_fast.js dihedral() と同じ
  順）→ output/sw64_table.json（2080エントリ）。
- baseline 監査: `scripts/sw64_audit.py`（出版ソース: face 表4種 +
  faces_improved4 + extras 窓監査30面 + sw58 表1711 + chain boxes 29..58 +
  新 boxes 59..64 + extras boxes）→ 改善334面の抽出・窓証人生成。
  ブルートフォース照合4エントリ一致。
- **独立検証（新規コード・出版レーンと無共有）**:
  `scripts/indep_sw64_verify.js` — float64 厳密行列式
  det[[x²+y²,x,y,1]]（座標 ≤64 で中間値 < 2^53・整数値は float64 で
  厳密）で 334面の窓証人を全組検査 → **334/334 WITNESS-OK（19秒）**
  （output/indep_sw64_verify.json）。
- **第二系統との一致**: 出版独立述語 `verify_witness.py`
  （`scripts/verify_all.sh`・output/verify_swfaces64.txt）で逐次検証中。
  出版時点で 49/49 一致（不一致 0・検証は継続実行中で完了後に追記）。

## エピステミックな区分

- 構成的証人（存在主張）: 連鎖 a=59..64・334面の窓証人。UNSAT なし。
- 全称定理: なし（∀a≥8 で cap(a,a) ≥ a+7 は未証明・57連続値の観測のみ。
  無限成長集合の構成が残課題・K2214 未解決②）。
- ヒューリスティック/観測: 追加点位置（6ステップ中3つが最上段 y=a−1・
  a=59, 60, 63 は内部行）・幅の階梯の外挿。
- 単一実行による結果（較正済みエンジン・決定的）。第三者検証
  （fetch-back byte-exact・独立実装による再計算）は次回候補。
- check.py/build.py は未実行（repo checkout なし・慣例開示）。

## ファイル

- scripts/: extdiag_fast.js (1d593d7c)・ablib.js (04d82a10)・
  verify_witness.py (9c1346e3)・run_chainext.sh・nesting_boxes.py・
  sw64_faces.py・sw64_audit.py・indep_sw64_verify.js（新規独立検証器）・
  verify_all.sh
- output/: extdiag_{59..64} 証人6件・seed_extdiag_58x58_65.json・
  verify_witness_59to64.txt（6/6 OK）・chainext_progress.txt・
  nesting_boxes_out.json（入れ子6/6・boxes）・sw64_table.json（2080）・
  sw64_newfaces.json（334面）・swfaces64/（窓証人334ファイル）・
  indep_sw64_verify.json（334/334 OK）・verify_swfaces64.txt
  （Python側・出版時点49件一致・継続中）
- MANIFEST-sha256: 全ファイルの sha256。
