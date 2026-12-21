# planar-k2d-saturation-a7-20261207 — (7,16)=21・m_stab(7)=16 の決定と (7,15)/(7,14) の 3a 非存在

K1784 (a=6 レーン) の後続。同じ pack_enum2 決定手続き（incremental catalog
pruning・L0 分割・checkpoint/resume）で a=7 の飽和検証を完了した。

## 主結果

| 主張 | 値 | 根拠 |
|---|---|---|
| K_2D(7,16) | **21 = 3a** | 21点 witness（SA 発見・catalog-free Fraction 検査 safe）+ 2D 予算定理上界 21 |
| K_2D(7,15) | **20** | 21点安全集合の有限完全列挙 found:false（≤20）・20点 witness で ≥20 |
| K_2D(7,14) | ≤ 20 | 同手続き found:false（旧実装と nodes 桁一致） |
| m_stab(7) | **16 = 2a+2** | (7,16)=21 と (7,15)<21 と埋め込み単調性 |

飽和列: m_stab(2)=5, (3)=7, (4)=9, (5)=12, (6)=13, **(7)=16**。
飽和則予想 m_stab(a)=2a+1 の**第2反例**（a=5 に続き）。修正予想:
偶数 a（と a=3）は 2a+1・奇数 a≥5 は 2a+2（予測: m_stab(8)=17・m_stab(9)=20）。

## 構成要素

- `scripts/pack_enum2.js` — 列優先反復 DFS（C1/C2/行帽の前段フィルタ + catalog
  の適用時点強制・完全バックトラック checkpoint/resume・L0LO/L0HI 分割・y 反射
  標準形）。本キット版は **v2.1/v2.2**（下記2バグ修正済み）。
- `scripts/pack_enum2_py.py` — 独立 Python 再実装（コード非共有・候補順序まで
  JS と一致）。(6,12) 分割 [0,55) を完走し JS と nodes/dead 完全一致。
- `scripts/count_to_position.js` — checkpoint 保存点と正確に同じ位置で
  nodes/dead を再現する位置指定計数器。較正2点 EXACT。
- `scripts/hunt20_sa.js` — SA witness ハンター（列/行キャップ≤3 硬制約・
  スコア=完成禁止組数・score 0 で安全 witness）。(7,16) 21点 witness を
  seed 2・296.8s で発見。ヒューリスティック: 失敗は何も証明しない。
  発見 witness は catalog-free Fraction 検査で厳密下界に昇格。
- `scripts/test_pending.js` — 旧 resume の保留候補を prefix 再生で検査する
  ツール。旧 w0 の2回死亡時の保留候補（120・83）はいずれも dead-end。
- `scripts/gen_catalog.js` — catalog 生成・検証器（det[[x²+y²,x,y,1]]=0）。
- `scripts/verify_catalog_fraction.py` — Fraction 外心による catalog 両方向検査。
- `scripts/verify_witness.py` — catalog-free Fraction 3D 幾何による witness 独立検査。

## pack_enum2 の2バグ（本レーンで発見・修正・較正）

1. **v2.1: L0 分割がメタデータ専用**。旧 v2 の L0LO/L0HI は checkpoint の
   l0lo/l0hi フィールドへの記録と resume 一致検査にだけ使われ、level-0 候補
   リストの制限には使われていなかった（main loop は常にフル l0 を走査）。
   分割のつもりの並列化が無効で、各 worker が全空間を重複探索していた。
   **結果の健全性には影響しない**（各 worker が完全な全空間探索になるため）。
   K1784 の (6,13)/(6,12) は分割なし単発実行のため無影響。
   修正: `l0full.slice(L0LO, L0HI)` + level-0 resume の slice-relative 逆算。
   較正: (6,12) フル実行が出版値と完全一致した上で、分割 [0,55)+[55,110) の
   nodes/dead 和がフル実行と完全一致
   （69,398,835+36,748,195 / 69,083,386+36,581,158 = 106,147,030 / 105,664,544）。
2. **v2.2: resume が保留候補を丸ごとスキップ**。checkpoint は「候補を fetch して
   nodes に計上した直後・applyTriple の前」に保存されるが、旧 resume は
   `idxArr[x] = ck.nextIdx`（fetch 済み index の次）から再開するため、保存瞬間に
   保留中だった候補が二度と処理されない。失敗候補なら dead が 1 だけ欠け、
   成功するはずだった候補なら**部分木全体を黙って喪失**（陰性主張に致命的）。
   修正: `idxArr[x] = ck.nextIdx - 1; nodes--`。
   較正: (6,12) 分割 [0,55) の fresh 完走と resume 完走が nodes/dead とも完全
   一致（69,398,835 / 69,083,386・JS・Python 両方）。旧コードの再現では
   dead がちょうど 1 だけ欠けることを確認（calv2_sAr vs calv2_sAr2）。
   K1784 の (6,13)/(6,12) は resume なしのため無影響。旧 w0（下記）は
   旧 resume で 2 回再開していたため test_pending.js で両死亡時の保留候補を
   検査: いずれも dead-end で部分木の喪失なし（dead 計数のみ −2 として開示）。

## catalog の検証

- 7×15 catalog（56,294 組・sha256 `6ed698f4…`）: verify_catalog_fraction.py で
  **PASS**（D1 0違反・D2 独立全列挙 56,294 組と集合一致）。
- 7×14 catalog（46,390 組・sha256 `f7f22cea…`）: 同検査 **PASS**。
- 7×16 catalog（67,590 組・sha256 `548cc6f7…`）: gen_catalog.js --verify
  （det 法の健全性+完全性両方向）**PASS** に加え Fraction 両方向検査も **PASS**
  （output/catverify_7x16.json・D2 独立全列挙 67,590 組一致）。
- 6×12 catalog は出版済み sha256 `05044051…` と一致を再確認（較正用）。
- catalog ファイル自体はサイズのため非出版。sha256 pin で同梱
  gen_catalog.js から byte-identical 再生成可。

## (7,15) の実行体制と被覆

level-0 空間は y 反射標準形で 231 候補。最終被覆（すべて v2.1/v2.2・全 found:false）:

| split | 範囲 | nodes | wall | 出力 |
|---|---|---|---|---|
| f0 | [0,45) | 9,032,886,635 | 1,526.7s | output/pack_7x15_f0.json |
| f45 | [45,90) | 5,141,782,600 | 1,112.4s | output/pack_7x15_f45.json |
| s90 | [90,137) | 4,958,647,832 | 1,187.0s | output/pack_7x15_s90.json |
| s137 | [137,184) | 3,621,495,652 | 1,089.1s | output/pack_7x15_s137.json |
| s184 | [184,231) | 2,384,363,847 | 777.8s | output/pack_7x15_s184.json |

5分割の和が [0,231) を余すところなく被覆する（合計 25,138,576,566 nodes・すべて found:false）。加えて旧 v2 コードの全空間
worker w0 が [0,122) を 17,076,322,304 nodes で走査し found:false
（output/ck_7x15_w0_final.json・output/log_7x15_w0.txt・resume 2回の死亡時
checkpoint が output/w0_death{1,2}.ck.json・保留候補検査は test_pending.js）。
旧コード側は dead が resume 起因でちょうど 2 だけ少ない（いずれも dead-end
候補の再計上抜き・探索範囲は無傷・上記 test_pending 検査済み）。

## (7,14) の実行

旧 v2 単発実行（K1784 セッション）: found:false・4,096,018,654 nodes・260s。
本キットの v2.1/v2.2 再実行（L0 2分割・raw 同梱）:

| split | 範囲 | nodes | wall |
|---|---|---|---|
| a | [0,91) | 2,771,608,567 | 787.7s |
| b | [91,182) | 1,324,410,087 | 416.5s |

nodes 和 = **4,096,018,654** が旧実行と桁まで一致（バグ修正を跨ぐ再現）。
両分割とも found:false。

## (7,16) の決定

上界: K1758 2D 予算定理で min(21, 48, 27, 21) = 21。
下界: SA ハンター seed 2 が 21点 witness
`[0,1,4,8,18,26,29,38,47,49,52,60,69,72,80,90,93,103,105,107,111]`
（各列ちょうど3点・行≤3）を 296.8s・2,657,487 moves で発見（seed 1 は300s
予算で best_score 1 に届かず）。catalog-free Fraction 3D 検査
（C(21,4)=5985 組）で 0 違反 → K_2D(7,16) ≥ 21。よって **= 21**。

## K_2D(7,15) = 20 の決定

上界 20（21点の完全列挙 found:false・上記5分割）。下界 20: SA seed 2 が
20点 witness
`[1,6,9,10,19,20,23,27,40,42,43,52,61,64,73,81,93,95,98,102]`
を 254.0s・1,233,591 moves で発見（seed 1 は 300s で best_score 1・不発）、
Fraction 検査（C(20,4)=4845 組）0違反。**K_2D(7,15) = 20**。
19点 witness（seed 12・53.7s・C(19,4)=3876 組 0違反）と 18点 witness も
別系統として同梱・検証済み。

## 交叉検証（py prefix 一致）

(7,15) の JS 完走は単実装になるため、独立 Python 実装の budget-run checkpoint
4 点（88,145,920 / 31,588,352 / 63,111,168 / 88,473,600 nodes 地点・旧
全空間順序で実施）を count_to_position.js が nodes/dead とも EXACT 再現
（output/ctp_target_7x15_*.json）。count_to_position 自体は JS ckpt・py ckpt
各1点で較正 EXACT（output/ctp_cal_*.json）。Python 全領域完走（~28.5B nodes）
は未実施・将来課題（エピステミック状態参照）。

## 再現手順

```sh
node gen_catalog.js 7 14 > quads_7x14.json   # sha256 f7f22cea…
node gen_catalog.js 7 15 > quads_7x15.json   # sha256 6ed698f4…
node gen_catalog.js 7 16 > quads_7x16.json   # sha256 548cc6f7…
python3 verify_catalog_fraction.py 7 14 quads_7x14.json catverify_7x14.json
python3 verify_catalog_fraction.py 7 15 quads_7x15.json catverify_7x15.json
node gen_catalog.js 7 16 --verify quads_7x16.json
# (7,14) JS: L0 2 分割（l0=182）
L0LO=0  L0HI=91  node pack_enum2.js 7 14 quads_7x14.json ck_a.json 21600000
L0LO=91 L0HI=182 node pack_enum2.js 7 14 quads_7x14.json ck_b.json 21600000
# (7,15) JS: L0 5 分割（l0=231）
L0LO=0   L0HI=45  node pack_enum2.js 7 15 quads_7x15.json ck_f0.json  7200000
L0LO=45  L0HI=90  node pack_enum2.js 7 15 quads_7x15.json ck_f45.json 7200000
L0LO=90  L0HI=137 node pack_enum2.js 7 15 quads_7x15.json ck_s90.json 7200000
L0LO=137 L0HI=184 node pack_enum2.js 7 15 quads_7x15.json ck_s137.json 7200000
L0LO=184 L0HI=231 node pack_enum2.js 7 15 quads_7x15.json ck_s184.json 7200000
# (7,16) witness（SA・ヒューリスティック）
node hunt20_sa.js 7 16 21 2 600000 quads_7x16.json
# witness 独立検査
python3 verify_witness.py wit_7x16_k21_s2.json
# prefix 交叉検証（例）
L0LO=0 L0HI=231 python3 pack_enum2_py.py 7 15 quads_7x15.json py_ck.json 900000
node count_to_position.js 7 15 quads_7x15.json py_ck.json
```

実行環境: Vibe sandbox (node v22, Python 3.12, 2 core)。

## エピステミック状態

K_2D(7,16)=21 は witness + 証明済み予算上界で厳密。(7,15)/(7,14) の 3a 非存在は
有限完全列挙（JS v2.1/v2.2 単実装 + 旧 v2 コード交叉検証 + py prefix 4 点一致 +
較正バッテリ + catalog 両方向検証）。(7,15) の Python 全領域完走は未実施
（~28.5B nodes・py 速度で時間非現実的・将来セッション課題）。修正飽和則予想は
有限データ（a=2..7）に基づく予想。K_2D(7,15) の 19 vs 20 は未決。標準 11×11
空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は全時点
UNKNOWN・verdict 不消費・check.py/build.py 未実行（sandbox に repo 全体なしの
慣例開示）。K番号は統合時に再採番される場合がある（AGENTS.md 規約）。
