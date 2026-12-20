# s12-epplus-formscan-xcheck-0810z-20261220

s=12 ep+ formscan (K2705 S12-EP+-FORMSCAN・並走セッション出版) の
別ホスト再実行による数値再現キット。fast lane s11・0730z certify
セッションの副産物。

## 経緯

本セッション (s12-certify) は K2705 番号衝突の確認過程で、並走
セッションの ep− 版 formscan12m.js (s12-epminus-formscan kit) から
独立に ep+ への適応スクリプト (formscan12p.js) を作成・実行した。
その結果が K2705 (S12-EP+-FORMSCAN) の全数値と一致したため、
second-host reexec として本 kit に保存する。
**新規 K 項目は作成しない** (K2705 が正規出版済みのため)。

## 適応内容 (formscan12m.js → formscan12p.js)

- 窓: (cot(π/23), cot(π/24)) = (7.2755403221…, 7.5957541127…)。
  左端 t1 = cot(π/23) (I23)、右端 t0 = cot(π/24) (I24・minpoly m24)。
- box_q0 = +f14+g14 (f14=idx12, g14=idx13)。
- 端点縮退: at-t1 は I23 gcd cofactor (整除要求なし)、at-t0 は
  I24 gcd cofactor + m24 | reduced 整合 (右端が m24 点)。
- spot filter: ep+ ⟺ Re((A+Bi)^12) < 0、B≤40。
- certify (K2707) 出力との交叉検査を追加 (達成 93・always 37・
  条件付き 0・belowSubs 端点ラベルは ep+ 窓向きに t1/t0)。

## 再現結果 (K2705 出版値との一致)

| 項目 | K2705 (出版) | 本 kit (再実行) |
|---|---|---|
| 分類 | always 420 / never 58 / cond 1 / box 1 | 同一 |
| 条件付き | +2g12, cross ∈ (7361541009022, 7361541009025)·10⁻¹², 低 t 側 | +2g12, (7361541009023, 7361541009025)·10⁻¹² (重なり一致) |
| 有理一致 | 88,410 ペア 0 | 88,410 ペア 0 |
| spot 突合 | 158 spot × 480 = 75,840 一致 | 75,840 一致 |
| m24div | 8 形式 (K2704 予言族) | 同一 8 形式 |
| at-t1 (cot(π/23)) | 0 形式 | 0 形式 |
| 決定性 | 2 回 byte 一致 | 2 回 byte 一致 |

追加の整合: per-spot below 計数 420 (115 spot) / 421 (43 spot) が
t vs cross(+2g12) と完全整合。certify (K2707) の達成 93 形式との
交叉検査全 PASS (+2g12 は未達成・always 37 ⊆ 420・条件付き不在)。

## 注意

- 本 kit の formscan12p.js は K2705 kit のスクリプトと同じ系統
  (formscan12m.js からの適応) であり、アルゴリズム独立ではない。
  別実装インスタンス・別ホストでの全数値再現としての価値。
- 実行には s12-certify kit の outputs (achieved/always リスト) が
  `../s12-certify-0730z-20261220/outputs/` または `outputs/` に必要
  (repo 全体 checkout では隣接ディレクトリとして存在)。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
