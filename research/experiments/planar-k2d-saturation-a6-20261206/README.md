# planar-k2d-saturation-a6-20261206 — K_2D(6,13)=18・m_stab(6)=13 (incremental catalog pruning)

K1783 (a=5 レーン) の後続。同じ対和非交空間の列優先枠組みで a=6 の 3a 決定
(飽和検証) を完了し、**K_2D(6,13)=18、m_stab(6)=13=2a+1** を確定した。
飽和則予想 m_stab(a)=2a+1 は a=6 で**成立**し、既知の反例は a=5 (m_stab=12) のみ。

## 何が変わったか: incremental catalog pruning

K1783 の pack_enum.js は C1/C2/行帽を枝刈りし、完全 catalog（円+直線の禁止4点組）
の検査を**葉（完全割当）でのみ**行う。(6,13) ではこの木が扱えない規模になる
（後述の log 参照: 軸のみ制約で 220s かけてレベル4-5、推定数時間〜日オーダー）。

本実験の pack_enum2.js は catalog を**適用時点（トリプル追加時）でインクリメンタルに**
強制する: 点対 (u,v) → 補完対 (w,z)（{u,v,w,z} が禁止組）の CSR 表を引き、
新点 3個を順に「既存 witness 点 + 同一トリプル内先行点」に対して検査する。
トリプル内の 3 点は順に処理し k 番点を一時的に inW に置いてから k+1 番を検査するため、
「2新+2旧」「3新+1旧」の完成組も逃さない（失敗時は一時フラグを全消去）。
これにより完全割付は自動的に catalog-clean になり、(5,11) が 0.9s・(6,13) が 12.9s
で決着する（K1783 の手法では (5,11) だけで ~10s・(6,13) は手に負えない規模）。

C1・C2・行帽は catalog と同一点（禁止組の第4点の追加時）で発火するため
枝刈り力としては冗長だが、安価な前段フィルタとして残している
（C2 の undo は上書きされた owner の前値をレベル別ジャーナルで正確に復元する。
K1783 版の `rowSumOwner[s] = -1` 型の undo には同-row 再設定時の owner 消し漏れが
あるが、catalog が ground truth なので結果には影響しない — 詳細は log）。

## 構成要素

- `scripts/pack_enum2.js` — 本命。列優先反復 DFS（完全バックトラック付き checkpoint/resume、
  L0LO/L0HI 分割、y 反射標準形）。C1/C2/行帽 + incremental catalog 検査。
- `scripts/pack_enum2_py.py` — 独立 Python 再実装（コード非共有）。候補順序まで
  JS と一致させ、nodes/dead 計数が桁まで一致することで検証する。
- `scripts/gen_catalog.js` — catalog 生成・検証器。禁止組 ⟺ 4×4 行列
  [[x²+y², x, y, 1]] の行列式 = 0（A≠0 で円、A=0 で直線）。整数演算は
  3×3 小行列式の界 6·(a²+m²)³ < 2^53 で倍精度厳密。
  `--verify` モードは健全性（catalog 全組が det=0）と完全性（det=0 全組が catalog）を検査。
- `scripts/sum2_direction_check.py` — K1785（任意方向 Sum2 補題）の経験検証。
  5 格子 × 12 方向で等和横断ペア対 26,770 事例を Fraction 外心で検査。

## 主結果

| ケース | 結果 | 根拠 |
|---|---|---|
| (6,13) | **found: 18点 witness** `[0,2,11,14,18,28,32,40,45,47,51,54,61,63,64,67,73,77]` (id=x+6y) | pack_enum2.js 223,614,881 nodes / 12.9s。独立検証: verify_witness.py (box [6,13,1]) C(18,4)=3060 組 0違反 |
| (6,12) | **found: false**（18点安全集合なし） | JS 106,147,030 nodes / 5.9s と Python 独立実装 106,147,030 nodes が nodes/dead 桁まで一致 |
| 較正 | (2,5)/(3,7)/(4,9)/(5,12) 陽性・(4,8)/(5,10)/(5,11)/(2,4)/(3,6) 陰性 | すべて既刊厳密値と一致。(4,9)/(5,12) は K1783 の witness と同一 witness |

よって **K_2D(6,13) = 18 = 3a**（下界: 検証済み witness、上界: 鉛直列 ≤3 点 × 6 列）、
**m_stab(6) = 13 = 2a+1**（(6,12) 陰性 + 埋め込み単調性で m ≤ 12 はすべて <18）。
飽和列は m_stab(2)=5, (3)=7, (4)=9, **(5)=12**, **(6)=13**。

## catalog の検証（二重方法）

- 6×12 (18,662 組)・6×13 (23,463 組) とも、repo既存の `verify_catalog_fraction.py`
  （Fraction 外心による両方向検査: D1 catalog 全組が真に禁止、D2 独行列挙と集合一致）
  で **PASS**（`output/catalog_check_6x12.json`・`catalog_check_6x13.json`）。
- gen_catalog.js（det=0 法）は既存の Fraction 法 catalog 10 格子
  (2,4)(2,5)(3,6)(3,7)(4,8)(4,9)(5,10)(5,11)(5,12)(6,13) と**集合完全一致**
  （`output/catalog_det_crosscheck.json`）。2 つの独立構成法が同じ集合を与える。

catalog ファイル自体は commit していない（決定論的に再生成可能）:
`node gen_catalog.js 6 12 > quads_6x12.json`（sha256
`05044051079834dfccd8458ad66eb9a6823e7e2d846a7a3330bef71db33c2be4`）、
`node gen_catalog.js 6 13 > quads_6x13.json`（sha256
`6453aced211fc5ad23ed608c5f15fc5b85bb259d21919bfdfd2846c1a80ac571`）。

## 再現手順

```sh
node gen_catalog.js 6 12 > quads_6x12.json
node gen_catalog.js 6 13 > quads_6x13.json
node gen_catalog.js 6 12 --verify quads_6x12.json
node gen_catalog.js 6 13 --verify quads_6x13.json
node pack_enum2.js 6 12 quads_6x12.json ck.json 200000   # {"found":false,...}
node pack_enum2.js 6 13 quads_6x13.json ck.json 200000   # {"found":true,"witness":[...]}
python3 pack_enum2_py.py 6 12 quads_6x12.json ck.json 200000  # 同一 nodes/dead
python3 sum2_direction_check.py out.json                 # 26,770 事例 0 違反
```

実行環境: Vibe sandbox (node v22, Python 3.12)。全実行 1 コマンド 300s 以内。

## エピステミック状態

K_2D(6,13)=18・m_stab(6)=13 は有限完全列挙による厳密値（決定手続き: 発見 ⟺ =3a、
尽くし ⟺ <3a）。列挙の健全性は (i) 必要条件が既刊全称補題（K1758/K1759）であること、
(ii) catalog が二重方法で完全性検証済みであること、(iii) JS/Python 二重実装の
計数完全一致、(iv) 9+5 ケース較正バッテリ、(v) witness の catalog-free 独立検証、
による。反射フィルタは K1783 と同一の y 反射標準形（証明済みの対称性半減）。
m_stab(7)（(7,15) の 3a 決定）は着手済み・未決着（log 参照）。
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は
全時点 UNKNOWN・verdict 不消費・check.py/build.py 未実行（sandbox に repo全体なし・慣例開示）。
