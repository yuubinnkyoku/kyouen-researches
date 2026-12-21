# four-row-q7-sat2-clip-circles-impact-audit-20261206-one-hundred-forty-second-host

K1722（`four-row-q7-hmirror-catalog-correction-20261205`・commit `d8480712`）の
波及監査が残務とした「K1182/K1177（掃引帯 13..85・def UNSAT）の sat2.js CNF
円カタログがクリップ円を含むか」を閉じた監査実験。142nd host・kit 3 に続く
第2成果。

## 背景

K1722 は fam2/fam3 クリップ 7 点円（8 点円の平行移動で 1 点が盤外に出た残り
7 点）が m≥69 から q7 カタログに加わることを発見した。def-UNSAT はカタログ
拡大に対して単調でないため、K1177 の掃引 CNF がクリップ円を含まないなら
帯 69..85 の UNSAT 結果は K1722 補正の影響を受ける可能性があった
（K1722 README 波及監査・残務）。

## 結論: 影響なし。掃引 CNF は最初からクリップ円を含む

4 独立証拠:

1. **構造**: sat2.js の円カタログは sat.js `buildCensus` 由来。盤上の
   任意 3 格点を通る円をすべて列挙（triples）し、盤上点数 ≥q のものだけ
   保持する from-scratch 全列挙。クリップ 7 点円は盤上 7 点を持つため
   その 3 点を通り定義上必ず生成される。パラメトリックカタログでも
   K1721 `catalog_pair_enum.js` rowRoots のような盤外根棄却もない。
2. **census 実測** (`scripts/audit_census_one.js`・`output/census_audit.jsonl`):
   w=4・q=7・m∈{68,69,70,73,74,80,85} で census 円数をサイズ別に集計し
   K1722 補正カタログと全一致。m=68: 65（全 8 点・陰性対照）・m=69: 70
   （66+4 クリップ）・m=70: 75（67+8）・m=73: 90（70+20）・m=74: 93
   （73+20）・m=80: 111（91+20）・m=85: 126（106+20）。maxPts≤8 は
   K1723（接線 7 点円の非存在）とも整合。
3. **掃引 CNF 同一性**: def-mode CNF を m=69/74/85 で再生成すると
   md5 が K1177 `records.jsonl` の cnf_md5 pin と完全一致
   （`7248650f…`/`f3784960…`/`2f78307d…`）。すなわち掃引実行時の
   CNF はクリップ円入りの完全カタログそのもの。records の curves 計数
   （m=69..85 の 17 レコード 74..130 = 補正カタログ円数+4 線）も全幅で整合。
4. **genfast3**（m=86..88 の支持証拠掃引・弦対抽象円 census）:
   完全性論は「≥q 点円は ≥2 double row を持つ」（q≥w+2）のみを要求し、
   クリップ円 (2,2,2,1) は double row 3 つで条件を満たす。window scan は
   盤上点のみを数えるため 7 点で保持される。実測: genfast3 (4,85,7) CNF は
   sat2.js CNF と byte-identical（md5 `2f78307d…`・K1182 item の較正主張を
   独立再現）。

よって **K1182（M_{4,7}=13 閉包）・K1177（帯掃引）は K1722 補正の影響を
受けない**。K1722 README の残務は閉じた。

## 並走監査との関係（出版時注記・2026-12-06）

本監査は並走高速レーンの `sat-census-clip-inclusion-audit-20261206`
（commit `0a7fddf2`・K1724 出版と同一コミット）と独立に同一結論に到達した
（142nd host は同コミット push 前に本監査を実施・出版は GitHub アクセス障害で
遅延）。よって本実験の位置づけは **第二ホスト独立確認 + 独自の CNF 同一性層** である。

同実験は三つ組再実装（m=68..80）と genfast3 verbatim 実行（m=69..88）で
生成器のクリップ円含有を確認した。本実験がこれに加えて確立するのは
**掃引 CNF バイト同一性層**: def-mode CNF を m=69/74/85 で再生成すると
K1177 records.jsonl の cnf_md5 pin と完全一致し、実際に kissat が解いた
CNF バイト列そのものがクリップ円入りの完全カタログ由来であることが確定する。
生成器の含有確認だけでは「records の CNF が別経路で生成された可能性」が
論理上残るため、この層が K1177/K1182 への影響判定を完全閉包する。
genfast3 (4,85,7) CNF の sat2.js CNF との byte 同一性（K1182 較正主張の
独立再現）も本実験の独自層。census 実測点 m=70・m=85 も本実験にしかない
（並走の三つ組再実装はメモリ上限で m=80 まで）。

## 検証スタック（`scripts/verify_audit.py`・全 PASS・fail-hard）

- [0] エンジン 3 本の sha256 pin（sat.js `fcc0cfd8…`・sat2.js `14ceb854…`・
  genfast3.js `07265e61…`・公表 dir のものと不改変）
- [1] census 7 走の再実行が `output/census_audit.jsonl` と byte-identical・
  補正カタログ全一致・m=68 陰性対照・m=69 初出現 4・m=85 帯端 20+106
- [2] sat2.js CNF 再生成 md5 が records pin と一致（3 幅）・genfast3 m=85
  が sat2.js と byte-identical
- [3] 陰性対照: census 計数改ざん検出・CNF 1 バイト改ざんで md5 変化検出
- 2 走 byte-identical（`output/verify_run1.txt`・`verify_run2.txt`・
  md5 `4cf3ff4e…`・FAILURES: 0・約 76s/走・Node heap 3.5GB）

## 再現

```sh
cd scripts && python3 verify_audit.py   # engines は同梱 (sha256 pin 済み)
```

Node.js 標準機能のみ（依存なし・決定的）。census の m=85 は
`--max-old-space-size=3500` で実行（K1182 item のいう m=86 符号化メモリ壁
の手前・既定 heap では OOM）。

## 範囲と限界

- 本監査はカタログ完全性の判定であり、新たな数学的主張はしない。
  K1182 の閉包論法（K0318 上界 + 帯掃引 + 下界証人）自体は再検証しない。
- census 一致はサイズ別計数による（点集合同一性は K1722 V1 が別実装で
  m=68..90 全一致を確認済み）。3 点列挙の構造論が定義的な完全性を担保。
- K1722 README の他の波及（K1196・K1703・K1689 は無影響）は原監査のまま。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN。verdict 不消費。
