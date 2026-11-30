# MANIFEST — ag2q-m2i-affine-triple-census-20261130

K1480 (M_{2^i} 共線3点組の全称理論) + K1481 (単項 hyperoval 指数センサス) の成果物一式。

## ファイルと sha256

| file | sha256 |
|---|---|
| PROOF.md | e19c84cbc309f6c32dd1f6e4a73d28b687e70fc4356c3546b47981ad35ed8f86 |
| probe_k1480.py | 7416d87c5ae112d2fb486a2379370e82ef340fe7f02ffa294960ac76c00099e2 |
| verify_k1480.py | 676bbb99cd69671bbd7967ea8c9a4494d25e0f20819e9a31de69912f8bf9a62c |
| fresh_run.sh | e66ab8c52044630a968065d6e7a0db20c05108afce76e741fac9c6ebc1983b7d |
| out/probe_k1480.json | 19bfd15d8bb532d4d630df68d6ccd9995b92ced6bae38c0d26359998a86d9fbf |
| out/verify_k1480.json | 6d0c3232e8b22d1847167110703e9164580cb30f2a29d777170732e84af485e3 |

## 再現

`sh fresh_run.sh` (~4 秒): probe 実行 → out/probe_k1480.json の sha 出力 →
verify 実行 → out/verify_k1480.json の sha 出力 → K1480_FRESH_RUN_OK。

- probe: 216 checks ALL_OK、決定的 (log/exp 表・第一原始多項式
  h=3..8 決定的走査) で 2 走 byte 同一。
- verify: 168 checks ALL_OK、決定的 (carryless GF・第二原始多項式・
  μ-first 正規化) で 2 走 byte 同一。

## 注記

- 実行環境リセットにより verify は本ディレクトリ用に再構成された
  (非メンバー check の detail 文字列簡約)。数値的主張は全て probe と
  照合済み。経緯は PROOF.md §6.6、2026-11-30 の log 参照。
- 旧 verify sha (dc242ce0…) は再構成前のもの。本 MANIFEST の
  6d0c3232… が現行版。
- check.py/build.py は repo 全体取得の失敗により未実施 (PROOF.md §6.7)。
