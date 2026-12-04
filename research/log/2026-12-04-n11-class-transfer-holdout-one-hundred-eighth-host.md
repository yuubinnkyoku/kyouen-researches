# 2026-12-04 n11 108th host: whole-class holdout validation of the class-transfer predictions + 16513 battery pre-registration

Host: 108th long-term-lane execution, audit-only (no compiler
toolchain, no git binary, network 403, python3 only, GitHub via the
connector API). Session-start HEAD ff42852b (w143 fast-lane; no n11
paths moved). Experiment:
`research/experiments/n11-class-transfer-holdout-one-hundred-eighth-host/`.

## 確定事実

1. **106番ledger scriptがthird-host-verified**: 主要script
   `backlog-prediction-ledger-one-hundred-sixth-host.py`（blob
   `f729998b`）不改変再実行で175行台帳CSVが**byte-identical**
   （md5 3e57e863...再現）・stdout reportも出版ledger-report.txtと
   **diff empty**（このhostでは出力パス行すら一致）・FAILURES: 0。
   106→107→108の3ホスト全部byte-identical。
2. **141行の実測thirdコストdatasetを再構成**（新規）: 12643 37行
   （492-528・5件の30M rerunを真のコストとして含む）・13758 53行
   （545-597）・14103 51行（598-649 **ただし648を除く** - 96番
   premeasureがfresh行をスキップしていたことを確定）。台帳の101
   MEASURED_THIRDセルが101/101で一次CSVと一致。106番のheuristic
   2点が同scriptの定義から再現: 4915606 = clean-32 upper median・
   6780970 = legal>=95 13行のmedian。
3. **legalは12643内でのみコストを予測する**（新規）: クラス内
   OLS R²(ln third ~ legal) は12643 0.26 vs 13758/14103 0.02/0.02。
   per-row legal条件付けは12643-fresh行（529-544）のみ正当で、
   648/650と16513には不正直。
4. **whole-class holdoutで分布転写を検証**（新規）: 各クラスを
   「未測定」と見なして他2クラスのプールから予測。プール[q10,q90]
   はheld-out 12643/13758/14103の56.8/90.6/78.4%を被覆（名目80）。
   クラス/プール中央値比は**[0.816, 1.280]** - クラス間転写の
   systematicの正体は中央値シフト。**非循環の拡大帯検証**: 他2
   ホールドアウトの中央値比レンジで拡大した帯は89.2/90.6/82.4%
   を被覆（全部で>=80%）→ この拡大則を16513に適用する前に検証済み。
5. **106番のclass-median手法が較正済み**（新規）: クラス内LOOで
   141行全体の被覆は[q25,q75] 46.8%（名目50）・[q10,q90] 76.6%
   （名目80）- 529-544に使った手法は正直。12643のlegal条件付け
   版は81.1%被覆でより狭い→529-544のsecondary per-row点として採用。
6. **105/106番のhigh-legal点（648/650）はノイズ范围内**（新規）:
   決定的bootstrap（LCG seed 12345・2000置換）でhigh-legal(13)
   中央値6.78M vs 残り(38) 5.63Mの差はp=0.271。**検証済みの
   14103クラス履歴帯**（点6.32M・q10-q90 [3.63M, 17.09M]）を出版。
   6.78Mはノイズ内の代替値として留保。
7. **ratio modelのクラス間転写が全利用可能テスト点で成立**（新規）:
   12643のみの32 cleanペアでfitし、非12643の4ペア（k18/580/582/585）
   で評価するとworst |resid| 0.0030 vs 12643-only LOO包絡0.0191で
   全部INSIDE。台帳が12643→13758/14103に依存する転写は仮定でなく
   直接裏付けられた。
8. **最弱71行に機械採点可能なaddendum**（新規・
   `prediction-addendum-529-703.csv`・71行）: 529-544は検証済み
   クラス履歴帯（点5.71M - 5件の30M rerunを含む37行中央値。106番の
   4.92Mはclean-32のみ）+ legal条件付けsecondary・648/650は検証済み
   クラス帯・651-703は転写拡大帯[2.13M, 19.17M]（プール中央値5.38M
   ×中央値比レンジ[0.82, 1.28]）。r529にはwatch flag: 単発
   （ペアなし・証拠でない）recovered third 10,897,398はクラス履歴の
   p81に位置。
9. **16513 batteryの反証可能な事前登録**（新規）: 期待battery gate
   総量（4-pass）**323M nodes・転写拡大帯[264M, 414M]**（104番の
   98,770 nodes/sでflat-rate ~3.63h - 計画値のみ）。15M-cap昇格の
   期待値はプール率で53行中1.5行（最悪観測クラス率14103相当で3.1行）。
   104番の一様15.41M per-row上界は817Mを含意し、転写予測は2.5倍低い。
   **battery総量が414Mを超えれば転写は反証**。
10. **negative control 3/3発火**（台帳セル改ざん検出・プール中央値
    要素改ざん→16513点が>10倍移動・fit切片+0.01→battery総量1.2%移動）。
    自scriptの2連続実行がstdout・addendum CSVともbyte-identical
    （決定性確認・bootstrapは固定LCG seed）。FAILURES: 0。

## 教訓

- **クラス転写の誤差はratio modelの誤差とは別物**: ratioのLOO包絡
  （±2.2%）はクラス内の精度であり、クラス間のsystematic（中央値比
  [0.82, 1.28]）はそれより1桁大きい。16513のような前例ゼロのクラス
  への予測は、プール分布×中央値比レンジという形でしか正直に書けない。
- **legal条件付けはクラス毎に判定しないと不正直になる**: 12643では
  R²=0.26で使えるが、13758/14103ではR²≈0.02で、105/106番が648/650に
  使ったhigh-legal転写はbootstrap p=0.271のノイズだった。「分布近似」
  と「per-row条件付け」の使い分けをクラス毎のR²で機械判定できる。
- 106番のheuristic点4915606は「30M rerun 5行を除外したclean-32の
  upper median」であり、真のコスト分布の中央値（5.71M）より16%低い。
  heuristicの定義をscriptから再導出して比較するまでこの差は可視化
  されていなかった。
- connectorの`file_system.write_file`へのprogrammatic受け渡しは
  byte忠実（14ファイル0 mismatch・blob sha1全件一致）。手写し経路は
  今回不要。

## エピステミック状態

標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure
class（12643・13758・14103・16513含む）は**全時点UNKNOWN**。verdict不消費・
全行adoption-pending scratch・WIN行裁定はchain owner待ち・nodes/wall_sは
df-pn bookkeeping。今回の予測はholdout較正済みの計画hintであり、
いかなるverdictの証拠でもない。次候補（測定host待ち・run order不変）:
①529-544測定（12643完走・今回の検証済み帯に採点可能）②13758 gate
battery 50行（r580が決定性checkpoint）③14103 WIN 11行（30Mは608/611/617
に事前確保・616/644は15Mで走らせcap時のみ昇格）④14103 LOSS+fresh
648/650⑤16513 651-703（battery総量[264M, 414M]・昇格件数が今回の
事前登録に採点可能）。
