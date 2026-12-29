---
id: K8057
title: ZDD反単調上下界による有限深さ勝敗証明と影差融合
kind: proposition
status: proved
topics: [residual-games, search-methods, verification, statistics, strategy-length]
aliases: []
relations:
- type: extends
  target: K8054
  note: 層別記号後退に対する早期確定と融合影差。
- type: related
  target: K8042
  note: ビット並列後退固定点との比較。
artifacts:
- path: research/experiments/zdd-antitone-bands-20261230/README.md
  role: proof
  note: 反単調境界、remoteness、融合再帰。
- path: research/experiments/zdd-antitone-bands-20261230/scripts/verify.js
  role: verifier
  note: 独立SGと有限比較。
- path: research/experiments/zdd-antitone-bands-20261230/output/audit.json
  role: data
  note: 小盤と構成族の監査と上限停止。
- path: research/experiments/zdd-antitone-bands-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ。
scope: 有限下方閉安全族での一点追加通常プレイP/N。
evidence: 反単調固定点の帰納と影差split、独立SGおよびremoteness照合。
---

T(A)=S\D(A)の反単調上下界は任意roundで健全、h+1以内に全確定。未seedでの最初の確定roundはminimax remoteness+1。R(F,A)=F\D(A)を直接融合計算できる。160乱数、60実5×5、9実11×11終盤で厳密照合。しかし記号節割当が層別より増える例も多く、融合も無条件の改善でない。n40パスの融合bandは100,000節capで停止。初期盤勝敗や速さは未主張。

[証明・監査](../../experiments/zdd-antitone-bands-20261230/README.md)
