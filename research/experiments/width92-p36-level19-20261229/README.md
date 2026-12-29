# width92-p36-level19-20261229

**P(92) = 36** の完全決定キット（K3156 の直接の続編・level 19 掃引キャンペーンの w=92）。
掃引機は width91 キットの出版版 width_sweep_L_patched.mjs（sha256 982157bf…・bufs 確保
`d <= L_ARG` 修正済み・差分開示は width90 キット scripts/PATCH.md）を byte-unmodified で使用。

## 主結果

- **P(92) = 36**（等号付き）。
  - 下界: 11050 円 (2x−105)²+(2y−105)²=11050 は行 0..86（87 行窓）に
    18 二重行・36 点を持つ（K0791/K3147/K3151 と同一 witness・Python 整数列挙で
    独立再検証・全行ちょうど 2 点）。行 0..86 は 92 行窓に載るので P(92) ≥ 36。
    単調性 P(92) ≥ P(91) = 36（K3156）とも一致。
  - 上界: w=92 で **level 19 全滅**（全 3,300 maximal mask・leaves=0・生残0・
    totalNodes 4,778,841,466・821 chunks・capEsc 113・uniqueMasks 3,452）。
    行数 ≥ 19 の候補行集合なし ⟹ 行数 ≤ 18 ⟹ 各行 ≤ 2 点より P(92) ≤ 36。
- **level 19 の復活点は w > 92**（w=87..92 は全滅）。
- **run2（全再実行）byte-identical**: run1/run2 とも 5 呼び出しで完走し、
  全計数（totalNodes 4,778,841,466・821 chunks・leaves 0・生残 0・capEsc 113）が
  一致（canonical JSON identical・elapsedMs のみ相違 197,567ms / 198,538ms）。
  w=90/91 が単一実行だったのに対し、本幅は 2 独立実行で決定性を担保。

## 実行方式・検証（3 制御 + 主実行 2 回・全PASS）

- 呼び出し: `node width_sweep_L_patched.mjs 92 1000000000 240 19`（冪等再開・
  run1/run2 とも call 1-5 で完走・クラッシュなし・call ごとの境界計数も
  run1/run2 で完全一致）。
- CTRL-POS w=26 L=12: 生残ちょうど 1 件・leaves 1（K2497/K2520 の誤殺なし制御と
  同一）。650 円 (2x−25)²+(2y−25)²=650 の 24 点・行集合が S*={0,1,3,4,7,10,15,18,
  21,22,24,25} と一致することを Python 整数列挙で独立確認（実現可能行集合は
  REST6 を生き残るので、生残 1 件は S* と特定される）。
- CTRL-DET w=91 L=19 chunk 1: 単一 chunk 予算（2.4M nodes）での再実行が出版
  state_w91_L19.json chunk[0] と全フィールド byte-exact 一致
  （from=0・lastDone=3・nodes=2,400,000・wordOps=219,147,025・leaves=0・aborted）。
- CTRL-ACCT: g0_accounting_L19.mjs（width88-89 キット出版版）で w=91/92 を再実行し
  出版 acct_L19_w88_114.json の値を全フォームで再現（g2 cm=10(64)・g3 cm=17(31)・
  g4 cm=6(32)・g5 cm=11(19)。g6 は単一幅実行では early-break で不在だが
  類サイズ 16 < 19 で自明に死滅・出版行の g6 {size 16, trivial} と意味同一）。
  **全 classMax < 19 で (A) 会計は w=92 で有効**（K3151 の L=19 フロンティア 99 内）。

## (A) 会計前提

- w=92 の (A) 単一法 classMax 会計は K3151 の L=19 フロンティア 99 内
  （出版 acct_L19_w88_114.json の w=92 行・本セッションで再実行再現）。
  (B)/(C) 継承前提は K2496/K3147/K3151/K3154/K3156 と同一（本キットは新しい
  前提を導入しない）。survivors(REST6) ⊇ survivors(REST16)
  （K0802/K0804 と同一の 2フェーズ論法）。

## 規約・限界

- branch/PR なし・main 直接反映。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- 総ノード数はチャンクプロトコル依存（K0804/K2497/K2520/K3147/K3151/K3154/K3156
  と同一の注意）。
- 標準整数格子限定。任意間隔平行行には主張しない。
- P(92) は有限機械掃引（level 19 全滅・2 独立実行）と既証 witness の組み合わせに
  よる proved-exact 主張で、証明構造・前提は K3154/K3156 と同一。
- w=93..99 は未実施（level 19 掃引キャンペーンの継続課題・会計前提は
  acct_L19_w88_114.json で w ≤ 99 まで有効）。

## ファイル

- `scripts/width_sweep_L_patched.mjs` — 掃引機パッチ版（sha256 982157bf…・width90/91 キットと同一）
- `output/state_w92_L19.json` — w=92 L=19 完走状態（run1・全滅・821 chunks・160,444 bytes）
- `output/controls.json` — 制御 3 種・run1/run2 比較・witness 独立検証の全記録
- `MANIFEST-sha256` — 各ファイルの sha256（MANIFEST 自身を除く）
