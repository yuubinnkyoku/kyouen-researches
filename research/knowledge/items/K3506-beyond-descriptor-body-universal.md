---
id: K3506
title: beyond行記述子=ボディ全称 (descrBeyondGen(f)=bodyFor(f)、全f>=0・d>=f+2)
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [beyond-descriptor-body-universal]
relations:
  - type: depends_on
    target: K3490
    note: ボディ定義 (makeOdd/makeEven/bodyFor)
  - type: depends_on
    target: K3503
    note: descrBeyondGen定義・beyond行の有限確認 (f<=16)
  - type: supports
    target: K3502
    note: 帰納ステップ・基底のbeyond行変換を全称で正当化
  - type: related
    target: K3504
    note: 族0橋
  - type: related
    target: K3505
    note: 系A2 (基底y=1) の変換で使用
artifacts:
  - research/experiments/vertical-fiber-beyond-descr-universal-20261227/report.md
  - research/experiments/vertical-fiber-beyond-descr-universal-20261227/verify_beyond_universal.js
  - research/experiments/vertical-fiber-beyond-descr-universal-20261227/output/audit.json
scope: 2トークン縦ファイバー、全族 f>=0 のbeyond行 d>=f+2
evidence: 手証明 (8ケース規則照合) + 機械監査 1,729,606点 bad 0 (新規取得正本で再実行・再現)

## 主張

**定理B1.** すべての f>=0、d>=f+2、z>=0 (x=z+d>=1)、R>=0 において
descrBeyondGen(f, par(z), R-z, x) = bodyFor(f)(z,x,R)。

## 証明の骨子

- descrBeyondGen はzp分岐なしの統一5規則 (r1 ladder / r2 ピン点 / r3 bk /
  r4 band / r5 tail)。merge枝はbeyond行で不活性、R<=0 で両側0。
- 値2: r1=ladder、r2=ピン点 (ボディのゲート付きピン枝は op∈[f+1,2f] が d<=f を
  強制しbeyond行で不活性、残る R===z+2f+(zpが1なら0、それ以外1))。
- 値1: r3=bY。r4∪r5 vs band系∪tail は f偶奇×zp×d偶奇の8ケースで照合。
  中心的観察: r5 の par(x+f)=1 は par(x) と par(f) の排他的論理和により
  makeOdd tail (x偶) と makeEven tail (x奇) を一様に符号化し、r4 が off=x+f で
  発火するかは par(x+f) で決まり、bandBase/band (上限x+f) と bandInt (上限x+f-1)
  の区別に正確に対応する。

## 意義

K3503のbeyond行有限確認 (f<=16) を全fに拡張。K3502の帰納ステップと基底の
beyond行変換が全称で正当化され、残課題は descrFam=body (f>=2、d=-f..f+1) のみ。

## 限界

- K3502全体は open。
- node検証器は公開時点でネイティブ未実行 (軽量環境)。
- 11x11 root: UNKNOWN、verdicts not consumed、adoption-pending。
