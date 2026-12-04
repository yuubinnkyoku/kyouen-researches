# μ(4,15) = 19 の決定（2不足行探索）+ (4,5,5,4) 型 Σ=18 極大の m=10..16 存在表

作成: 2026-12-04。高速レーン。

## 主張

1. **μ(4,15) = 19**（q=6・4×15 盤・極大安全配置の最小サイズ）。
   - 下界 μ ≥ 18 は既刊（four-row-q6-bounds-m10-m15-20261204: m=15 の per-A
     完全排除で内側行 (y=1,2) 常に満杯 5 石・外側行 (y=0,3) ≥ 4 石・全 unknown=0）。
   - 上界 μ ≤ 19 は既刊の 19 石 witness（rows [0,1,4,6],[4,5,8,9,11],
     [2,3,6,11,12],[3,4,5,9,10]）。本実験の独立幾何検証器でも PASS。
   - **本実験の新規部分**: Σ=18 の極大安全配置は行構造がちょうど (4,5,5,4)
     （内側行満杯・外側行2本とも4石）に限られるため、外側行2本を同時に固定する
     **2不足行探索**で Σ=18 が空であることを完全列挙で確定:
     全 (A0, A3) ペア 1,863,225 組（C(15,4)²）を走査し、
     quickfail 1,734,743 + 探索完了排除 128,482・unknown 0・witness 0。
     よって μ(4,15) ∉ {18} → **μ(4,15) = 19**。
2. **(4,5,5,4) 型 Σ=18 極大の存在表（m=10..16）**:

| m | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|----|----|----|----|----|----|----|
| (4,5,5,4) 極大 | **存在** | なし | なし | なし | なし | なし | なし（負対照） |

   - m=10: 18 石 witness を発見（rows [0,1,2,3],[3,5,6,7,8],[0,3,5,6,8],
     [3,5,6,9]）。独立幾何検証器 PASS（安全: 6 点共円なし・行 ≤5、
     極大: 全 22 空セルブロック）。μ(4,10) ≤ 16 は不変（μ は最小値）。
   - m=11..15: 各盤幅で全ペアを走査し witness 0・unknown 0（m=15 は上記の
     μ 決定そのもの。m=11..14 は行構造 (4,5,5,4) 型の非存在という構造データで、
     μ 境界は他の行構造（例: (4,4,5,5)）を排除しない限り変わらない）。
   - m=16: μ(4,16)=20 は既刊（K0302: M_{4,6}=16）なので (4,5,5,4) が
     存在しないことは**負の対照**として機能（枠組みが既証明値と矛盾しないことの
     機械検証）。

## 手法（2不足行探索）

Σ=18 極大 = (A0, A1, A2, A3), |A0|=|A3|=4, |A1|=|A2|=5 のみ。A0, A3 を固定すると:

- **安全性**: カタログ円 c（4×15 で 162 個の ≥6 点円）ごとに
  f[c] + a12[c] ≤ 5（f[c] = A0∪A3 の c 上の石数 ≤ 4、a12[c] = 行1,2 の石数）。
  6 点共線は水平行のみ（非水平直線は 4 行を各 ≤1 回）で行容量 ≤5 に吸収。
- **極大性**: 行1,2 は満杯（5 石）なので自分の行の空セルは自動ブロック
  （6 石目は 6 共線）。行0,3 は 4 石なので全空セル（各 11）が**円ブロック必須**:
  空セル x を含むカタログ円 c で f[c] + a12[c] = 5 となるものが存在。
  安全性から a12[c] ≤ 5−f[c] なので、ブロック円では a12[c] = 5−f[c] がちょうど成立。
- **quick check**: 各空セル x について f[c] + cnt12[c] ≥ 5（cnt12 = c の行1,2
  格子点数 ≤ 4）を満たす円が存在しなければ即排除（1,734,743 ペア）。
- **内側探索**: 残り 128,482 ペアについて、需要（22 空セル）× 選択肢
  （円 c と c∩行{1,2} の (5−f[c])-部分集合）の分枝探索（行容量・円容量で
  枝刈り、失敗状態メモ化）。全需要充足後、行1,2 をちょうど 5+5 になるよう
  安全に充填（バックトラック付き）。witness 発見で終了、なければ排除。
  実測では全ペアが ≤16 ノードで排除（max 16・総 438,596 ノード・16 秒）。

## 検証スタック

1. **円カタログ較正**: 円生成（既刊 q48_q6_exclusion.js から verbatim）が
   m=6..16 の既知 census 17,24,35,46,61,76,95,114,137,162,191 と完全一致。
2. **正の対照**: 公表 19 石 m=15 witness の行0,3 を固定すると内側探索が
   19 ノードで**公表 witness 自身の行1,2 を再発見**（制御出力参照）。
   また行3 が満杯の場合にその空セルが自動ブロックになる需要定義の修正を
   デバッグで発見・修正（debug_log 参照）。
3. **負の対照**: m=16 全 3,312,400 ペア・witness 0・unknown 0
   （既刊 μ(4,16)=20 と整合）。
4. **独立実装による全数検証（m=11..15 の各盤幅）**:
   - **Stage 1（quick check）**: 独立 Python 実装（三点組→Fraction 円の
     全然別手法でカタログ構築 → 162/137/114/95/76 円が Node 側と一致 →
     全ペアの quick check を再計算）が Node の searched ペア集合と
     **完全一致**（m=15: 128,482/128,482・過不足 0、m=11..14 も同様）。
   - **Stage 2（内側探索）**: 独立 Python 実装（frozenset 状態・
     itertools.combinations 選択肢・独自充填ルーチン）が
     **searched ペア全件**（m=15: 128,482・m=11..14 も全件）を再探索し
     全て eliminated・unknown 0・witness 0。
5. **独立幾何検証器**（verify_mu415.py・Fraction 厳密・カタログ不使用）:
   m=10 の 18 石 witness と公表 m=15 19 石 witness が PASS
   （6 点共円なし + 全空セルブロックを三点組円の from-scratch 再計算で確認）。
   ※ 実装中に on_circle の行列式展開バグ（Laplace 展開の誤実装）を発見・修正。
   修正後は両 witness とも PASS。
6. **決定性**: 反復順序固定。m=15 再実行で全統計一致
   （searched ペア CSV の sha256 が同一: 28e84ded…）。

## 範囲と限界

- μ(4,15)=19 の主張は「既刊 per-A 排除（m=15・全 unknown=0）により Σ=18 ⟹
  行 (4,5,5,4)」という帰着に依存する。この前提は four-row-q6-bounds-m10-m15
  の出版済み機械検証済み結果（本実験で再証明はしない）。
- m=11..14 の「(4,5,5,4) 型なし」は行構造が (4,5,5,4) の場合に限る。
  Σ=18 の他の行構造（例: (4,4,5,5)）や Σ=16,17 の排除は含まないため
  μ(4,10..14) の境界は本実験では変わらない（m=14 は (4,5,5,4) 型が
  消えたので Σ=18 は残り (4,4,5,5) 系等のみ）。
- m=10 は最初の witness で停止（存在のみ主張、個数は未集計）。
- 11×11 との接続: なし（固定幅4行の μ が主価値）。

## 再現

```bash
node scripts/mu415_twotarget.js calib                 # census m=6..16 全一致
node scripts/mu415_twotarget.js control               # 公表 witness 再発見
node scripts/mu415_twotarget.js search 16 20000000    # 負対照 m=16 (~35s)
node scripts/mu415_twotarget.js search 15 20000000    # μ(4,15) 決定 (~16s)
for m in 10 11 12 13 14; do node scripts/mu415_twotarget.js search $m 20000000; done
python3 scripts/verify_quickcheck.py 15 m15_searched_pairs.csv   # Stage 1 全ペア独立再計算
python3 scripts/verify_search_sample.py 15 m15_searched_pairs.csv 1  # Stage 2 全件独立再探索
python3 scripts/verify_mu415.py output/w_m10_4554.json            # witness 幾何検証
```

searched ペア CSV（DUMP_SEARCHED=m15_searched_pairs.csv で生成、
sha256 28e84ded9f05d6aea4dd1363f03bfe8c4116e851683c36887be5bf2cbaa58e1a・
128,482 行）は容量のため本体には同梱せず、上記コマンドで決定的に再生成できる。
m=11..14 の CSV の sha256 は output/checksums.txt 参照。

## ファイル

- `scripts/mu415_twotarget.js` — 2不足行探索器（円生成は既刊 verbatim）
- `scripts/verify_quickcheck.py` — Stage 1 独立検証（三点組円カタログ・全ペア）
- `scripts/verify_search_sample.py` — Stage 2 独立検証（独立内側探索）
- `scripts/verify_mu415.py` — 幾何検証器（Fraction・カタログ不使用）
- `output/calib_census.json` — カタログ較正 m=6..16
- `output/control_m15_published_witness.json` — 正の対照（witness 再発見）
- `output/m10_result.json` … `m16_result.json` — 各盤幅の全走査結果
- `output/w_m10_4554.json` + `verify_m10_witness.log` — m=10 18石 witness と検証
- `output/w_m15_published19.json` + `verify_m15_published.log` — 公表 witness の再検証
- `output/quickcheck_verify_m11..15.log` — Stage 1 独立検証（全て exact_match）
- `output/search_sample_verify_m11..15.log` — Stage 2 独立検証（全て PASS）
- `output/checksums.txt` — searched ペア CSV の sha256
