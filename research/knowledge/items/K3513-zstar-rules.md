---
id: K3513
title: "ZSTAR RULES: 1-free族の崩壊band下限の決定則 (ZSTAR-2M: mixed族 zstar=s-2m・Z0-CLASSIFICATION: (w+1,w,w)/(w+1,w+1,w)型と2トークン族がzstar=0・ALL-EQ-3/4)・K3512 ERRATUM #2訂正"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "ZSTAR RULES (2026-12-27 0445z; complete machine verification s<=18 + spots s<=25): for the kappa=1 residual game H(R;X;z) with 1-free X (no token 1, |X|>=2), m=min(X), s=sum(X), Y=(s-m,m), define zstar(X) = the smallest z such that H(R;X;z')=H(R;Y;z') for ALL R and ALL rows z' in [z,s] (collapse-band lower edge; each row comparison complete via R<=s+z+n-2 with K1312 T-CSUM tails). (1) Z0-CLASSIFICATION (conjecture): zstar=0 iff |X|=2 (trivial Y=X) or X is a Z0-form: exactly 3 tokens, (w+1,w,w) or (w+1,w+1,w), w>=2. Verified on ALL 367 1-free families s<=18 (8 Z0-forms, w=2..5) + spots w=6,7 at s=19..23 ((7,6,6),(7,7,6),(8,7,7),(8,8,7) all zstar=0). (2) ZSTAR-2M (conjecture): for every other 3+-token 1-free X (mixed: not all-equal, not Z0-form), zstar = s - 2m — the 2-token body governs X exactly on the rows [s-2m, s]. Verified on all 280 mixed families s<=18 (bad 0) + 11 spots s<=19..23 incl. min=5,6. COROLLARIES: the K3512 E3 band observation (rows s-1, s-2 collapse for 1-free) is immediate for m>=2 (2m>=4 puts both rows inside the band); the m=1 boundary is exactly the K3512 E3b all-ones deviation lemma (has-1 all-ones fail at row s-1, R=s+2, PROVED). Direct input to the K3511 descent program: for m>=k the level-k constraint rows s-1..s-k are all 2-token-computable. (3) ALL-EQ-3/4 (conjecture): all-equal families (w^3) have dist=2w-2 (verified w=2..7: 2,4,6,8,10,12) and (w^4) have dist=2w-1 (verified w=2..6: 3,5,7,9,11); a>=5 all-equal recorded as data only ((2^a>=5): 4, (3^5): 4, (3^6): 6, (5^5): 8 — no closed form yet). (4) ERRATUM #2 (correction of K3512 first publication): the z=0 3+-token families were misquoted there as (5,3,3),(6,3,3),(5,4,3),(4,4,4) — those are dist=6 mixed families; the correct s<=12 list is (3,2,2),(3,3,2),(4,3,3),(4,4,3) (Z0-forms w=2,3). K3512's audit.json raw zstar data was always correct; K3512 report/item/log corrected alongside this kit. (5) BAND-EDGE STRUCTURE (data, s<=14, 79 fams): the first failing row zstar-1 fails at only 1-5 R-points (distribution {1:2, 2:14, 3:23, 4:28, 5:12}); single-point edges are exactly (2,2,2) and (2,2,2,2) — suggesting the mixed analogue of the E3b deviation-position lemma as the proof route. Machine: S0 engine cross 11,410 pts, S1 complete census 367 fams (classification + 2m rule bad 0), S2 spots 17, S3 edge census, TAMPER 2/2 (wrong rule 2m-1: 280/280 violations; Z0-forms-as-mixed: 8/8 violations), deterministic byte-identical audit"
relations:
- type: extends
  target: K3512
  note: zstar census (E7) の決定則化。E3 band観測はZSTAR-2Mのm>=2での系、E3b補題はm=1境界に対応。ERRATUM #2 (z=0族の誤記) を訂正
- type: related
  target: K3511
  note: 降下プログラムへの直接入力: m>=k ならレベルk制約の行 s-1..s-k はすべて2トークンbodyで計算可能。L1(s)・L2(s)検証の足場
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。行比較のR<=s+z+n-2完全性の根拠
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v (proved)。S0エンジン交差の基準
- type: related
  target: K3509
  note: 全1族CF (proved)。S0交差検査用。E3b補題 (m=1境界) の全1側の正体
- type: related
  target: K3502
  note: 2トークン閉形式 (proved)。band内の行の値の正体 (Yの行はbodyで計算可能)
artifacts:
- path: research/experiments/zstar-rules-0445z-20261227/verify.js
  role: verifier
  note: 主検証器 (S0-S3・TAMPER・fail-closed・決定的)。367族完全census+スポット、違反0
- path: research/experiments/zstar-rules-0445z-20261227/report.md
  role: proof
  note: 正本記録 (決定則・構造的意味・E3/E3bとの接続・ERRATUM #2・電池・限界)
- path: research/experiments/zstar-rules-0445z-20261227/output/audit.json
  role: data
  note: 実測値正本 (zstar完全map 367族・全等dist表・band端構造収録・2回実行byte-identical)
- path: research/experiments/zstar-rules-0445z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (出版blob 563e361f...とbyte一致)
- path: research/experiments/zstar-rules-0445z-20261227/vtoken.js
  role: verifier
  note: K0832単一トークン閉形式vの転写 (出版キットとbyte一致)
- path: research/experiments/zstar-rules-0445z-20261227/cf.js
  role: verifier
  note: K3509全1族閉形式CF (S0交差検査用・出版blob 1e15a6bd...とbyte一致)
- path: research/experiments/zstar-rules-0445z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本
- path: research/log/2026-12-27-zstar-rules.md
  role: log
  note: 実行記録 (発見経緯・ERRATUM #2・教訓)
scope: >-
  κ=1残余ゲームH(R;X;z)の1-free族 (トークン1を含まない・|X|>=2) の崩壊band
  [zstar, s] の下限 zstar の決定則。(1) Z0-CLASSIFICATION: zstar=0 ⟺
  2トークン族 or Z0-form (w+1,w,w)/(w+1,w+1,w)。(2) ZSTAR-2M: その他の
  3+トークン族 (mixed) では zstar=s-2m。(3) 全等族: (w^3) dist=2w-2・
  (w^4) dist=2w-1 (a>=5はデータのみ)。(4) K3512 ERRATUM #2の訂正。
  (5) band端の失敗構造 (小規模・データ)。s<=18完全 (367族) + s<=25スポット。
  has-1族のzstar・a>=5全等族の閉形式・全称証明は次課題。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  機関: 出版エンジン (git blob 563e361f...照合byte一致)。S0: 単一 vs K0832 v
  6,860点・全1 vs K3509 CF 4,550点 bad 0。S1: s=4..18 全1-free 367族の完全
  zstar census (2トークン64・Z0-form 8・全等15・mixed 280)。Z0-CLASSIFICATION
  違反0 (2トークンとZ0-formはすべてzstar=0、それ以外のzstar=0は存在しない)。
  ZSTAR-2M: mixed 280族すべて zstar=s-2m・違反0。全等族dist表:
  (2^3):2, (2^4):3, (3^3):4, (2^5):4, (4^3):6, (3^4):5, (2^6):4, (2^7):4,
  (5^3):8, (3^5):4, (4^4):7, (2^8):4, (6^3):10, (3^6):6, (2^9):4。
  S2: s=19..25スポット17族 bad 0 (Z0-form w=6,7: zstar=0。mixed 11族:
  zstar=s-2m、min=5,6を含む。(7^3): dist=12=2w-2、(6^4): dist=11=2w-1)。
  S3: band端 zstar-1 の失敗R点数分布 {1:2, 2:14, 3:23, 4:28, 5:12}
  (s<=14・79族・1点失敗は(2,2,2),(2,2,2,2)のみ)。TAMPER: 誤規則
  zstar=s-2m-1 に280/280族が違反・Z0-form除外規則に8/8族が違反 (検知)。
  決定性: audit.json 2回実行 byte-identical (sha256 7053a0a0...)。
  各行比較は R<=s+z+n-2 で完全 (K1312 T-CSUM)。check.py/build.py 未実行
  (慣例開示)。
---

# ZSTAR RULES: 1-free族の崩壊bandの完全決定則 (K3513)

## 命題

1-free X（|X|≥2）、m=min(X)、s=sum(X)、Y=(s-m,m) とし、
zstar(X) = H(R;X;z')=H(R;Y;z') が全R・全行 z'∈[zstar, s] で成立する最小 z
（各行比較は R≤s+z+n-2 で完全・tailはK1312で両側 s mod 2）とする。

1. **Z0-CLASSIFICATION（予想）**: zstar=0 ⟺ |X|=2 または X が Z0-form
   （3トークン・(w+1,w,w) または (w+1,w+1,w)、w≥2）。
2. **ZSTAR-2M（予想）**: その他の3+トークン1-free族（mixed）では
   **zstar = s - 2m**。2トークンbodyはXをちょうど行 [s-2m, s] で支配する。
3. **ALL-EQ-3/4（予想）**: 全等族 (w^3): dist=2w-2（w=2..7検証）、
   (w^4): dist=2w-1（w=2..6検証）。a≥5 はデータのみ。

## 構造的意味

- K3512 E3のband観測（1-freeは行 s-1, s-2 でも崩壊）は ZSTAR-2M の
  m≥2 での系（2m≥4 ⟹ 両行はband内）。
- m=1 境界がK3512 E3b補題（has-1全1族は行 s-1 の R=s+2 で逸脱・PROVED）。
  band幅はmとともに縮む構造の端。
- K3511降下プログラム: m≥k ならレベルk制約の行 s-1..s-k はすべて
  2トークンbodyで計算可能。L1/L2検証の一般化の足場。

## ERRATUM #2（K3512訂正）

K3512初版は z=0 族を (5,3,3),(6,3,3),(5,4,3),(4,4,4) と記載していたが誤り
（これらは dist=6 の mixed族）。正しくは (3,2,2),(3,3,2),(4,3,3),(4,4,3)
（Z0-form w=2,3）。K3512のaudit.json実データは初版から正しい。
K3512のreport/item/logは本キットと同時に訂正済み。

## 検証

S0 11,410点・S1 367族完全（違反0）・S2 17スポット・S3 79族端構造・
TAMPER 2/2検知・決定的 byte-identical。
正本は [実験report](../../experiments/zstar-rules-0445z-20261227/report.md) と audit.json。

## 限界・次課題

- 全称は予想（s≤18完全+s≤25スポット）。証明ルート候補: band端の失敗は
  1-5点と小さい（S3）ので、端行の逸脱位置の一般形（E3bのmixed版）を
  決定できれば帰納で閉じる可能性。
- a≥5 全等族の閉形式は未確定。
- has-1族の zstar（非全1族の行 s-2 は未走査）。
- 標準11×11の空盤UNKNOWN不変・verdicts不消費 (adoption-pending)。
- check.py/build.py 未実行（慣例開示）。
