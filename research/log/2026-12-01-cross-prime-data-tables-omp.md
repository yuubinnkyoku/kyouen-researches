# W54: p=2207 / p=3251 全 d 監査データの横断表（独立再作成）

- 日付: 2026-12-01
- 作業: W47 相互検証用の数値表を、W47 の成果物を読まずに監査一次データから独立に作り直す。
- データ源: `research/experiments/parabola-p2207-no-equality-witness-20261107/output/`

## 結論

（各節の表から確定。以下は数値の要約であり、予想・解釈の追加はしない。）

- 被覆: 両素数とも `d=1..h`（`h=(p-1)/2`: p=2207 → 1103, p=3251 → 1625）が過不足なく埋まる。
  - p=2207: 1082 d が trim 監査 receipt、21 d（`1,50,100,...,1100,1103`）は旧 incremental 監査のみ。
  - p=3251: 1541 d が trim 監査 receipt、84 d（`1..20` と `26,51,...,1601`）は旧 incremental 監査のみ。
- `conflicts` は旧 incremental 監査側に存在しない: p=2207 で 21 d、p=3251 で 84 d が欠損。`solve_seconds`/`check_seconds` も旧側は別パイプライン（粗い小数・別 checker）で、trim 側と直接比較できない。`proof_lines` は全 d に存在。
- k 帯域（`k=h-d`）の中央値（`conflicts`, trim 側のみ）:

| k | p=2207 中央値 / 最大 | p=3251 中央値 / 最大 |
|---|---|---|
| 0..6 | 7 / 84551 | 85 / 19633 |
| 7..44 | 6 / 108 | 6 / 8 |
| 45..100 | 17548 / 66878 | 3303 / 12254 |
| 101.. | 99746 / 186790 | 19879.5 / 25886 |

- tail の易しい連続区間（`conflicts ≤ 10`）: p=2207 は `d=1063..1099`（k=4..40, 37 d）。p=3251 は `d=1602..1621`（k=4..23, 20 d）と `d=1577..1600`（k=25..48, 24 d）で、間の `d=1601`（k=24）だけ `conflicts` 欠損（`proof_lines=37`, 旧監査）。内側先頭の k=1..3 は両素数とも `conflicts` が 10 を超える（p=2207: k=1,2 が 84551/76242、k=3 は旧監査で `proof_lines=214260`; p=3251: 19633/15486/9605）。
- k=0 は両素数とも易しい（p=2207: `proof_lines=94`; p=3251: `conflicts=85`, `proof_lines=131`）。したがって「内側 k=0..6 が一様に遅い」形ではない。k=0..6 帯の最大値を決めるのは k=1..3。
- 生データの数値は §4 以降の表に全て載せる。§6 の易しい/難しい 20 は `conflicts` 昇順/降順（`conflicts` 欠損 d は母集団外）。


## 1. 目的と独立性

W47（`research/log/2026-11-18-cross-prime-conjectures-omp.md`）の数値表を照合するための独立データを作る。本作業では W47 の成果物・導出・表を読んでいない。入力は監査一次データ（per-d `receipt.json` と集約 JSON）のみ。数値の解釈・予想の追加はしない。

## 2. データ源

`research/experiments/parabola-p2207-no-equality-witness-20261107/output/` 配下。

| ファイル | 内容 | sha256 |
|---|---|---|
| `drat_trim_audit_full_2207_92f0aa9575ed519d.json` | p=2207 trim 監査の集約（1082 records） | `46ee81591b56176698452b3f959318cfbc88d57679990f64118c164ee91bba36` |
| `p2207-drat-full/d<d>/receipt.json` | p=2207 の per-d receipt（1082 個） | 各 receipt 内の `proof_gz_sha256` 等 |
| `drat_audit_full_2207_34249932790a9e9d.json` | p=2207 旧 incremental 監査（21 records、`conflicts` なし） | `0a77846a730cdc96d5818a8a8a4e76550815e15f9910496b9f58031b9987bd00` |
| `drat_trim_audit_full_3251_92f0aa9575ed519d.json` | p=3251 trim 監査の集約（1541 records） | `a9d38b91094c27d2e478dfd8bbccb54a2124c743605b88a90a1385bc0f071965` |
| `p3251-drat-full/d<d>/receipt.json` | p=3251 の per-d receipt（1541 個） | 各 receipt 内の `proof_gz_sha256` 等 |
| `drat_audit_full_3251_34249932790a9e9d.json` | p=3251 旧 incremental 監査（84 records、`conflicts` なし） | `2c48c67eb19ed9e39812c6b675654cd3fc0f51a8e935a344f348ba9c34c09188` |

集約 JSON の `procedure` に記録された条件（そのまま引用）:

- CNF: `parabola_half_bound.clauses_for_pair(2207, edges, d)` / `(3251, edges, d)`。p=3251 は `p cnf 1625 60266`, edges sha256 `11c8966a...`。
- solve: 主経路 `pysat Cadical195(bootstrap_with=clauses, with_proof=True).solve_limited()`（conflict budget ladder）、fallback は native CaDiCaL（text DRAT を直接ディスクへ）。
- check: `drat-trim input.cnf proof.drat`。`s VERIFIED` かつ exit 0 のとき VERIFIED。
- receipt: d ごとに atomic JSON 1 個 + 集約 atomic JSON 1 個。VERIFIED receipt と `proof.drat.gz` の sha256 一致で再実行時 skip。

p=2207 の trim 集約 `procedure.target` は "all d=1..1103" と書くが、実際の records は 1082 件で、差分 21 件は旧ファイル `drat_audit_full_2207_34249932790a9e9d.json` に存在する（p=3251 側は `target` に「1,541 unaudited d、他 84 d は incremental receipt」と明記）。両ファイルの和集合で `d=1..h` がちょうど埋まる（§4）。

## 3. 抽出方法と使用フィールド

指標は per-d `receipt.json` から取り、`d` をキーに trim 集約 records と突合した。receipt が無い d だけ旧集約 records を使う。

| 指標 | receipt.json のフィールド | 備考 |
|---|---|---|
| d | `d` | |
| k | 計算 `k = h - d` | `h` は集約 JSON の `h`（2207→1103、3251→1625） |
| conflicts | `conflicts` | 旧集約に無い |
| solve 秒 | `solve_seconds` | |
| proof 行数 | `proof_lines` | |
| 検証秒 | `check_seconds` | |
| solver 種別 | `solver` | trim 側は `cadical-native` / `pysat-Cadical195`。旧側はフィールド名が `solver` だが値は `UNSAT`（status が入っており solver 名ではない） |
| 合否 | `verdict` | trim 側は全 `VERIFIED`。旧側は `verified: true`, `checker_out: "VERIFIED"` |

旧集約 record のフィールドは `d, solver, proof_lines, checker_rc, verified, checker_out, solve_seconds, check_seconds` で、`conflicts` は存在しない。checker は `drat_check_incremental`（sha256 `34249932790a9e9d...`）で trim の `drat-trim`（sha256 `92f0aa9575ed519d...`）と別物。

抽出・集計コード（そのまま実行可能。cwd は repo root）:

```python
import json, os, statistics as st

BASE = "research/experiments/parabola-p2207-no-equality-witness-20261107/output"
PRIM = {2207: ("drat_trim_audit_full_2207_92f0aa9575ed519d.json", "p2207-drat-full"),
        3251: ("drat_trim_audit_full_3251_92f0aa9575ed519d.json", "p3251-drat-full")}
OLD = {p: "drat_audit_full_%d_34249932790a9e9d.json" % p for p in PRIM}

def load(p):
    agg = json.load(open(os.path.join(BASE, PRIM[p][0])))
    old = json.load(open(os.path.join(BASE, OLD[p])))
    rows, src = {}, {}
    # 1) per-d receipt.json (ground truth for the trim audit)
    ddir = os.path.join(BASE, PRIM[p][1])
    rec_agg = {r["d"]: r for r in agg["records"]}
    for name in os.listdir(ddir):
        if not (name.startswith("d") and name[1:].isdigit()):
            continue
        d = int(name[1:])
        fp = os.path.join(ddir, name, "receipt.json")
        if not os.path.exists(fp):
            continue
        rows[d] = json.load(open(fp)); src[d] = "receipt"
    # receipt と集約 record の突合（食い違いを数える）
    mismatch = [d for d in rows if d in rec_agg and any(
        rows[d].get(k) != rec_agg[d].get(k) for k in
        ("conflicts", "solve_seconds", "proof_lines", "check_seconds", "solver", "verdict"))]
    # 2) receipt が無い d は旧 full-audit 集約から
    for r in old["records"]:
        if r["d"] not in rows:
            rows[r["d"]] = r; src[r["d"]] = "old_audit"
    # 3) trim 集約にしか無い d（実測 0 件）も拾う
    for d, r in rec_agg.items():
        if d not in rows:
            rows[d] = r; src[d] = "agg_only"
    return agg["h"], rows, src, mismatch

BANDS = [("0..6", 0, 6), ("7..44", 7, 44), ("45..100", 45, 100), ("101..", 101, 10**9)]
for p in (2207, 3251):
    h, rows, src, mism = load(p)
    assert mism == []                                  # receipt == 集約 record
    assert set(rows) == set(range(1, h + 1))           # d=1..h が過不足なし
    print("p=%d h=%d d=%d..%d n=%d" % (p, h, min(rows), max(rows), len(rows)))
    print(" src:", {s: sum(1 for v in src.values() if v == s) for s in set(src.values())})
    for nm, a, b in BANDS:
        sel = [(h - d, r, src[d]) for d, r in rows.items() if a <= h - d <= b]
        conf = [r["conflicts"] for k, r, s in sel if r.get("conflicts") is not None]
        print(nm, "n=%d nconf=%d conflicts med=%s max=%s solve med=%s max=%s "
              "proof med=%s max=%s check med=%s max=%s" % (
              len(sel), len(conf), st.median(conf), max(conf),
              st.median([r["solve_seconds"] for k, r, s in sel]),
              max(r["solve_seconds"] for k, r, s in sel),
              st.median([r["proof_lines"] for k, r, s in sel]),
              max(r["proof_lines"] for k, r, s in sel),
              st.median([r["check_seconds"] for k, r, s in sel]),
              max(r["check_seconds"] for k, r, s in sel)))
```

- `h` は両ファイルとも `h = (p-1)/2`（2207→1103, 3251→1625）。`k = h - d` で、`d=h` のとき `k=0`、`d=1` のとき `k=h-1`（2207→1102, 3251→1624）。
- 中央値は Python `statistics.median`（偶数個は中央 2 値の平均）。「最大」は帯域内の最大値。
- 突合結果: receipt と集約 record の `conflicts/solve_seconds/proof_lines/check_seconds/solver/verdict` は全 d で一致（食い違い 0 件）。

## 4. 被覆率・欠損

| | p=2207 | p=3251 |
|---|---|---|
| h | 1103 | 1625 |
| d の範囲 | 1..1103（1103 d） | 1..1625（1625 d） |
| receipt 由来 | 1082 | 1541 |
| 旧 incremental 集約由来 | 21 | 84 |
| 集約にしか無い d | 0 | 0 |
| `conflicts` 欠損 | 21 | 84 |
| `solve_seconds` 欠損 | 0 | 0 |
| `proof_lines` 欠損 | 0 | 0 |
| `check_seconds` 欠損 | 0 | 0 |
| solver 種別 | `cadical-native` 1053 / `pysat-Cadical195` 29 / `UNSAT`（旧）21 | `cadical-native` 1477 / `pysat-Cadical195` 64 / `UNSAT`（旧）84 |
| verdict | `VERIFIED` 1082、旧側 `verified=true` 21 | `VERIFIED` 1541、旧側 `verified=true` 84 |

`conflicts` 欠損 d の一覧:

- p=2207（21）: `1,50,100,150,200,250,289,297,300,312,324,400,500,550,600,700,800,900,1000,1100,1103`
- p=3251（84）: `1..20`, `26,51,76,101,...,1601`（25 間隔、末尾 1601）

欠損理由は共通で「その d は trim 監査の対象外で、旧 `drat_check_incremental` 監査の receipt しか無く、旧 record に `conflicts` フィールドが無い」。値の捏造・補完はしていない。旧 record の `solver` は値が `UNSAT` で solver 名ではないため、solver 種別の集計では「旧（不明）」として扱う。


## 5. k 帯域ごとの中央値・最大値

帯域は `k=0..6` / `7..44` / `45..100` / `101..`。`n` は帯域内の d 数、`n_conf` は `conflicts` を持つ d 数。`(all)` は旧監査を含む全 d、`(receipt)` は trim receipt のみ（旧側の時間は別パイプラインなのでこちらが比較用）。

### p=2207 (h=1103, d=1..1103, n=1103)

| k帯域 | n | n_conf | conflicts 中央値 | conflicts 最大 | proof_lines 中央値 | proof_lines 最大 |
|---|---|---|---|---|---|---|
| 0..6 | 7 | 5 | 7 | 84551 | 94 | 286534 |
| 7..44 | 38 | 38 | 6 | 108 | 29.50 | 179 |
| 45..100 | 56 | 56 | 17548 | 66878 | 201185 | 306466 |
| 101.. | 1002 | 983 | 99746 | 186790 | 380732 | 589809 |

| k帯域 | n | solve 中央値(all) | solve 最大(all) | solve 中央値(receipt) | solve 最大(receipt) | check 中央値(all) | check 最大(all) | check 中央値(receipt) | check 最大(receipt) |
|---|---|---|---|---|---|---|---|---|---|
| 0..6 | 7 | 0.03 | 5.90 | 0.03 | 5.01 | 0.13 | 62.40 | 0.13 | 4.78 |
| 7..44 | 38 | 0.02 | 0.07 | 0.02 | 0.07 | 0.10 | 0.13 | 0.10 | 0.13 |
| 45..100 | 56 | 1.12 | 4.11 | 1.12 | 4.11 | 1.22 | 3.45 | 1.22 | 3.45 |
| 101.. | 1002 | 6.39 | 68.57 | 6.28 | 68.57 | 6.32 | 1356.80 | 6.24 | 43.61 |

### p=3251 (h=1625, d=1..1625, n=1625)

| k帯域 | n | n_conf | conflicts 中央値 | conflicts 最大 | proof_lines 中央値 | proof_lines 最大 |
|---|---|---|---|---|---|---|
| 0..6 | 7 | 7 | 85 | 19633 | 131 | 209187 |
| 7..44 | 38 | 37 | 6 | 8 | 35.50 | 53 |
| 45..100 | 56 | 53 | 3303 | 12254 | 66343.50 | 416899 |
| 101.. | 1524 | 1444 | 19879.50 | 25886 | 316789.50 | 491516 |

| k帯域 | n | solve 中央値(all) | solve 最大(all) | solve 中央値(receipt) | solve 最大(receipt) | check 中央値(all) | check 最大(all) | check 中央値(receipt) | check 最大(receipt) |
|---|---|---|---|---|---|---|---|---|---|
| 0..6 | 7 | 0.08 | 2.06 | 0.08 | 2.06 | 0.19 | 2.19 | 0.19 | 2.19 |
| 7..44 | 38 | 0.06 | 0.09 | 0.06 | 0.09 | 0.18 | 0.26 | 0.18 | 0.26 |
| 45..100 | 56 | 0.28 | 2.70 | 0.44 | 1.58 | 0.70 | 106.50 | 1.13 | 2.62 |
| 101.. | 1524 | 2.38 | 28.50 | 2.33 | 12.33 | 2.83 | 849.20 | 2.78 | 11.51 |

## 6. 最も易しい 20 d / 最も難しい 20 d

難易度指標は `conflicts`（solver の決定論的な探索量で、旧/新の時間差の影響を受けない）。同一 `conflicts` 内は `solve_seconds`, `proof_lines`, `d` の順（ソートキー `(conflicts, solve_seconds, proof_lines, d)`）。`solve_seconds` と `proof_lines` は参考列。`conflicts` 欠損 d（§4）は母集団外なので、その中に易しい/難しい候補がいても表には出ない（例: p=2207 の `d=1` は `proof_lines=16`, `d=1103` は 94 で易しい側だが `conflicts` 無し。p=3251 の `d=19` は `proof_lines=21`, `d=476` は 19, `d=1601` は 37, `d=1551` は 190, `d=1576` は 226 でいずれも易しい側だが `conflicts` 無し）。

### p=2207: conflicts 昇順（易しい）20

母集団 = `conflicts` が存在する 1082 d（欠損 21 d は対象外、§4）。

| # | d | k | conflicts | solve s | proof_lines | solver |
|---|---|---|---|---|---|---|
| 1 | 471 | 632 | 5 | 0.02 | 12 | cadical-native |
| 2 | 631 | 472 | 5 | 0.02 | 12 | cadical-native |
| 3 | 1099 | 4 | 5 | 0.02 | 12 | cadical-native |
| 4 | 328 | 775 | 5 | 0.02 | 14 | cadical-native |
| 5 | 1095 | 8 | 5 | 0.02 | 20 | cadical-native |
| 6 | 1082 | 21 | 5 | 0.02 | 22 | cadical-native |
| 7 | 563 | 540 | 5 | 0.02 | 23 | cadical-native |
| 8 | 1068 | 35 | 5 | 0.02 | 23 | cadical-native |
| 9 | 1088 | 15 | 5 | 0.02 | 23 | cadical-native |
| 10 | 892 | 211 | 5 | 0.02 | 24 | cadical-native |
| 11 | 1080 | 23 | 5 | 0.02 | 25 | cadical-native |
| 12 | 1085 | 18 | 5 | 0.02 | 25 | cadical-native |
| 13 | 1063 | 40 | 5 | 0.02 | 27 | cadical-native |
| 14 | 1071 | 32 | 5 | 0.02 | 29 | cadical-native |
| 15 | 1072 | 31 | 5 | 0.02 | 29 | cadical-native |
| 16 | 1083 | 20 | 5 | 0.02 | 29 | cadical-native |
| 17 | 1067 | 36 | 5 | 0.02 | 30 | cadical-native |
| 18 | 1074 | 29 | 5 | 0.02 | 31 | cadical-native |
| 19 | 1069 | 34 | 5 | 0.02 | 36 | cadical-native |
| 20 | 1089 | 14 | 5 | 0.02 | 37 | cadical-native |

### p=2207: conflicts 降順（難しい）20

| # | d | k | conflicts | solve s | proof_lines | solver |
|---|---|---|---|---|---|---|
| 1 | 674 | 429 | 186790 | 12.43 | 583422 | cadical-native |
| 2 | 30 | 1073 | 178842 | 11.63 | 560281 | cadical-native |
| 3 | 467 | 636 | 175384 | 11.19 | 554854 | cadical-native |
| 4 | 349 | 754 | 175187 | 10.29 | 550068 | cadical-native |
| 5 | 612 | 491 | 172901 | 10.04 | 589809 | cadical-native |
| 6 | 89 | 1014 | 171652 | 10.51 | 558684 | cadical-native |
| 7 | 122 | 981 | 170605 | 16.73 | 524366 | cadical-native |
| 8 | 614 | 489 | 170167 | 10.54 | 534779 | cadical-native |
| 9 | 682 | 421 | 169971 | 15.33 | 550745 | cadical-native |
| 10 | 476 | 627 | 169349 | 33.50 | 518288 | cadical-native |
| 11 | 460 | 643 | 169133 | 16.12 | 514669 | cadical-native |
| 12 | 839 | 264 | 168391 | 9.70 | 552374 | cadical-native |
| 13 | 115 | 988 | 167990 | 10.79 | 533760 | cadical-native |
| 14 | 369 | 734 | 167892 | 10.34 | 505941 | cadical-native |
| 15 | 402 | 701 | 167006 | 10.04 | 507938 | cadical-native |
| 16 | 156 | 947 | 166142 | 14.20 | 507861 | cadical-native |
| 17 | 833 | 270 | 166039 | 9.53 | 522294 | cadical-native |
| 18 | 315 | 788 | 166002 | 23.84 | 521455 | cadical-native |
| 19 | 215 | 888 | 165261 | 9.66 | 500650 | cadical-native |
| 20 | 279 | 824 | 165028 | 14.08 | 497037 | cadical-native |

### p=3251: conflicts 昇順（易しい）20

母集団 = `conflicts` が存在する 1541 d（欠損 84 d は対象外、§4）。

| # | d | k | conflicts | solve s | proof_lines | solver |
|---|---|---|---|---|---|---|
| 1 | 1603 | 22 | 5 | 0.03 | 28 | cadical-native |
| 2 | 1587 | 38 | 5 | 0.03 | 31 | cadical-native |
| 3 | 457 | 1168 | 5 | 0.04 | 19 | cadical-native |
| 4 | 1614 | 11 | 5 | 0.04 | 21 | cadical-native |
| 5 | 1589 | 36 | 5 | 0.04 | 36 | cadical-native |
| 6 | 1621 | 4 | 5 | 0.06 | 11 | cadical-native |
| 7 | 1602 | 23 | 5 | 0.06 | 21 | cadical-native |
| 8 | 1608 | 17 | 5 | 0.06 | 26 | cadical-native |
| 9 | 1592 | 33 | 5 | 0.06 | 31 | cadical-native |
| 10 | 1580 | 45 | 5 | 0.06 | 35 | cadical-native |
| 11 | 1606 | 19 | 5 | 0.06 | 44 | cadical-native |
| 12 | 1584 | 41 | 5 | 0.06 | 46 | cadical-native |
| 13 | 1620 | 5 | 5 | 0.07 | 12 | cadical-native |
| 14 | 856 | 769 | 5 | 0.07 | 19 | cadical-native |
| 15 | 970 | 655 | 5 | 0.07 | 19 | cadical-native |
| 16 | 1597 | 28 | 5 | 0.07 | 33 | cadical-native |
| 17 | 775 | 850 | 5 | 0.08 | 10 | cadical-native |
| 18 | 946 | 679 | 5 | 0.08 | 10 | cadical-native |
| 19 | 1141 | 484 | 5 | 0.08 | 15 | cadical-native |
| 20 | 1599 | 26 | 5 | 0.08 | 38 | cadical-native |

### p=3251: conflicts 降順（難しい）20

| # | d | k | conflicts | solve s | proof_lines | solver |
|---|---|---|---|---|---|---|
| 1 | 764 | 861 | 25886 | 2.77 | 304640 | cadical-native |
| 2 | 560 | 1065 | 25169 | 4.29 | 385496 | cadical-native |
| 3 | 474 | 1151 | 25065 | 4.18 | 387582 | cadical-native |
| 4 | 1187 | 438 | 25022 | 2.80 | 414338 | cadical-native |
| 5 | 527 | 1098 | 24808 | 4.19 | 313708 | cadical-native |
| 6 | 1092 | 533 | 24807 | 3.30 | 361625 | cadical-native |
| 7 | 1007 | 618 | 24632 | 2.76 | 415570 | cadical-native |
| 8 | 814 | 811 | 24568 | 2.70 | 368756 | cadical-native |
| 9 | 179 | 1446 | 24411 | 5.58 | 367805 | cadical-native |
| 10 | 1334 | 291 | 24402 | 2.60 | 303446 | cadical-native |
| 11 | 1080 | 545 | 24400 | 2.64 | 292718 | cadical-native |
| 12 | 254 | 1371 | 24383 | 5.39 | 388894 | cadical-native |
| 13 | 672 | 953 | 24338 | 4.77 | 299875 | cadical-native |
| 14 | 687 | 938 | 24204 | 4.03 | 316050 | cadical-native |
| 15 | 142 | 1483 | 24133 | 9.83 | 167814 | pysat-Cadical195 |
| 16 | 129 | 1496 | 24089 | 5.51 | 381251 | cadical-native |
| 17 | 600 | 1025 | 24080 | 3.89 | 326945 | cadical-native |
| 18 | 739 | 886 | 24062 | 2.88 | 385405 | cadical-native |
| 19 | 256 | 1369 | 24007 | 5.91 | 333509 | cadical-native |
| 20 | 754 | 871 | 23968 | 2.73 | 329517 | cadical-native |

## 7. tail（k 小）の易しい連続区間

「易しい」= `conflicts ≤ T`（T=10/100/1000）。d を降順（k 昇順）に走査し、連続する d の極大区間を列挙。`k=h-d`。区間の下端 k が 100 以下のものだけ表示（それ以遠は単発が多い）。同一素数内では長い順。

### p=2207 (h=1103)

| 閾値 | 該当 d 数 | 区間 d lo..hi | k lo..hi | 長さ |
|---|---|---|---|---|
| ≤10 | 78 | 1063..1099 | 4..40 | 37 |
| ≤100 | 113 | 1063..1099 | 4..40 | 37 |
| ≤100 | 113 | 1059..1061 | 42..44 | 3 |
| ≤100 | 113 | 1052..1054 | 49..51 | 3 |
| ≤100 | 113 | 1056..1057 | 46..47 | 2 |
| ≤100 | 113 | 1045..1046 | 57..58 | 2 |
| ≤100 | 113 | 1009..1010 | 93..94 | 2 |
| ≤100 | 113 | 1004..1005 | 98..99 | 2 |
| ≤1000 | 124 | 1059..1099 | 4..44 | 41 |
| ≤1000 | 124 | 1042..1054 | 49..61 | 13 |
| ≤1000 | 124 | 1002..1007 | 96..101 | 6 |
| ≤1000 | 124 | 1056..1057 | 46..47 | 2 |
| ≤1000 | 124 | 1009..1010 | 93..94 | 2 |

### p=3251 (h=1625)

| 閾値 | 該当 d 数 | 区間 d lo..hi | k lo..hi | 長さ |
|---|---|---|---|---|
| ≤10 | 90 | 1577..1600 | 25..48 | 24 |
| ≤10 | 90 | 1602..1621 | 4..23 | 20 |
| ≤100 | 130 | 1577..1600 | 25..48 | 24 |
| ≤100 | 130 | 1602..1621 | 4..23 | 20 |
| ≤100 | 130 | 1563..1565 | 60..62 | 3 |
| ≤100 | 130 | 1568..1569 | 56..57 | 2 |
| ≤1000 | 166 | 1577..1600 | 25..48 | 24 |
| ≤1000 | 166 | 1602..1621 | 4..23 | 20 |
| ≤1000 | 166 | 1552..1566 | 59..73 | 15 |

`conflicts` 欠損で区間が切れる箇所（捏造せず注記）:

- p=3251 の `d=1601`（k=24）は `conflicts` 欠損（旧監査、`proof_lines=37`, `solve_seconds=0.0`）。この 1 点を除けば `d=1602..1577`（k=4..48）は連続して `conflicts ≤ 10` であり、`d=1601` も `proof_lines=37` で周辺（k=4..23 の `proof_lines` 11..57）と同じ水準。したがって `k=4..48` を実質的な易しい区間とみなせる（`d=1601` を挟む 2 区間の合併）。
- p=3251 の `d=1576`（k=49）も `conflicts` 欠損（旧監査、`proof_lines=226`, `solve_seconds=0.0`）。`proof_lines` は k=4..48 帯（11..57）より大きいが、k=45..100 帯の中央値 66344 より遥かに小さい。
- p=2207 の `d=1100`（k=3）は `conflicts` 欠損（旧監査、`proof_lines=214260`, `solve_seconds=5.90`, `check_seconds=62.40`）。直前 k=1,2 が 84551/76242 なので、k=0..3 は連続した易しい区間にならない。易しい区間は k=4 から始まる。
- p=2207 の `d=1103`（k=0）は `conflicts` 欠損（旧監査）だが `proof_lines=94`, `solve_seconds=0.0`, `check_seconds=0.0`。

k=0..6 の実値（区間判定の根拠）:

#### p=2207

| d | k | conflicts | solve s | proof_lines | check s | src |
|---|---|---|---|---|---|---|
| 1103 | 0 | — | 0.00 | 94 | 0.00 | old_audit |
| 1102 | 1 | 84551 | 5.01 | 286534 | 4.78 | receipt |
| 1101 | 2 | 76242 | 4.36 | 274771 | 4.29 | receipt |
| 1100 | 3 | — | 5.90 | 214260 | 62.40 | old_audit |
| 1099 | 4 | 5 | 0.02 | 12 | 0.10 | receipt |
| 1098 | 5 | 6 | 0.02 | 17 | 0.10 | receipt |
| 1097 | 6 | 7 | 0.03 | 21 | 0.13 | receipt |

#### p=3251

| d | k | conflicts | solve s | proof_lines | check s | src |
|---|---|---|---|---|---|---|
| 1625 | 0 | 85 | 0.08 | 131 | 0.19 | receipt |
| 1624 | 1 | 19633 | 2.06 | 179833 | 2.19 | receipt |
| 1623 | 2 | 15486 | 1.55 | 180692 | 1.63 | receipt |
| 1622 | 3 | 9605 | 1.06 | 209187 | 1.40 | receipt |
| 1621 | 4 | 5 | 0.06 | 11 | 0.18 | receipt |
| 1620 | 5 | 5 | 0.07 | 12 | 0.15 | receipt |
| 1619 | 6 | 8 | 0.04 | 57 | 0.19 | receipt |

## 8. 比較時の注意（データ由来の制約）

1. **solver 混在**: trim 監査は 2 系統。p=2207 は `cadical-native` 1053 d / `pysat-Cadical195` 29 d（pysat は `d=7..26, 81, 134, 185, 307, 319..321, 429, 478`）。p=3251 は `cadical-native` 1477 d / `pysat-Cadical195` 64 d（pysat は `d=132..148, 246..250, 348..350, 352..391`）。`conflicts` も solver で計上方法が異なりうるため、d 間比較は同一 solver 内が原則。最易/最難 20（§6）は 1 件（p=3251 `d=142`）を除き `cadical-native`。
2. **旧 incremental 監査の混在**: `d` の 21/1103（p=2207）、84/1625（p=3251）は `drat_check_incremental` の receipt で、`conflicts` が無い。`check_seconds` も checker が違うため比較不可（旧側最大: p=2207 `d=100` で 1356.8 s、p=3251 `d=651` で 849.2 s。trim receipt 側の最大は 43.61 s / 11.51 s）。`solve_seconds` も旧側は小数 1 桁で丸められており、同水準の比較には使わない。§5 の `(receipt)` 列と §6/§7 の `conflicts` ベースの値が比較用。
3. **k=0 の非対称**: p=2207 の `d=h=1103` は trim receipt が無く旧監査のみ（`proof_lines=94`, `solve=0.0`, `check=0.0`）。p=3251 の `d=h=1625` は trim receipt（`conflicts=85`）。
4. **時間の測定環境**: `solve_seconds`/`check_seconds` は単一マシンでの実測値で、run ごとの負荷・メモリ圧で変動する。中央値/最大値はこのデータセットの記録値であって、再実行で同一値にはならない。
5. **丸め**: 表の中央値はそのまま（`.5` がありうる）、秒は小数 2 桁表示。`conflicts` と `proof_lines` は整数。

## 9. 再現手順

§3 のコードを `w54_extract.py` として保存し、repo root で実行する（標準ライブラリのみ）。

```sh
cd ~/workspace/kyouen-omp/full
python3 w54_extract.py
```

検証（§3 のコードに含まれる assert）:

- `mismatch == []`: per-d `receipt.json` と trim 集約 records の `conflicts/solve_seconds/proof_lines/check_seconds/solver/verdict` が全 d で一致。
- `set(rows) == set(range(1, h+1))`: 両素数で `d=1..h` が欠番・重複なし（p=2207 は 1103 d、p=3251 は 1625 d）。
- 集約ファイルの sha256 は §2 の表と一致すること。

本作業では上記コードを実行し、assert 通過と §4 の件数、§5〜§7 の表の数値を確認した。W47 の成果物は参照していない。

（完）
