# DEF3-D7 二重抽出等価検証 + V13/V14 電池 (DEF3-D8 A子 closure・DEF3-D9 完全 claim-only 化) (0645z fast lane)

## 背景

本レーンは DEF3-D7 (H(s-3,X,s-10), s>=10) を独立に法則抽出し
(census s=10..24 から一発 bad=0、census+OOS+far-OOS 66,176 族
engine bad=0、TAMPER 28/28、Py xcheck 三重)、V13/V14 電池まで
完了した時点で出版前チェックを実施したところ、並走レーンが
K3615 (9d00a6d6, 06:28:09Z) として同一法則を出版済みだった。
重複を避け K3607/K3610 前例に従い等価検証に切り替えた。

K3615 正典 (kit research/experiments/def3d7-law-v13-0630z-20261228/
claims_def3d7.js, sha256 86988605…) を取得し byte-exact bridge
(sha256 一致) を確立。

## 1. 二重抽出の機能等価 (三方向検証)

本レーン抽出 (claims_def3d7.js) と K3615 正典
(claims_def3d7_canon.js) と pinned engine (865b2f71…) の三方比較を
全 in-domain s=10..34 (66,176 族) で実施:

- s=10..24 (7,241) + s=25..30 (21,291): disagree=0 badMine=0
  badCanon=0
- s=31..34 (37,644, 27 chunk, 1500族/chunk・chunk毎 fresh node):
  disagree=0 badMine=0 badCanon=0 (27/27)

→ 2 つの独立抽出はテキスト diff があるにもかかわらず
(m1 の m=2→par(s) を明示分岐にするか else 経路に含めるか、
mu4/mu5 統合、j=1 の「s 偶」vs「par(s)」表現) 全定義域で機能同一。
両方とも pinned engine と一致。

## 2. 本レーンの独立検証 (K3615 の再確認)

- census s=10..24: 7,241 bad=0 (一発)
- OOS s=25..30: 21,291 bad=0
- far-OOS s=31..34: 37,644 bad=0 (27/27 chunk)
- TAMPER 28/28 検出 (K3615 は 41/41・異なる突然変異集合で両方全棄却)
- 独立 Python xcheck (生再帰・独立ポート) s=10..24: 7,241
  badClaim=0 badEngineVsJS=0 (三重検証)

→ K3615 の信頼性が独立抽出経路からの収束で強化された
(K3609/K3610 と同じパターン、3 例目)。

## 3. V13 電池: DEF3-D8 縦還元の A子 closure (K3615 未検証の新結果)

def3d8 = mex{A子 def3d7claim (NEW, DEF3-D7 点, family s-1,
トークン手 x→x-1), B子 engine H(s-4, X∖1, s-10) (DEF3-D6 点,
family s-1, 1除去手), C子 1^def4d8claim (K3613, DEF4-D8 点,
family s)} が s=11..30 (28,490, 4 chunk) で engine H(s-3,X,s-11) とも
K3608 def3d8claim 正典とも 0 不一致 (s=11 は z=0 で C子なし)。

→ K3613 V11 電池の A子 closure。DEF3-D8 縦還元の残 engine 依存は
B子 (DEF3-D6) のみ。等価検証 (§1) により A子に K3615 正典を
使っても同一結果。

## 4. V14 電池: DEF3-D9 完全 claim-only chain (本 kit の主成果)

def3d9 = mex{A子 def3d8claim (K3608 正典, family s-1), B子
def3d7claim (NEW, DEF3-D7 点, family s-1, 1除去手), C子
1^def4d9claim (K3614, family s)} が s=12..30 (28,434, 4 chunk) で
engine H(s-3,X,s-12) とも K3606 def3d9claim 正典とも 0 不一致
(C子は s>=13 発火, s=12 は z=0 で C手なし)。

→ **DEF3-D9 縦還元の 3 子すべてが claim-only** (K3609 V8-FULL
DEF2-D9・K3611 V9-FULL DEF2-D8・K3615 V11-FULL DEF2-D7 に続く
4 本目の完全 chain)。K3606 (DEF3-D9)・K3608 (DEF3-D8)・K3614
(DEF4-D9)・DEF3-D7 (K3615/本抽出) の 4 独立法則が単一 mex で整合。
トップ点の engine は照合専用で、子計算に engine 依存ゼロ。

## 構造観察 (定理ではない)

DEF2-D7 (K3609) ↔ DEF3-D7: クラス・r 層の完全同一骨格で値関数だけ
parp→par 反転。mu2 r=0 の例外値も値関数追従 (DEF2-D7:
(mn=3∧sig奇)→2・tight {[3,3],[4]}→0、DEF3-D7: mn=3→par(s)・
tight→2、いずれも「族の s における値関数値」に一致)。
mu3 は n1/R 統合で純粋 par(s) (DEF3-D8 の mu3R r=0 R=[4]→1 例外は
D7 に存在しない)。

## 依存ピン (sha256)

- engine.js: 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (K3513系, git blob 563e361f)
- claims_def3d7_canon.js (K3615 正典): 8698860567932c99f98ff17a7d5a868b70a90e86c40865a978bd64274592e2d3 (byte-exact bridge)
- claims_def3d8.js (K3608 正典): c3795722f63e6431499732c845766adaef66b71f6489012de363a7bdd518e6c6
- claims_def3d9.js (K3606 正典): c45897b6e7d6edbedce0dbbec306b39985abcfaa4a18439ab4ef9dfca9879a17
- claims_def4d8.js (K3613 正典): (MANIFEST 参照)
- claims_def4d9.js (K3614 正典): (MANIFEST 参照)
- claims_def3d7.js (本レーン抽出): (MANIFEST 参照)

## Status

CLAIM (機械検証済み予想、全称定理ではない)。等価検証 envelope
s<=34、V13/V14 電池 envelope s<=30。11x11 空盤 UNKNOWN・verdicts
不消費・全 row adoption-pending scratch・WIN/LOSS adjudication は
chain owner 専権・check.py/build.py 未実行 (scheduled task, PC 到達不可)。

## NEXT

- DEF3-D6 (H(s-3,X,s-9), s>=9) 法則化 → V13 B子 closure
  (DEF3-D8 縦還元の最後の engine 依存)。
- DEF4-D7 (H(s-4,X,s-11), s>=11) 法則化 → DEF4-D8 の A子。
- far-OOS s=35..37。
