# SAT census 生成器のクリップ円含有監査（2026-12-06）

K1722 が発見した**クリップ7点円**（K0317 fam2 の8点ストリップ円の平行移動で1点が盤外・
最小盤幅 m=69・m=69..73 で 4..20 個・m ≥ 74 で 20 個）が、K1177/K1182 の def-mode UNSAT
掃引で使われた2種類の census 生成器に含まれるかを監査する。K1722 の波及監査残務 (a)
「sat2.js カタログ生成がクリップ円を含むか未監査（def-UNSAT はカタログ拡大に対して
論理上単調でないため要監査）」への回答。

## 結論: 両生成器ともクリップ円を含む。K1177/K1182 の掃引は影響を受けない。

1. **sat2.js / buildCensus（q=7 帯 13..85・q=6 帯 16..29 の生成器）**:
   `research/experiments/four-row-q6-q7-frontier-20261121/scripts/sat.js` の buildCensus は
   盤上三点組からの from-scratch 全列挙で、「盤上 ≥ q 点の円をすべて」構成する。
   独立再実装（`scripts/audit_one.js`・同一 circleABC 正規化）で w=4, q=7 の
   ≥7点円数を数えると m=68: 65（七点円0・負の対照）・m=69: 70（**クリップ4**）・
   m=73: 90（**クリップ20**）・m=74: 93・m=80: 111 と K1722 補正カタログ
   （`four-row-q7-hmirror-catalog-correction-20261205/output/catalog.json`）と完全一致
   （`output/triples_census.json`）。K1721 の catalog_pair_enum.js が見落としたのは
   盤外根を持つ行を棄却する w パラメータ化特有のバグであり、三つ組 census には存在しない。
   注: 三つ組 census のメモリ上限により m ≥ 85 幅の単独再実装は本環境では打切り
   （m=80 までで監査目的は十分・下記 genfast3 が m=85..88 を担う）。
2. **genfast3.js（q=6 延伸 m=30..34 と K1182 の m=86..88 直接掃引の生成器）**:
   出版版 genfast3.js（`four-row-q7-stabilization-closure-20261121/scripts/`・弦対抽象円）
   を **verbatim** 実行（`scripts/genfast3_driver.js`・sat.js/sat2.js は frontier 実験dir
   正本・SEVEN_SCRIPTS 指定）すると、w=4, q=7 の円数は m=69: 70・73: 90・80: 111・
   85: 126・**86: 129・87: 132・88: 135** と補正カタログ公式
   C_t(m−3) + クリップ 20 + 満点 2(m−73) に完全一致し、いずれの幅でも七点円成分
   （クリップ円）を 4/20 個含む（`output/genfast3_census.json`・全 match: true）。
   genfast3 の完全性論（q ≥ w+2 → すべての q 点円は ≥2 つの2点行を持つ）は
   クリップ円（行型 2,2,2,1・2点行3つ）を含み、1点行は k=0（x=u の単点）として
   計上、盤外の点は計上されない（K1721 型の盤外根棄却バグの構造を持たない）。
3. **q=6 掃引帯（m ≤ 34）**: クリップ7点円の最小盤幅は 69 なので、掃引幅が
   すべて 69 未満であり自明に無影響。
4. **論理的補足**: def-mode 符号化で「見落とされた曲線」があれば安全性制約の
   欠落（偽SAT）と極大性制約の過剰要求（偽UNSAT）の両方向があり得るため単調性が
   ない、というのが K1722 の懸念であった。本監査は「見落とされた円は存在しない」
   （両生成器の円集合が補正カタログと一致）ことを3系統（三つ組再実装・genfast3・
   K1722 出版カタログ）で確認し、懸念を解消する。

## 再現

```sh
node scripts/audit_one.js 69            # 三つ組 census 円数（幅指定・1プロセス1幅）
SEVEN_SCRIPTS=<frontier scripts dir> node scripts/genfast3_driver.js <closure genfast3.js>
```