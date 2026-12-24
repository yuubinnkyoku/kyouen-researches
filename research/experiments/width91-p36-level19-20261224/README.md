# width91-p36-level19-20261224

**P(91) = 36** の完全決定キット（K3154 の直接の続編・level 19 掃引キャンペーンの w=91）。
掃引機は K3154 のパッチ版 width_sweep_L_patched.mjs（sha256 982157bf・bufs 確保
`d <= L_ARG` 修正済み・差分開示は width90 キット scripts/PATCH.md）。

## 主結果

- **P(91) = 36**（等号付き）。
  - 下界: P(90)=36（K3154）と単調性 P(91) ≥ P(90)。
  - 上界: w=91 で **level 19 全滅**（全 3,300 maximal mask・leaves=0・生残0・
    totalNodes 3,968,441,466・732 chunks・capEsc 103・uniqueMasks 3,439）。
    行数 ≥ 19 の候補行集合なし ⟹ 行数 ≤ 18 ⟹ 点数 ≤ 36。
- **level 19 の復活点は w > 91**（w=87..91 は全滅）。

## 実行方式・検証

- 呼び出し: `node width_sweep_L_patched.mjs 91 1000000000 240 19`（冪等再開・6 呼び出しで
  完走・クラッシュなし・深さ 18 到達枝が存在してもパッチ版は正常に探索）。
- call 1 は 35 秒程度で環境切断（バックグラウンド実行の生存確認失敗）により
  from=28 で停止したが、state は chunk 境界保存済みで冪等再開（call 2-6 で完走）。
  call 2-6 の内訳: 1,000,000,000 + 1,000,000,000 + 1,000,000,000 + 1,000,000,000 +
  951,641,466 nodes（totalNodes は call 1 の 16,800,000 を含む）。
- capEsc 103（w=90 の 109 と同水準・単一マスク cap 超過は dynCap 8 倍拡張で対処）。
- run2（全再実行）は未実施（単一実行・次回候補）。決定性は w=88 chunk-1 の
  リセットまたぎ再現（width88-89 キット）と同一の枠組みで担保。

## (A) 会計前提

- w=91 の (A) 単一法 classMax 会計は K3151 の L=19 フロンティア 99 内（g3 s30..33
  単一法 cm 17/17/18/18 < 19・出版 acct_L19_w88_114.json に w=91 行あり）。
  (B)/(C) 継承前提は K2496/K3147/K3151/K3154 と同一。

## 規約・限界

- branch/PR なし・main 直接反映。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- 総ノード数はチャンクプロトコル依存（K0804/K2497/K2520/K3147/K3151/K3154 と同一の注意）。
- 標準整数格子限定。任意間隔平行行には主張しない。
- P(91) は有限機械掃引（level 19 全滅）と既証 witness の組み合わせによる
  proved-exact 主張で、証明構造・前提は K3154 と同一。

## ファイル

- `scripts/width_sweep_L_patched.mjs` — 掃引機パッチ版（sha256 982157bf…・width90 キットと同一）
- `output/state_w91_L19.json` — w=91 L=19 完走状態（全滅・732 chunks）
- `MANIFEST-sha256` — 各ファイルの sha256（MANIFEST 自身を除く）
