# ktpi lean certificate extension 0450z（高速レーン）

Stake claim: research/claims/2026-12-23-0450z-ktpi-lean-cert-extension-stake.md
(08259eb9)。無条件証明書 (CERT-NOFAIL) の連続範囲を j ≤ 266 から
j = 267..452 へ延伸するチャンク出版のキット。

- パイプライン: ktpi-shadow-1600z-20261219 キットの
  scripts/{ray_pipeline_lean.py, ktpi_lean_scan.py} を**不改変**で使用
  (k = 22j, t = 7j, lean 決定手続き)。ドライバは resume-safe
  (done j を skip するため環境再起動後に再開できる)。
- slim 規約: minTT/Xw/Xd を {sha256, digits} に置換、他フィールド完全保持。
  ktpi-shadow-1600z-20261219/outputs/lean-131-266-slim.jsonl
  (j ≤ 266 証明書の公刊 slim) と同一規約・直接連結可能。

## チャンク 1: j = 267..298 [COMPUTED]

- **32 証明書すべて CERT-NOFAIL** (cert_nofail, tt_valid, T1, T2 成立・
  fail_conj なし)。無条件 no-resumption 支持の連続範囲は
  **j ≤ 298** に延伸 (構造 6 点は別途 j ≤ 266 キット所収のまま)。
- 天井 k = 6534 (j=297)、1 証明書あたり ~23-28s (j=267) → ~28s (j=298)。
- 出力: outputs/lean-267-298-slim.jsonl (32 レコード)。
  slim の sha256/digits は生レコードと全件一致を検証済み
  (検証スニペットは下記)。
- 決定性観測: 環境リセットで j=267..278 を 2 回計算したところ
  Xw/m・minTT/m・Xd/m・tt_pair は全メンバーで完全一致
  (lean pipeline の決定性を副次的に再確認)。

## エピステミック状態

- j = 267..298 の無条件証明書: [COMPUTED] (本キット chunk 1)
- j = 299..452: 未着手 (チャンク 2 以降で継続・天井 k = 9944)
- 全 j ≥ 41 の no-resumption: 引き続き [CONJECTURE]
  (無条件証明書は j ≤ 298 + 構造 6 点。厳密スイープ支持 j ≤ 1300 は
  K2858 で真候補集合の下で再成立済み)
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費

## 再現

```sh
# scan (resume-safe; scripts は shadow-1600z キットから不改変取得)
python3 ktpi_lean_scan.py 267 452 lean-267-452.jsonl
# slim (本キット scripts/slim_lean.py)
python3 slim_lean.py lean-267-452.jsonl lean-267-298-slim.jsonl
# 検証: slim の sha256/digits が生レコードと全件一致すること・
# verdict == CERT-NOFAIL・cert_nofail・tt_valid・T1・T2・not fail_conj
```

## ファイル

- scripts/slim_lean.py — lean レコード専用 slim 化
  (shadow-1600z の slim_jsonl.py はフィールド名が sweep 用で
  lean レコードと不一致のため新設)
- outputs/lean-267-298-slim.jsonl — chunk 1 (32 レコード)
