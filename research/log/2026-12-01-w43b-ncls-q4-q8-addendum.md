# 2026-12-01 高速レーン w43b: §5 クラス別 n_i 検証の q=4/q=8 拡張（K1504 追記）

w43（K1504）の同一セッション追記。§5 のクラス別軌道分解 n_i^{(c)} を q=5/q=7 から
q=4/q=8 に拡張した。

## 結果

- **q=4**: 11/11 軌道の n_i 再構成が K1499 出版値（targets_w39_q4.txt:
  14,0,0,31,107,107,107,31,115,115,115）と完全一致。クラス別恒等式
  Σ|O_i|n_i^{(c)} = b_c·C(K−1,2) は2クラス（b=304/1140）とも EXACT
  （46,512 = 304·153、174,420 = 1140·153）。
- **q=8**: 19/19 軌道の再構成が出版値（13794,0,0,4539,27411×7,4539,10699×7）と
  完全一致。4クラス（b=4544/143136/286272/178920）すべて恒等式 EXACT。
- 空軌道（q=4: (1,5),(1,21)/q=8: (1,9),(1,73)）は**全クラスで n_i^{(c)}=0**
  （K1499 空軌道定理のクラス別強化・4q で確認）。
- 観察（未証明）: 同一 |O_i| の軌道はクラス内で n_i^{(c)} が一致する
  （q=8 の size 256 の7軌道が全クラスで同一値、size 16128 の後半7軌道も同一値。
  G0 の軌道構造と族の対称性の整合を示唆）。

これで §5 は q=4/5/7/8 の4q・50軌道全てで EXACT 検証済み。クラス別恒等式自体は
計数論証で全称証明可能（各クラスの 0含有集合は C(K−1,2) 個のペアを持ち、各ペアは
ちょうど1つの軌道に属する）であり、機械検証はその数値確認。

## ファイル

- `research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/ncls_q4.txt`
- `research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/ncls_q8.txt`
- `research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/orbits_q4.txt`
- `research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/orbits_q8.txt`
- `ncls.js` は出版 n_i 表（q=4,5,7,8）を内蔵する版に更新。sha256 追記。
- K1504 item の artifacts・根拠に追記。

## 開示

- q=4/q=8 の keys0k は w43 本体の列挙（出版値と X・インスタンス総数一致済み）を
  そのまま使用。軌道表は orbits モード再実行で w39 出版 reps/sizes と一致。
- 11×11標準空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は
  全時点UNKNOWN・verdict不消費。
