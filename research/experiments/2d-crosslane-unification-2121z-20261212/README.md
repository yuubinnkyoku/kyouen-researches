# 2d crosslane unification 2121z — 1958z S₆₉ 318面と 2015z S₆₇312+S₆₈3+S₆₉3 の主張一本化

高速レーン（2026-12-12 2121z セッション・21:21Z開始）。2015z ログ
Addendum 1 と K2214 が残した「witness(68)/(69) 照合と主張一本化」課題の
完結キット。**新規の cap 下限主張は一切ない**（両レーンの既出版主張が
完全に一致することの機械確認）。

**11×11 空盤の勝敗は本キットでは一切扱わない（UNKNOWN のまま）。**

## 主張（機械確認・`output/unify_check.json`）

1. **主張一本化 UNIFIED-318/318**: 1958z キット
   `2d-diagonal-chain-ext-1958z-20261212` の S₆₉ 窓制限 318面
   （sw69_newfaces.json）は、2015z キット
   `2d-diagonal-chain-ext-2015z-20261212` の S₆₇ 312面
   （sw67_newfaces.json）+ S₆₈ 3面（sw68_newfaces.json）+ S₆₉ 3面
   （sw69_newfaces.json）と **面 (w,b) 集合・下限値とも完全一致**
   （318/318 同値・値差分 0・片側のみ 0・重複 0）。
   1958z セッションが「厳密新規6面」と特定した b=68..69 バンド
   （cap(33,68)≥72・cap(34,68)≥74・cap(35,68)≥74・cap(33,69)≥73・
   cap(34,69)≥75・cap(35,69)≥75）は、2015z addendum 3/3
   （commit 06a44bc7）の S₆₈/S₆₉ 各3面と正確に同一。
2. **witness(68)/(69) の byte 同一**: 両キットの extdiag_68x68_75.json・
   extdiag_69x69_76.json は sha256 完全一致（両キット MANIFEST で相互確認）。
3. **sw69 表の byte 同一**: 両キットの sw69_table.json（2415エントリ）は
   sha256 完全一致（fabfc551…）。
4. **クロスレーン決定性の全段階確定**: 同一出版エンジン
   （extdiag_fast.js 1d593d7c + ablib.js 04d82a10）+ 同一 seed からの
   決定的計算が、別コンテナ・別セッションで byte 同一出力を与えた実証が
   **a=65..69 の全5ステップ + sw67/sw69 表で確定**（a=65/66 は 1958z
   セッション、a=67 は 91925616、a=68/69 と sw69 表は本キット）。

## 方法

- `scripts/crosslane_unify.js`（新規・上記3比較を単一実行で実施・
  入力は全て出版済みファイル）。検証コマンド:
  `node scripts/crosslane_unify.js <入力10ファイル>`（README 末尾の
  パス対応は output/unify_check.json の引数順）。
- 入力 sha256 pin（両キット MANIFEST と一致を確認済み）:
  - 1958z: sw69_newfaces a255c9a4…・extdiag_68 f20099e9…・
    extdiag_69 5c35697c…・sw69_table fabfc551…
  - 2015z: sw67_newfaces c439de39…・sw68_newfaces cb7921d6…・
    sw69_newfaces 9ba25b34…・extdiag_68 f20099e9…・extdiag_69 5c35697c…・
    sw68_table 466ac2ea…・sw69_table fabfc551…

## エピステミックな区分

- 本キットは既出版主張の一致確認のみ（構成的証人の新規生成なし・
  UNSAT なし・全称定理なし）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。

## ファイル

- scripts/crosslane_unify.js
- output/unify_check.json（verdict UNIFIED-318/318・sha256 全記録）
- MANIFEST-sha256
