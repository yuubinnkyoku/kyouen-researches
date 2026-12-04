# w136 — k≤180 完全宇宙: 4 ペアの窓和集合==増分行の両方向精確性を確定・w135 全出力と独立一致・k=133/135 の「実行不可能」主張を反証・w132.js truncation の修復と再検証

## 位置づけ

w135（K1633）がターゲット行部分実行で検証した窓定理予測を、
k=108..180 の**全行**（28 k 行 × 2 宇宙 = 24,420 行・w124 公表
realized-pattern 規約）で掃引し、次の 3 点を確定した:

1. **(42,84) を含む 4 ペアすべてで「窓和集合 == 増分行」が両方向
   精確**（k≤107 と k≤180 の両方）。K1632 が「必要条件のみ」と
   していた (42,84) の精確性の経験的解決（154 = 154）。
2. **w135 公表値との完全独立一致**: w135 の 37 行・59 growth
   entries・111 per-row per-side dead pairs を新規フルスイープと
   比較して不一致 0（エンジンは公表 w133diff.js + w124.js を
   byte-exact 取得して使用）。
3. **k=133/135 の反証**: w135/K1633 の「lcm ≈ 3.8e7 / 3.2e8 で
   実行不可能」は誤り。実際は L = 2,299,836 / 2,405,970 で
   （w135 が実行した k=178 の L=2,772,528 より小さい）、
   108..135 チャンク（28 行・64 秒）に含めて正常実行できた。
   w135 の next-candidate リストは閉じた。

## 実行内容

- **完全スイープ**: `node w133diff.js 108 135` / `136 160` /
  `161 180`（公表 w133diff.js blob 9937099b + w124.js blob
  86b866d5・行独立計算）。出力 `outputs/w136-setdiff-k*.txt` 3 件。
- **検証**: `w136check.js`（公表 w132.js の CFG 接頭辞を
  `function runD(` でカットして読み込み・bUniqueWindows/inUnion は
  公表 w134check.js から verbatim・ロジック再実装なし）。
  出力 `outputs/w136-check.txt`。

## 結果（すべて機械確認・outputs/w136-check.txt）

- w135 クロスチェック: growth entries 59（不一致 0）・per-row
  per-side dead pairs 111（不一致 0）。
- 事前登録予測 25/25 PASS（b89 窓 179,180 の only-88 = 8,8・
  only-44 = 0 維持・(30,90) の 109,110,115,116,133,135,154,163,164
  成長と 159,179,180 無成長・k=123 は 41|123 の flag 行で (44,88)
  成長 8・(42,84) out-of-union 9 行の無成長）。
- 精確性（growth rows == in-union rows・両方向・k≤180）:
  (44,88) 51=51・(34,82) 6=6・(42,84) 154=154・(30,90) 48=48。
  違反 0。(42,84) の out-of-union 行 108,123,124,133,134,139,163,
  164,179 はすべて無成長を確認。
- k≤180 diff-level dead totals（w134 公表 k≤107 + 今回チャンク）:
  dead₃₀=39,672・dead₃₄=35,182・dead₄₂=38,953・dead₄₄=39,494・
  dead₈₂=35,274・dead₈₄=41,403・dead₈₈=40,049・dead₉₀=40,267。
  宇宙行数 43,349（18,929 + 24,420）。only-44/34/42/30 は k≤180
  で 0 を維持（包含の持続）。

## 未来予測の事前登録（outputs/w136-pred-181-270.txt・w136pred.js）

k=181..270 の増分行を検証済み union ロジックで機械計算して
事前登録した（PREDICTION・計測ではない）。主要行:

- **(44,88)**: 187,204（17|k）・192,193,194 と 208,209,210（16-窓）・
  205（5·41・flag 差 p=41）・219（3·73）・233（233 ≡ 9 mod 16）・
  246（6·41）・**267,268,269（b89 第 3 窓・C89 第 3 発火 267=3·89
  の重複。L=1.88e7 で計算可能性に注意）**。
- **(30,90)**: 185（5·37・C37 第 3 発火）・189,190,191（27-窓）と
  190,191,192（19-窓）・209,210,211（19-窓）・216,217,218（27-窓）・
  222（6·37）。
- **(34,82)**: 249,250,251（b83 第 3 窓）まで増分なし。
- **(42,84)**: 5-窓が 3/5 の行を占める高密度（全リストは出力参照）。

lcm 事前確認つき（k=179 の L=5,639,574 が現在の実行済み最大。
181..210 の予測行は L ≤ 9.0e6 だが 219 以降は 1e7 超が増える）。

## w132.js truncation の修復（REPAIR-NOTE.md + w132-repaired.js 参照）

main の w132.js（63,885 bytes・blob 4412dd7a）は runD() 内で切断
した構文エラー状態（単一 commit 52614a47 由来）。今回:

- 切断点を特定（w130.js blob 0e7993ab との最長共通接尾辞 21,176
  bytes・切断位置 = w130.js の 56,568 bytes 目）。
- **修復版 w132-repaired.js** = 切断 w132.js + w130.js の残り 4,663
  bytes（usage 行のみ w132 用に置換）。元のバイト列は失われて
  いるため byte-exact ではないが、機能検証で公表値を完全再現:
  - `d82 4 57`: w130.js と出力 byte-identical（共有 CFG で
    エンジン全挙動一致）。
  - `d88/d84/d90 4 107`: dead = 17,397 / 18,027 / 17,495 で
    w134 公表 diff-level 値と完全一致・全 18,929 行 0 違反
    （witness battery・構成・単調性すべて 0 失敗）。
  - `d88/d84/d90 4 61`: 6,773 / 7,053 / 6,854 で w132 README
    公表値と完全一致。`d87/d93 4 61`: 1,291 / 1,267・
    d87 の collision 59:24 帰属も再現。
- main の w132.js は Provenance 保持のためそのまま残し、
  修復版を別ファイル w132-repaired.js として同ディレクトリに
  公表する（レシピ・検証結果は REPAIR-NOTE.md）。

## repo 整合性修復（envelope 化ファイルの raw 復元・20 件）

w134/w135 ホストが tool 読み取り結果の JSON envelope
（`{"path":...,"content":...}`）のまま push していたファイルを
inner content に復元した（すべて was_truncated=false・
file_size_bytes == returned_bytes を確認済み・内容の変更なし）:

- knowledge/items/K1632-window-theorem.md・K1633-window-predictions.md
  （SSOT・K1633 には k=133/135 反証の訂正注記を追記）
- research/experiments/w134-window-theorem-20261204/README.md・
  proof.md
- research/experiments/w135-window-predictions-20261204/README.md・
  outputs/ 14 件
- log/2026-12-04-w135-window-predictions.md

w133 以前・w134 log・w134 outputs は raw で無事。

## 再現

```sh
node w133diff.js 108 135   # w124.js 同ディレクトリ必須 (chunk 2,3: 136 160 / 161 180)
node w136check.js          # w134/w135 実験 dir の sibling が必要
node w136pred.js 181 270    # 予測（w132.js の CFG 接頭辞を読み込み）
node w132-repaired.js d88 4 107   # 修復ハーネス（w132 実験 dir）
```

## エピステミック状態

- スイープ・クロスチェック・精確性検査はすべて有限完全列挙に
  よる機械確認（diff-level・witness battery なし・行独立）。
  k=90..180 の死計数は diff-level（k≤89 は w133 でハーネス級）。
  ただし修復 w132-repaired.js による d84/88/90 の k≤107 再実行は
  ハーネス級（w134 diff-level 値と完全一致）。
- 「窓和集合 == 増分行」の精確性は有限観測（k≤180）。k>180 は
  予測（反証可能・w136-pred に事前登録）。tw2 の窓主張は
  tw2Lists の d ≤ 57 基線に従属（f=16/32/64/80/96 型の k > 57 では
  基線見直しが必要）。
- check.py/build.py は sandbox に repo 全体が無く未実行（慣例的開示）。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点
  UNKNOWN・verdict 不消費・WIN 行の裁定は chain owner 待ち。

## 次候補

1. k=181..210 掃引（w136-pred の検証・205/219/233 の flag 行と
   187/204 の C17 を優先）。
2. 267..269 の b89 第 3 窓（L=1.9e7・計算可能性の実測）と
   (34,82) 249..251 の b83 第 3 窓。
3. f=16/32/64/80/96 型の tw2Lists d≤57 基線見直し + k>61
   ハーネス拡張（f=97.. の diff-level 予測）。
4. 精確性の一般証明（4 ペア EXACT の理論化・FORM 定理経由の
   sufficiency 方向）。
