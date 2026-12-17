# 決定性検証（determinism）

全ての走査・検証は、同じ入力に対して byte-identical な出力を 2 回ずつ
生成することで決定性を確認した。

## Python（scan_even7.py 4 パート・verify_battery.py・valley_scan.py・coset_check.py の合成出力）

- 1 回目: det-a.json
- 2 回目: det-b.json
- SHA-256（両方）: `70762df782704fe7db458bc658f3230b8ca2110ce5e9a599b5986d8a21435998`
- `cmp` 判定: byte-identical

## Node（xcheck_node.js 3 パートの合成出力）

- 1 回目: detn-a.json
- 2 回目: detn-b.json
- SHA-256（両方）: `9526f69545050b6cefa83442033f05444d63d15c806cc4c7956f1e91ea25e30d`
- `cmp` 判定: byte-identical

## 備考

- 走査コードは乱数・並列処理・時刻依存を含まない（整数演算のみ）。
  Node 側はカウンティングソート、Python 側は dict 順序（Python 3.7+ で
  挿入順保証）で、いずれも実行順序が一意に定まる。
- det-\*.json / detn-\*.json は各実装の合成サマリ（ターゲットごとの
  firstAdmissible・ncut5min・類属性・検証電池の pass/fail・walkedM）であり、
  out-scan.json / out-xcheck-node.json / out-verify.json と同じ内容を
  再生成可能な形で固定したもの。
