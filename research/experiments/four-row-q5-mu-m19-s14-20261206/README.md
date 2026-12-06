# 4×m・q=5 μ表の完結: μ(4,19)=15 の決定（Σ=14 完全排除）

date: 2026-12-06
lane: 高速レーン（q=5 μ表 m≥12 の決定・m19 実験〔Σ≤13 下界〕の続き）
status: computed（μ(4,19) = 15。q=5 の μ(4,m) 表は m=4..19 で完結、残る未確定は m=20 のみ）

## 主張

4×m 盤・q=5（禁止配置: 同一円・同一直線上の 5 点）における極大安全配置の
最小サイズ μ(4,m) の m=19 の値:

**μ(4,19) = 15**。

* 下界: Σ=0..13 は既刊の完全排除（m19 実験
  `four-row-q5-mu-m19-20261205/`・610 構成・11,439,082 ペア・unknown 0）。
  Σ=14 は本実験で**全 10 構成・8,284,950 固定行ペアを完全排除**
  （unknown 0・witness 0・タイリング完全）。よって μ(4,19) ≥ 15。
* 上界: K1501 の outer15 witness（15 石・profile (3,4,4,4)・rows
  `[[0,4,9],[5,6,9,16],[3,9,12,13],[5,6,9,10]]`）を本セッションで
  カタログ不使用幾何検証器（`verify_witness_q5.py`）で安全+極大を再検証し PASS。
  よって μ(4,19) ≤ 15。

**q=5 の μ(4,m) 表は m=4..19 で完結**:
8, 8, 8, 9, 10, 11, 11, 12, 12, 12, 12, 13, 13, 14, 14, 15
（m=4..19・最後の 3 つの 14,14,15 は m17,18 で 14・m19 で 15 に漸増）。
4×m μ表の残る未確定は **m=20 のみ**（上界 16 石・K1501/m12plus 実験記録）。

Σ=14 の構成は行キャップ 4（K1501 L1）から exactly 10 個:
(2,4,4,4) 型 4 構成（perm 0,4,7,9・各 662,796 ペア）と
(3,3,4,4) 型 6 構成（perm 1,2,3,5,6,8・各 938,961 ペア）。

## 手法

出版済み探索器 `search_mu5.js`（K1677 系譜のプロファイル別 2 固定行探索の
q=5 移植・m19 実験と同一・**不改変**）を m=19・Σ=14 に適用。
実行は PAIR_FROM/PAIR_TO チャンク分割（1 コア cgroup のためシングルプロセス）。

**2 セッション協調の正直な記録**: 本掃引は同一の毎時タスクの
2 回の実行にまたがって完了した（chunk 記録は両ホスト分を同梱）。

* prev セッション（2026-12-05・kit `_fastlane-q5-m19-s14-kit/`）:
  perms 1,2,3,6,8 を完走・perms 0,4,5 を一部走査。ただし v1 ドライバの
  不具合（OUT をエクスポートせず node に渡らなかった）で perms 4,5,7,9 の
  一部チャンクは JSONL レコードを紛失（`.log` の集計行のみ残存・v2 で修正済み）。
* 本セッション（2026-12-06）: perms 0,4,7,9 を完走（計 2,651,184+662,796×3... 
  正確には perm 0: 662,796・perm 4: 662,796・perm 7: 662,796・perm 9: 662,796）、
  perm 5 の紛失ギャップ [0,330000) を再走査（330,000 ペア）。
  環境リセット 1 回（チャンク記録は kit に退避済みで被害ゼロ）。

## 検証（すべて PASS）

1. **較正（カタログ）**: `calib` モード m=4..20 全一致
   （m=19: 434 円・内訳 5 点 152・6 点 266・8 点 16・7 点円は m=4..20 で不存在）。
2. **タイリング検証** (`scripts/verify_tiling.py`): 全 10 構成について
   出版チャンク記録の区間和集合が [0, permPairs) を過不足なく被覆
   （union = 8,284,950・unknown 0・witnesses 0・重複は perms 0..4 の
   2 ホスト二重走査のみ）。
3. **ホスト間一致** (`scripts/xhost_check.py`・`output/xhost/xhost_report.json`):
   * (a) perms 0..3 は両ホストが**フルペア空間を独立完走**し、
     pairs/eliminated/**nodes 総和**（チャンキングに依存しない探索不変量）が
     完全一致: 84,594,824 / 55,279,859 / 31,447,633 / 44,460,617。
   * (b) perms 6, 8 の chunk [0,300000) を本セッションが再走査し
     prev レコードと**byte-identical**（md5 `5013e213…`/`a4878dc7…`）。
   * (c) perms 4, 7, 9 は prev の紛失レコーチャンクの `.log` 集計
     （unknown 0・witnesses 0）と本セッションのフル走査が一致。
     perm 5 は本セッションの [0,330000) 再走査レコードが prev の同範囲
     `.log` 集計（330,000 ペア・unknown 0・witnesses 0）と一致。
4. **陽性対照 controlW** 5/5（`output/controlw_node.json`）:
   m=15..18 の μ witness 4 件 + K1501 m=19 upper witness 1 件の
   2 最小行固定から探索器が witness 完了を再発見。
5. **幾何検証** 5/5（`output/controlw_geometric.json`）:
   上記 5 witness をカタログ不使用 Fraction 幾何で安全+極大を直接検証
   （m=19 上界 witness を含む）。
6. **stage2（独立 Python 再排除）** 4 サンプル × 30,000 ペア
   （`output/stage2/stage2_p{0,1,5,9}.json`）: 両プロファイル型・両ホストの
   掃引から searched ペアを独立実装（`verify_stage_q5.py`・Node とコード共有なし）
   で再探索し全件 eliminated・unknown 0。計 120,000 ペア。
   （prev セッション dump 2 件〔md5 のみ同梱〕+ 本セッション生成 dump 2 件〔同梱〕）
7. **決定性**: perm 9 [300000,330000) の再実行が byte-identical
   （`output/xhost/det_p9_300000_330000.jsonl`・md5 `cb7d70b4…`）。
   さらに (a)(b) のホスト間一致がチャンキングを跨ぐ決定性の強い証拠。
8. **stage1（quickfail 分類対照）は空**: Σ=14 の全チャンクで quickfail=0
   （全ペアが quick check を通過し full search で排除された）ため
   比較対象が存在しない。開示のために記録。

## 範囲と限界

有限機械列挙（q=5・m=19・Σ=14・全 10 構成・全ペア）。完全性は出版済み
E 特徴づけ（L4）と円カタログ（盤上 ≥5 点円・m=19 で 434 個）に依拠
（m19 実験と同一の依拠構造）。Σ=15 の witness 全数 census は本実験の
範囲外（μ 決定には K1501 witness の存在確認のみが必要・上記 5 で検証済み）。
m=20 は open（上界 16 石・下界は未確定）。

check.py / build.py は本 sandbox では実施していない（repo 全体が
sandbox に無いため・慣例的開示）。

## 再現コマンド

```sh
node scripts/search_mu5.js calib                     # census m=4..20
# 1 chunk: perm P, pairs [FROM,TO)
OUT=...jsonl PAIR_FROM=FROM PAIR_TO=TO node scripts/search_mu5.js run 19 14 P $((P+1))
python3 scripts/verify_tiling.py output/chunks        # tiling PASS
python3 scripts/xhost_check.py output/chunks output/xhost   # cross-host PASS
node scripts/search_mu5.js controlW output/controlw_witnesses.jsonl
python3 scripts/verify_witness_q5.py output/controlw_witnesses.jsonl
# stage2（dump は output/stage2/・result_p*.json はチャンク記録から構築）
SEARCHED_PREFIX=output/stage2/dump_p9 RESULT_FILE=output/stage2/result_p9.json \
  python3 scripts/verify_stage_q5.py stage2 19 14 9 30000
```

## ファイル

- `scripts/search_mu5.js` — 出版済み探索器（m19 実験と同一・不改変）
- `scripts/verify_stage_q5.py` — 独立 Python 検証器（同上・不改変）
- `scripts/verify_witness_q5.py` — カタログ不使用幾何検証器（同上・不改変）
- `scripts/verify_tiling.py` — チャンク記録のタイリング検証（本実験新規）
- `scripts/xhost_check.py` — ホスト間一致レポート（本実験新規）
- `scripts/drive1.sh` — 本セッションのチャンクドライバ
- `scripts/run_chunk_prev_session.sh` — prev セッションのドライバ（出典記録）
- `output/summary_s14.json` — 全 10 構成の統合統計
- `output/chunks/*.jsonl` — 全チャンク記録（prev 25 + 本セッション 14）
- `output/xhost/` — ホスト間一致レポート・再走査レコード・prev の紛失レコードチャンクの `.log`
- `output/stage2/` — stage2 検証 4 件・result_p*.json・dump 2 件と md5
- `output/controlw_*.json` — 陽性対照（Node controlW 5/5・幾何 5/5）
- `output/MANIFEST-sha256` — 全ファイルの sha256
