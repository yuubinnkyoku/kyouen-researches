# w37-asymmetric-m4-census-round10-20261226

Round10: Round9でtrade switchingにより得た新m4 cover1,670個のgraph自己同型を
全件分類し、**非対称（trivial stabilizer）なexact m4 cover 164個**を証明。
worker最終原文は `WORKER_README.md`・`REPORT.md`、本ファイルはroot統合要約。

## 全数結果（results/summary.json が正本）

- 1,670 distinct masks（835相補対）全件を、200頂点line-collinearity graphと
  200 line(color0,degree8)+400 point(color1,degree4) colored incidence graphの
  **両方**でexhaustive individualization-refinement分類。`all_exhaustive_complete=true`。
- 位数分布:
  ```
    |Aut|   masks  complement pairs
      1       164        82
      2      1340       670
      4       166        83
  ```
- line graph位数とcolored bip graph位数は**1670/1670一致**。両graph完走・capなし。
- trivial群164は10 skew classes `[14,15,24,25,28,29,44,45,48,51]`
  （相補5対）。位数2は54 classes/1340、位数4は12 classes/166。
  各class内で位数均一。trivial164のY0重なり36..64、0/100なし。
- 代表canonical:
  - pair_id2/true class44 `0xeab89ccd...` ovY045; complement class45もtrivial。
  - pair_id18/true class24 `0x1657c72b...` ovY052; complement class25もtrivial。
  - root NetworkX確認row100 hex `0x1f6b0b5a...` はtrue class24。

## 独立検証

- **root** NetworkX GraphMatcher full enumeration（early stopなし）:
  row2/class44 autos1 identityのみ58.37秒、row100/class24 autos1 24.91秒。
  対照row1/class1・row500/class18はautos2。
- **worker** 自身のNetworkX full exhaustion: trivial8/10 classes
  （row2,17,180,100,28,34,122,183）でidentityのみ。row104(class48),row189(class51)
  はtimebox打切りでNetworkX未主張、custom IR両graphのみ。非自明row15はorder4を確認。
- custom IR全1670を両graphに完走。skew-CN histogramは相補不変でないため、
  `fix_complement_classes.py`でcanonical/complementを個別true classへ補正。
- `ir_scan_fixed.jsonl`, `results/nx_row*.json`, `witnesses/witness_row*.json`。

## 非対称性の証明

Cは全400点を覆うexact m4 cover。任意のg∈Aut(W(3,7))がCを保てば
line graph自己同型を誘導する。trivialならCの200直線を個別固定し、各点はC中4直線の
交点なので全400点固定→g=id。よってStab_{Aut(W)}(C)={1}。位数1の164個全てが
非対称exact m4 coverの明示証人。位数2/4のgraph自己同型が幾何collineation由来かは
別問題で、非対称性証明には不要。新しい2-cover・固定Y0拡張は得ていない。
全1,670はround9 random生成集合であり、全m4空間の分類ではない。

## ファイル

- `results/summary.json`: 集計・trivial pairs82・代表・per-class。
- `results/classification_all1670.tsv`, `class_census.json`, `ir_scan_fixed.jsonl`。
- `results/asymmetric_164_hex.txt`, `asymmetric_164_masks.jsonl.gz`: 全164証人。
- `witnesses/witness_row{2,17,28,34,100,104,122,180,183,189}.json`: 10 class詳細。
- `root/aut_2.json`, `aut_100.json`, `batch.log`: root独立full NetworkX。
- `common.py`, `ir_scan.py`, `wl_scan.py`, `nx_verify.py`, `make_witness.py`,
  `fix_complement_classes.py`, `summarize.py`: 再現コード。
