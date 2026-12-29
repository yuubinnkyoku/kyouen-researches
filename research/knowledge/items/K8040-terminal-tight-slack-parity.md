---
id: K8040
title: 極大安全終端の均衡スラック証明とGF2行空間による勝敗パリティ確定
kind: proposition
status: proved
topics: [residual-games, search-methods, strategy-length, verification, variants]
aliases: []
relations:
- type: related
  target: K8035
  note: 反偶奇終端の完全列挙に代え厳密線形証明でその不存在を示す
- type: related
  target: K8036
  note: 極大面ピボット列挙を必要としない別の勝敗確定ゲート
- type: related
  target: K0291
  note: 終端サイズが一様との一般仮定はせず証明可能な偶奇だけを確定
artifacts:
- path: research/experiments/terminal-tight-slack-parity-20261230/README.md
  role: proof
  note: 極大性横断不等式・必須クリーク・均衡スラック・GF2証明と指数分離
- path: research/experiments/terminal-tight-slack-parity-20261230/scripts/verify.py
  role: verifier
  note: LP候補生成と厳密証明検査、直接mex有限照合
- path: research/experiments/terminal-tight-slack-parity-20261230/scripts/check_certificate.py
  role: verifier
  note: Fractionのみの独立証明checker、格子証人の幾何再構成
- path: research/experiments/terminal-tight-slack-parity-20261230/scripts/reference.py
  role: source
  note: K8035の直接残余生成とmex参照
- path: research/experiments/terminal-tight-slack-parity-20261230/output/audit.json
  role: data
  note: 合成71盤・実格子60後期残余の有限監査
- path: research/experiments/terminal-tight-slack-parity-20261230/output/certificate-grid.json
  role: certificate
  note: 実11×11後期残余、終局長2または4の偶奇証明
- path: research/experiments/terminal-tight-slack-parity-20261230/output/certificate-star.json
  role: certificate
  note: 星グラフの異長終局の偶奇証明
- path: research/experiments/terminal-tight-slack-parity-20261230/output/certificate-sunflower.json
  role: certificate
  note: rank4ひまわり族の異長終局の偶奇証明
- path: research/experiments/terminal-tight-slack-parity-20261230/output/check-grid.json
  role: data
  note: standalone格子証明検査
- path: research/experiments/terminal-tight-slack-parity-20261230/output/check-star.json
  role: data
  note: standalone星証明検査
- path: research/experiments/terminal-tight-slack-parity-20261230/output/check-sunflower.json
  role: data
  note: standalone rank4証明検査
- path: research/experiments/terminal-tight-slack-parity-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "任意有限残余禁止超グラフの通常プレイ終端石数区間と偶奇確定。証明成立時のみ勝敗確定。"
evidence: "整数不等式の均衡スラック恒等式、GF2行空間と整数双対の全称証明。LP数値結果そのものではなく有理証明を独立検査。"
---

極大安全集合の指示ベクトルが満たす安全容量・極大性横断節・必須クリーク下界を線形不等式化できる。非負有理係数による均衡スラック恒等式は全終端での複数行の等式化を証明する。等式のmod2行空間に全1ベクトルが属せば、終端サイズが複数でもその偶奇が確定し、通常勝敗を探索なしで決められる。

奇数花弁のrank3/4ひまわり族では指数個の安全状態があってもO(q²m)の整数等式・横断証明で偶奇を確定できる。実11×11後期残余60例中7例で区間又は偶奇証明成立。一例では終端長2,4で区間下界上界は一致しないが偶奇を直接確定した。立証不能な局面は通常探索へ戻す。空盤勝敗・高速化は未実証。

[証明・監査](../../experiments/terminal-tight-slack-parity-20261230/README.md)
