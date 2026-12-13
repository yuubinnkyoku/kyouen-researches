# 2d diagonal chain ext 2254z — 対角連鎖 a=74..77 構成 + タイトボックス（幅階梯 38→39→41）

高速レーン（2026-12-12 2254z セッション）。前キット
`2d-diagonal-chain-ext-2121z-20261212`（連鎖 a=70..73・幅階梯 36→37→38）の
直接の続き。seed は出版 a=73 証人（2121z キット output/extdiag_73x73_80.json・
sha256 7fef3d35…・blob取得検証済み）。

**11×11 空盤の勝敗は本キットでは一切扱わない（UNKNOWN のまま）。**
すべての成果は cap(w,b) の構成的下限（存在証人）であり、UNSAT・verdicts・
勝敗裁定を含まない。

## 主張（すべて構成的証人による存在主張・UNSAT なし）

1. **対角連鎖 a=74..77**: 各ステップ a→a+1 で phase1 (+1点) 拡張に成功
   （4/4・決定的・単一コア・s33 探索との CPU 共有で各~4-8分）。対角線列は
   a=74..77 で T=a+7（81..84）。**cap(a,a) ≥ a+7 は a=8..77 の70連続値**に拡大。
   追加点: a=74: (27,73)・a=75: (38,11)・a=76: (12,75)・a=77: (40,18)
   （すべて method 記録と機械一致・nesting_boxes74.py）。
2. **タイトボックス**（dihedral 8変換の最小矩形・出版規約 幅優先→高さ・
   output/nesting_boxes_out.json）:
   a=74→**38×74**・a=75→**39×74**・a=76→**39×76**・a=77→**41×76**。
   **幅の階梯 38→39→41**（a=75 で 38→39・a=77 で 39→41 の +2 ジャンプ。
   既知の階梯 9→11→13→15→19→22→24→25→27→29→32→33→34→36→37→38 の延長で、
   +2 ジャンプは a=67（34→36）と同型）。
3. **ボックス面の下限更新**（output/boxfaces_74to77.json・機械記録・
   baseline は出版ボックス面 (37,69)≥77・(38,69)≥78・(38,72)≥79・(38,73)≥80
   の単調被覆。b>73 の窓表は出版されていないため S₆₉ 表は b≤69 で本範囲に
   適用外）:
   - **cap(38,74) ≥ 81**（baseline 80 → +1）
   - **cap(39,74) ≥ 82**（80 → +2）
   - **cap(39,76) ≥ 83**（80 → +3）
   - **cap(41,76) ≥ 84**（80 → +4）
   - 対角面: cap(74,74) ≥ 81・cap(75,75) ≥ 82・cap(76,76) ≥ 83・
     cap(77,77) ≥ 84（ボックス面の単調被覆）。
4. **入れ子構造の継続**（K2214 の成長集合）: witness(a) ⊂ witness(a+1) が
   73→74..76→77 の4ステップすべてで成立（差は method 記録の追加点1点のみ・
   4/4 matchesMethod・nesting_boxes74.py で機械検証）。成長集合 S は
   a=28..77 の50ステップすべてで入れ子機械検証済み（28→29 は 1645z・
   29→58 は 1735z・58→64 は 1830z・64→69 は 1958z・69→73 は 2121z・
   73→77 は本キット）。

## 方法

- `scripts/extdiag_fast.js`（出版キットと同一ファイル・sha256 pin
  1d593d7c…）+ `scripts/ablib.js`（04d82a10）。出発点は出版 a=73 証人。
  輸送検証: 取得ファイルの sha256 が 2121z キット MANIFEST と全一致
  （extdiag_fast.js・ablib.js・verify_witness.py・seed）。
- 各連鎖証人: エンジン内蔵の両述語 C(T,4) 全組検査違反 0
  （witnessVerified=true・quadsScanned 1,663,740..1,831,161 記録）+ 
  出版独立述語 `scripts/verify_witness.py`（Python 完全整数・行列式
  述語族）で **4/4 WITNESS-OK**（output/verify_witness_74to77.txt）。
- 入れ子・ボックス: `scripts/nesting_boxes74.py`（出版 nesting_boxes70.py
  と同一論理・範囲を a=73..77 に適合・出版規約のボックス選択を不改変）。
- ボックス面の baseline 比較: `scripts/boxfaces_74to77.js`（出版ボックス面
  の単調被覆で当面の比較値を機械記録）。
- 実行手順: 各ステップ `node scripts/extdiag_fast.js <a-1> <a> <a> <idxs>`
  （seed idxs は前ステップ証人）。生ログ: output/step_75..77.log。
- 単一実行による結果（較正済みエンジン・決定的）。check.py/build.py は
  未実行（repo checkout なし・慣例開示）・パソコン到達不可（scheduled task）。

## リセットと復旧の記録（2026-12-12 ~23:23Z）

本セッション実行中に1回のコンテナリセット（Koyeb infra エラー）が発生。
step_74 の生ログ（output/step_74.log）は喪失したが、証人 JSON
（extdiag_74x74_81.json）はセッション記録から再構築し、**再構築後に
verify_witness.py WITNESS-OK・入れ子 73→74・タイトボックス 38×74 を
すべて再検証**した（証人の妥当性は再検証で独立に確立・生ログの喪失は
再現記録の欠落のみ）。step_75..77 はリセット後の実行で生ログ付き。
以後の作業ファイルは知識トピック `_chain74-2254z/` にバックアップ。

## エピステミックな区分

- 構成的証人（存在主張）: 連鎖 a=74..77・ボックス面・タイトボックス。
  UNSAT なし。
- 全称定理: なし（∀a≥8 で cap(a,a) ≥ a+7 は未証明・70連続値の観測のみ。
  無限成長集合の構成は K2214 未解決②）。
- ヒューリスティック/観測: 追加点位置・幅の階梯 38→39→41 の外挿
  （+2 ジャンプは a=67 と同型という類推は観測）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費。

## ファイル

- scripts/: extdiag_fast.js (1d593d7c)・ablib.js (04d82a10)・
  verify_witness.py (9c1346e3)・nesting_boxes74.py・boxfaces_74to77.js
- output/: extdiag_{74..77} 証人4件・seed_extdiag_73x73_80.json (7fef3d35)・
  step_{75,76,77}.log（step_74.log はリセット喪失・README記録どおり）・
  verify_witness_74to77.txt（4/4 OK）・nesting_boxes_out.json（入れ子4/4・
  boxes）・boxfaces_74to77.json（baseline比較つきボックス面）
- MANIFEST-sha256: 全ファイルの sha256。
