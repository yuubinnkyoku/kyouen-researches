# Erratum: K1203 replay キット input-pins.md の sha256 転写誤記2件

調査日: 2026-12-16（本 xcheck の follow-up）。repo 方針により歴史 experiment ディレ
クトリは書き換えないため、本ファイルと K1203 への追記で erratum を記録する。

## 誤記の内容

`research/experiments/three-row-q4-k0351-replay-20261121/input-pins.md` の
「全文 sha256」欄のうち2件が、12-hex prefix のあとの尾部が崩れている。

| 対象 | 記載値（誤） | 実際の sha256（正） |
|---|---|---|
| `q34_support_exclusion.cpp` | `6960331d30e5cfa23e1ab5f695b9e5192b5e22d1b79ff3e69ac234383a75e141` | `6960331d30e57c7d61bcdaf8a133e89efd7ba0b7d983b0e5fb99bb08ecb89e4a` |
| `q34_exact_threshold.json` | `e08c4abaee256b2f3f2a53ab36f8502568bd9328691a22e06ba1ab25558959e4` | `e08c4abaee25d0edcaa957332a3f08e88959b606ddad8d8841d33df8049b1a71` |

いずれも先頭12 hex（`6960331d30e5` / `e08c4abaee25`）は正しく、
ハッシュ計算に基づく実測値で置き換えた場合にのみ崩壊する形の誤記であり、
現在の main の同ファイルの誤記はそのまま残っている。

## 影響範囲の確認

1. **出版正本アーティファクトは無傷**。replay キット指定 HEAD `e9e3bea5`
   (2026-11-21) の `q34_exact_threshold.json` を取得して現 main の実体と
   比較し byte-identical（sha256 `e08c4aba…49b1a71`・git blob
   `9cf5e1c4…`）。cpp も現 main の実体 sha256 が正しい値
   `6960331d…ecb89e4a` に一致。
2. **正しい値自体は正典の別箇所で正しく記録されている**:
   - K1203 relations の cpp 引用は8 hex prefix（`6960331d…`）のみで無事。
   - K0351 mathcore 監査キット（2026-12-16）の `input-pins.md` は
     threshold JSON 全文 sha256 を正確に記載。
3. **壊れた全文ハッシュが repo 内に存在する箇所**: GitHub code search で
   `6960331d30e5cfa2` / `e08c4abaee256b2` を検索し、
   該当が replay キットの `input-pins.md` の1箇所のみであることを確認。
4. replay キットの他の4 pin（`3c5c9596cb16` / `2571cf0614d7` /
   `e970005b9f65` / `4259d15192c1` の各 prefix、および cpp 以外の全文欄）
   は正しい。

## 判定

K1203 の結論（m=24..68 全45幅 bit-exact 再生・witness 再発見・3系統検証）への
影響は一切ない。誤りは pin 表の転写のみで、検証作業自体は正しい実体に対して
行われていた（正しい実体の sha256 が K1203 作業中に計算・比較されていたことは、
45/45 bit-exact 照合が成立していることからも裏付けられる）。
