# planar-k2d-saturation-20261206 — K_2D(5,11)=14・K_2D(5,12)=15・m_stab(5)=12（対和非交空間の列優先完全列挙）

## 結果（要約）

平面格子 {0..a−1}×{0..m−1}（禁止: 4相異点が同一円周上 or 同一直線上）の最大安全集合サイズ K_2D(a,m) について:

1. **K_2D(5,11) = 14**（新厳密値・完全列挙）。15点安全集合は存在しない。
   既刊 K_2D(5,10)=14（K1758・完全B&B）と単調性より K_2D(5,11) ≥ 14 なので = 14。
2. **K_2D(5,12) = 15 = 3a**（新厳密値・witness 発見 + 鉛直列キャップで上界 15）。
   witness 15点 = `[0, 3, 4, 5, 6, 10, 23, 26, 32, 36, 49, 52, 53, 57, 59]`
   （点 id = x + 5y。catalog-free Fraction 独立検査 1365 組 0 違反）。
3. **m_stab(5) = 12**。K_2D(5,11)=14 < 15 かつ K_2D(5,12)=15 より確定。
   **飽和則の予想 m_stab(a) = 2a+1（K1758）は a=5 で反例**（m_stab(2)=5, (3)=7, (4)=9 に対し (5)=12）。
4. **成長則 K_2D(5,m) = m+4 の初の下側例外**。(5,11)=14 < 15 = m+4。
   既知の例外 (4,5)=9>8・(6,7)=13>12 はいずれも上側だった。

## 手法: 対和非交空間の列優先完全列挙（pack_enum）

15点候補は次の必要条件をすべて満たさなければならない（K1758 行間対和補題・K1759 3軸版の平面 c=1 インスタンス）:

- **C1（列）**: 各列の3点の y ペア和（各列3個・計15個）は**列を跨いで相異なる**
  （等しいペア和 ⟺ 2+2 鉛直ペア対が共円。K1759 の o=y 軸・c=1）。
- **C2（行）**: 行の x ペア和は**行を跨いで相異なり** [1, 2a−3]=[1,7] に収まる
  （K1758 行間対和補題・K1759 の o=x 軸・c=1）。
- **帽**: 15点・5列・列キャップ3（m≥4 で鉛直4共線禁止）→ 各列ちょうど3点（鳩の巣）。
  行は ≤3 点（a≥4 で水平4共線禁止）。

列優先 DFS（列 x=0..4 の順に C(11,3)=165 通りの行トリプルを試行）で C1・C2・行帽を
インクリメンタルに（バックトラック付きで）枝刈りすると、葉はちょうど
「C1∧C2∧帽を満たす 15点集合」になる。各葉で完全禁止組 catalog（円+直線）を全件検査
し、含まれる禁止組が 1 個でもあればその候補は不安全。**全葉が不安全なら 15点安全集合
は存在しない**（必要条件を破る集合は補題により禁止組を含むため）。

- (5,11): 葉 1,836,545（y→10−y 反射標準形で半減。全列挙 3,617,292）、全葉不安全、4.4s。
- (5,12): 葉 710,760、うち安全な葉 = witness 1 個、0.75s。

この手続きは「K_2D(a,m)=3a か?」の**決定手続き**である（発見 ⟺ =3a、尽くし ⟺ <3a。
m≥4・a≥4 で列キャップが全称なことに注意）。行優先 DFS（hunt_2d_3a.js と同型の
行サイズ割当+Sum2 枝刈り）では (5,11) は数分で終わらなかったのに対し、
列優先 + C1/C2 両方向インクリメンタルで桁違いに速い。

## 検証バッテリ

| ケース | 期待 | 結果 | 一致 |
|---|---|---|---|
| (2,5) | witness あり (K=6=3a) | found: true | ✓ |
| (3,7) | witness あり (K=9=3a) | found: true | ✓ |
| (4,9) | witness あり (K=12=3a) | found: true | ✓ |
| (4,8) | なし (K=11<12) | found: false | ✓ |
| (5,10) | なし (K=14<15・既刊) | found: false | ✓ |
| (3,6) | なし (K=8<9) | found: false（葉0・予算定理と整合） | ✓ |
| (2,4) | なし (K=5<6) | found: false（葉0） | ✓ |
| (6,7) | なし (K=13<18) | found: false（葉0） | ✓ |

- **独立実装一致**: Python 再実装 `pack_enum_py.py`（コード非共有）が
  (4,9) で同一 witness・同一葉数 4,707、(5,11) で同一葉数 3,617,292（反射なし）・found:false。
- **反射フィルタ検証**: (5,11) を反射フィルタなしで実行しても found:false・葉 3,617,292
  （= フィルタありの 2 倍から回文的第0列 55,798 個を除いた値と厳密一致）。
- **catalog 完全性**: `verify_catalog_fraction.py`（Fraction 厳密外心・独立実装）で
  5×11 catalog 8,455 組・5×12 catalog 10,981 組の両方向検査（D1: catalog 内の全組が真に
  禁止 / D2: 独立列挙と集合として完全一致）とも PASS。
- **witness 独立検査**: 5×12 witness は catalog-free Fraction 3D 検査器（既刊
  verify_witness.py・box [5,12,1]）で C(15,4)=1365 組 0 違反。

## ファイル

- `scripts/pack_enum.js` — 列優先完全列挙（本命）。usage: `node pack_enum.js <a> <m> <catalog.json>`。環境変数 `NOREFL=1` で反射フィルタ無効化。
- `scripts/pack_enum_py.py` — 独立 Python 再実装（反射なし）。
- `scripts/build_quads_catalog.py` — catalog 構築（整数厳密）。
- `scripts/verify_catalog_fraction.py` — catalog の Fraction 両方向検査。
- catalog は `scripts/build_quads_catalog.py` で決定論的に再生成する（README 冒頭の再現コマンド参照）。
  使用した catalog の sha256 は `output/catalog_check_5x11.json`（c12b9ebd…）・
  `catalog_check_5x12.json`（a0dcc9ef…）に pin 済み（5×11: 8,455 組・5×12: 10,981 組）。
- `output/pack_5x11.json` — (5,11) 最終結果（反射あり/なし両方）。
- `output/pack_5x12.json` — (5,12) witness。
- `output/pack_calibration.json` — 上記 8 ケースの較正バッテリ。
- `output/pack_5x11_crosscheck.json` — Python 独立実装との一致。
- `output/catalog_check_5x11.json`・`catalog_check_5x12.json` — catalog 検査レポート。
- `output/witness_5x12_verify.json` — witness の catalog-free 検査結果。

## 再現

```sh
python3 scripts/build_quads_catalog.py 5 11 output/quads_5x11.json
python3 scripts/build_quads_catalog.py 5 12 output/quads_5x12.json
python3 scripts/verify_catalog_fraction.py 5 11 output/quads_5x11.json /tmp/c5x11.json
python3 scripts/verify_catalog_fraction.py 5 12 output/quads_5x12.json /tmp/c5x12.json
node scripts/pack_enum.js 5 11 output/quads_5x11.json
node scripts/pack_enum.js 5 12 output/quads_5x12.json
NOREFL=1 node scripts/pack_enum.js 5 11 output/quads_5x11.json
python3 scripts/pack_enum_py.py 5 11 output/quads_5x11.json
```

実行環境: sandbox (node v22.23.5, 2 core)。(5,11) 反射あり 4.4s / なし 9.3s、(5,12) 0.75s。

## エピステミック状態

- K_2D(5,11)=14・K_2D(5,12)=15 は**有限完全列挙による厳密値**（必要条件の健全性は
  K1758/K1759 の全称補題（既刊・機械検証済み）+ 列/行キャップ + 鳩の巣に基づく。
  列挙コードは JS/Python 二重実装で一致、catalog は Fraction 両方向検査済み）。
- m_stab(5)=12 は上記2値の直接帰結（定義: min{m: K_2D(5,m)=15}）。
- 飽和則 m_stab(a)=2a+1 の**反例**（予想の否定）。成長則 m+4 の例外 (5,11) も確定値。
- m_stab(6)・m_stab(7)（(6,13)・(7,15) の 3a 決定）は本実験では未決着。
  (6,13) は同手法で探索開始したが sandbox の 1 コマンド時間制限を超えたため
  チェックポイント付き運用は次回に回す（詳細は log）。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は
  全時点 UNKNOWN・verdict 不消費・check.py/build.py 未実行（sandbox に repo なし・慣例開示）。
