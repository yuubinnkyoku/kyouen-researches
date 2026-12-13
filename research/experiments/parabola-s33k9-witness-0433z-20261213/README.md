# s(33) = 9 の完全確定（n=33 k=9 証人発見・0433z 検証・出版）

2026-12-13 長期レーン 0434z セッション（scheduled task・パソコン到達不可）。

## 1. 主結果

**s(33) = 9**（放物線盤 [−33,33]・零和4部分集合ゲーム・最小極大安全集合サイズ）。

- 下界: 鳩の巣必要条件 m−k ≤ C(k,3)。m=67・k=8 では 67−8=59 > C(8,3)=56
  によりサイズ8の飽和集合は先験的に不可能 → s(33) ≥ 9。
- 上界: k=9 完全探索（fast_satcheck_v3.mjs・逆順序木・limit 2×10¹⁰・
  チェックポイント30秒毎）が **5,319,311,885 nodes で9点証人を発見**
  （first-witness-stop・2026-12-13T04:30Z 完了）。
- 両者が一致し **s(33)=9 が確定**。s=9 ブロックは **n=25..33（長さ9）** に延長。
- 2254z 出版の s(33) ∈ {9,10} が解決。10点証人 t={−17,−12,−8,−6,−4,0,1,6,30,32}
  は上界として置き換え。

## 2. 証人

```
t = {−20, −13, −9, −3, 0, 2, 3, 24, 28}
idx（instance_n33.json 点順序 t=−33..33）= [13, 20, 24, 30, 33, 35, 36, 57, 61]
```

## 3. 探索の系譜と最終行

| 時刻 (2026-12-13) | 出来事 |
|---|---|
| 23:17Z (12日) | 2312z レーンが起動（v3・limit 2×10¹⁰・ckpt 30s） |
| 01:15Z | 2312z コンテナ死亡（nodes=3,597,010,231 で凍結） |
| 02:46Z | 0150z レーンが所有権継承・再開（レース耐性版 sha256 6502ab8a） |
| 03:58Z | 0350z レーンが再開 |
| 04:05Z | 0401z レーンが再開（resumed_from_nodes=4,946,708,602） |
| **04:30Z** | **完了: found=true・nodes=5,319,311,885・witness 発見** |

最終行（`output/search_final_line.json`）:

```json
{"k":9,"found":true,"exhausted":true,"nodes":"5319311885",
 "witness_idx":[13,20,24,30,33,35,36,57,61],"order":"reverse-lex",
 "impl":"fast-3word-blocked-interval-v3","wall_ms":1491810,
 "checkpoint_path":".../ckpt_n33_k9.json","checkpoints_saved":44,
 "checkpoint_errors":0,"resumed":true,"resumed_from_nodes":4946708602}
```

**意味論上の注意**: このエンジンの `exhausted` は `!exceeded`（limit 未超過で
停止した）の意である。found=true の場合は first-witness-stop であり**全木走査
ではない**。s(33)=9 の主張に全木走査は不要（証人の存在 + 鳩の巣下界で十分）。

エンジン pin:

- `fast_satcheck_v3.mjs` sha256 `6502ab8a9ea97bd437591c8db2c77e0b5c55caa9bef16ef8aa87ee7a32a9adc0`
  （0150z レース耐性版・元 pin 87316db8 に saveCkpt try/catch + 再試行を追加。
  較正: n=25 k=9 = 13,953,590n witness 一致・n=23 k=8 = 18,317,241n 一致）
- `geom.py` sha256 `e73cba0f50a875fa040c6735d8a8e542d348b2d08d20bd8a0ce9a7f12b450de6`（出版 pin）
- `instance_n33.json` sha256 `976f15dbd128f5fe4ec4d8049fd6ccc0703affa75b1dd8fce32c26f7d27d3a2a`
  （points 67・quads 7,810・本キット V1 で総当たり完全性を再確認）

## 4. 独立検証（0433z セッション・本キットの主寄与）

`scripts/verify_s33_witness.py` は探索エンジンとコード共有なしの自己完結
検証器。両述語（零和・整数一般化円行列式 det[[t²+t⁴, t, t², 1]]）で検証:

| check | 内容 | 結果 |
|---|---|---|
| V0 | ckpt ビットマスク語 [1091575808, 570425370, 0] の復号 == ログの witness_idx | PASS |
| V1 | instance quads == 零和4部分集合の総当たり完全カタログ（7,810 件・一致） | PASS |
| V2 | 安全性: T の C(9,4)=126 4部分集合が両述語で禁止されない | PASS (0 違反) |
| V3 | 飽和: 盤上の残り58点がすべて T の3点組+外点の禁止quadでブロック | PASS (58/58) |
| V4 | 各ブロックquadが instance カタログ内の実在quad | PASS |
| V5 | 鳩の巣下界 67−8=59 > C(8,3)=56 | PASS |
| C1 | 負の対照: T[:8]+(−29) は不安全として正しく検出 | PASS |

出力: `output/verify_s33_witness.log`（OVERALL: ALL PASS）。

構造解析（`output/witness_analysis.txt`）:

- 84 三点組のうち 74 がブロックに使用（42点は1重・16点は2重・histogram {1:42, 2:16}）。
- 非ブロック三点和 10 種は |s|>33（盤外・無害）または −s ∈ T だが三点組自身が
  −s を含む（4異点quadをなさず安全性に無影響: s=0 は (−3,0,3)、s=13 は (−13,2,24)）。
- **maxSat(証人) = 33**: n=34 への延長は不可（n=34 の決定は独立した k=9 探索が必要）。
- n=32 証人 t={−20,−10,−7,−4,−3,−1,1,19,32} の n=33 盤での未被覆点は −33 のみ
  （2254z 出版観察と一致）。

## 5. エピステミック状態

- **11×11 空盤は UNKNOWN のまま**。verdicts 不消費。
- 本成果は放物線盤の局所結果（s(n) 表の n=33 列）で標準ゲームの勝敗を変えない。
- K2220 ギャップにより s(33)=9 は s(34..39) に自動伝播しない
  （n=34・n=35 の k=9 完全探索は 0434z セッションが継続中・別チェックポイント）。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
- パソコン到達不可（scheduled task 実行）。

## 6. ファイル

```
README.md                          本書
MANIFEST-sha256                   sha256 一覧（自己を除外）
instance_n33.json                  盤インスタンス（sha256 976f15db…・2312z 起動時と同一）
scripts/verify_s33_witness.py     独立検証器（V0..V5+C1）
scripts/analyze_witness.py         構造解析（情報提供）
output/verify_s33_witness.log      検証出力（ALL PASS）
output/search_final_line.json      エンジン最終行
output/ckpt_n33_k9_final.json      最終チェックポイント（found=true スナップショット）
output/witness_analysis.txt        構造解析出力
```

再実行: `python3 scripts/verify_s33_witness.py`（instance は
キット直下を自動参照・V2/V3/V5/C1 は幾何定義から完結）。
