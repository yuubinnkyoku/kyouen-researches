# 2026-12-04 高速レーン w140: CFG13 欠落 conflict の初発火 13 行を全部測定（12 クリーン・f=96 部分反例・残存機構の反証可能予測を登録）

## 実行

- K1635 の欠落 13 件（f→p=2f+1）の初発火行 k=p を、公表 w132-repaired.js
  （unpatched）と w140patch.js 機械生成の修正ハーネス（patched・conflicts += p）
  の両方で測定（`node <harness> dF p p`・13×2 行・計 783 秒・決定性）。
- patched 生成物は patch report で completeConflicts(f) == 公表+[p] を機械検証。
  f=90 は公表 w137-d90-patched.js と byte-identical（FNV-1a 4e813aaa・len 67,839）。
- 集計 w140check.js が PASS-CLEAN / PASS-PARTIAL / FAIL を判定
  （基準はスクリプト冒頭に明記・出力 outputs/w140-check.txt）。

## 結果

- **必要性 13/13**: 全行で unpatched が form + witness 違反（witness に欠落 p）。
  w137 の単一実例 (f=90, k=181) を 13 実例に拡張。
- **十分性 12/13**: f=63..95 は patched 全検査違反ゼロ・C_p collisions 発火
  （p:N・N=unpatched witness 違反数）・realized/dead は全行で不変。
- **f=96 (k=193) 部分反例（新発見）**: patched で witness クリーン・
  D96 predicate 156/156 だが refined form に 4 違反 + 6 KILLER-STRUCT-FAIL
  残存（すべて m=64=2^6, sigma=1・d=2^5 円筒・k≡1 mod 2^6・2-slack ソースで
  tw2 不発火）。K1635 修正は必要だが f=96 には不十分。
- **予測登録**: (a) f=224 k=449・(b) f=96 k=386・(c) f=288 k=577 で同残存クラス
  出現、(d) v2(f)≤4 では不出現。次回測定で検証。

## エピステミック状態

- 単一行有限完全列挙（d-mode・決定性）。必要性は 13 行の有限全称。
  f=96 残存機構の一般則は予測段階。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点 UNKNOWN・
  verdict 不消費。
