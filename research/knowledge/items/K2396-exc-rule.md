---
id: K2396
title: "K2394次課題(c)決着 EXC-RULE: 例外リストの非-hindsight選択規則——正saving予測のa-priori特徴はd2 exact（between/total 0.428）・wk（0.245）・bk（0.151）でgは微弱（0.037・K2392のresidual gap支配性と逆位相）・mean(dm2,bk)規則はhindsight回収分の95-98%をfold-back base上でout-of-sample回収（mod2 1,615,897 vs hindsight 1,612,270・overrideペアは2.7倍）・re-fit base上では例外は常に悪化（db +28,339/dbg +47,072 mod2）・最良out-of-sampleはdbg re-fit表（1,549,476/1,542,444）のまま——fold-back圧縮ペナルティはin/out-of-sampleで安定（+126,597/+132,337）"
kind: computation
status: computed
topics: [n11, pruning, certificates, measurement, coordinator, cross-validation]
aliases: [EXC-RULE, NON-HINDSIGHT-EXCEPTIONS, SAVING-REGRESSION]
relations:
  - {type: extends, target: K2394, note: "次課題(c)決着: 例外リストの非-hindsight選択規則。正saving予測の特徴分解・規則曲線・CVでの一般化測定"}
  - {type: depends_on, target: K2394, note: "kit（foldback.py）のparts A〜Kをverbatim再利用（part-K lattice・fold-back・例外曲線・CVの全pin再現含む）・4例外baseのsaving会計を前提"}
  - {type: related, target: K2392, note: "gはresidual gapの支配特徴だがsaving予測では微弱（0.037）と逆位相。残留のD-content heterogeneity結論と整合"}
artifacts:
  - {path: research/experiments/n11-exc-rule-1035z-20261215/scripts/exc_rule.py, role: measurement, note: "K2394 kit verbatim + part L（census loop再実行・L1 savings/L2分解/L3規則曲線/L4 CV・決定論的・stdlibのみ・float不使用）"}
  - {path: research/experiments/n11-exc-rule-1035z-20261215/output/excrule-log.json, role: log, note: "EXCRULE_OK checks=15336140 failures=0・L1〜L4全出力・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-exc-rule-1035z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# Non-hindsight exception selection (EXC-RULE)

K2394 次課題 (c) の決着。測定は K2370/K2378/K2381/K2384/
K2387/K2388/K2389/K2390/K2392/K2394 と同一の 229 合成局面
（同一 LCG・568,836 ペア・126,518 未解決・BOTH 34,847/
ONE 62,989/NONE 28,682・tests 1,021,162）。K2394 kit の
parts A〜K を verbatim 再利用し、part L を追加した。
part L は part K と同一の census loop を再実行して集計を
part J/part K に pin する（per-pair soundness 検査の重複
実行は省略・同一 walk の検証は part J 済み・開示）。

## 設計

例外リストの saving s(G) = fold-back cost − dcls cost は
ペア重み付き（both ペア込み）。全候補が全ペアで sound な
ので任意の選択規則・CV 表も sound（CV は費用のみを測り
正しさには触れない）。L4 の fb+override・re-fit+override
パイプラインはともに dcls キー表を定義するので、
test-fold re-fit dcls が per-fold の下界（機械検査）。

## 命題

1. **SAVINGS CENSUS（computed・L1）**: 4 base の
   saving・正グループ数・負和: db 171,358（553・−1,280）/
   dbg 71,757（443・−10）/ dbgw 65,332（435・−10）/
   dbd 42,304（353・−10）。part-K 例外曲線・K50/K90・
   full-override 恒等式を全 base で pin 再現。
2. **FEATURE DECOMPOSITION（computed・L2・db base）**:
   saving の one-way between-SS/total-SS（2,143 グループ・
   exact Fraction）: **d2 exact 0.428 > cnt 0.345
   （census-shape・グループサイズ）> wk 0.245 > bk 0.151
   > nbd 0.060 > g 0.037 > dm2 0.025 > brute 0.007**。
   forward selection は d2 → cnt → dm2 → wk。**g は
   K2392 の residual gap では支配的（32,025）だが saving
   予測では微弱**——「a-priori residual がどこに残るか」を
   予測する特徴と「dcls が fold-back をどこで上回るか」を
   予測する特徴は逆位相。強い層: wk=6（平均 saving
   31,489/33・30/66 正）・nbd=2（12,957/32）・g=3
   （42,501/164）。純ペア特徴では d2 exact が唯一の強予測
   子で、(dm2, d2bucket) cell が実用粒度。
3. **RULE CURVES（computed・L3・db base）**: hindsight
   （553 件・630 エントリ）= 1,487,006（dcls −1,280）。
   同エントリ数の最良非-hindsight 規則 mean(dm2,bk) は
   **1,488,629（dcls +343）**。mean(dm2,bk) の pred>0
   展開（1,725 件 = 1,802 エントリ・2.9 倍）は
   **1,487,048（hindsight +42）** で、a-priori 信号だけ
   で例外価値のほぼ全額に到達（エントリ数を許せば）。
   単独特徴 ranking は wk が最良（at-pos 1,500,881）だが
   dcls 表に届かない。
4. **POSITION-SPLIT CV・fold-back base（computed・L4A）**:
   例外は fold-back base 上では一般化する。mod2: fb base
   1,693,420 → hindsight 1,612,270（fb 損失 212,591 の
   38.2% を回収）→ mean(dm2,bk) **1,615,897（hindsight
   回収の 95.5%）**。mod5: 1,678,024 → 1,589,533 /
   1,591,088（98.2%）。非-hindsight 規則は per-group の
   saving 測定なしに例外価値の 95〜98% を回収する
   （override ペア数は hindsight 43,722 に対し 117,820
   = 2.7 倍）。dbg fb base では効果が混在（mod2 +839
   悪化・mod5 −14,807 改善）。
5. **POSITION-SPLIT CV・re-fit base（computed・L4B・
   最重要的否定結果）**: re-fit 粗表の上では例外は
   **常に悪化**する: mod2 db 1,561,083 → +28,339
   （hindsight）/ +50,360（mean 規則）・dbg 1,549,476 →
   +47,072。mod5 も +18,568/+43,484。base-only の fold
   cost は part-K CV と全 fold で pin 一致。**この
   census での最良 out-of-sample 構成は dbg re-fit 表
   （1,549,476/1,542,444）のまま**で、dcls 粒度の例外
   価値は re-fit 粗表の上には転移しない。
   【→ K2397 で限定: 「常に悪化」は例外個数 K を制御
   しない単一動作点の測定だった。db 族 re-fit には
   中間最小値があり nested K 選択で 1,533,190/1,541,720
   （dbg re-fit base を下回る新最良）。dbg 族は全 K で
   単調し本結論は dbg 族に限って確定。】
6. **FOLD-BACK PENALTY（computed・副次測定）**: db
   fold-back の re-fit に対するペナルティは in-sample
   +126,597・out-of-sample +132,337 で安定（fold-back
   圧縮のコストは過適合でなく構造的）。

## 検証層

- parts A〜K verbatim で全出版 pin 再現（part-K lattice
  14 キー・fold-back・例外曲線・CV・両 oracle）。
- part L pins: route 計数・両 oracle・dcls route_total・
  4 base の fb route_total・total saving・positive groups・
  full-override 恒等式・K50/K90・hindsight 曲線全 12 点
  （全 base）・L4B base-only fold cost（part-K CV と全
  fold）・L4 全変種の per-fold 下界・forward 単調性。
- EXCRULE_OK checks=15,336,140 failures=0・3 回実行
  byte-identical（run log sha256 dc78889e…・JSON
  0a5d1ae5…・stderr 空）・~147 s/run・stdlib のみ・
  float 不使用（L2 は exact Fraction・"num/den" 文字列
  で serialize）・乱数は開示済み固定 seed LCG のみ。

## grade と次課題

- grade: 命題1〜6 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG）。規則・表はすべて census fit
  で普遍定数ではない。CV は同一合成 census 内の位置分割
  での転移測定（実 df-pn 局面への転移は mount 必須）。
- 意義: K2394(c) への完全定量回答。(i) 例外を予測する
  a-priori 特徴は d2 exact・wk・bk で g は逆位相。
  (ii) fold-back base 上では非-hindsight 規則が
  hindsight の 95〜98% を回収（per-group saving 測定が
  選択規則には不要）。(iii) しかし re-fit 粗表の上では
  例外は常に悪化し、最良 out-of-sample は dbg re-fit 表
  のまま——**coordinator は a-priori 表を dbg/db 粒度で
  re-fit して例外を付けない**のがこの census での
  実測最適（K2394 の指針を out-of-sample 側から強化）。
  【→ K2397 で更新: 実測最適は「db 粒度 re-fit +
  nested K 選択による個数制限例外」（同-split 比
  −0.60%）。ただし dbg 粒度では例外なしのまま。】
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。開発中バグ 2 件（誤 PASS なし・いずれも実行時
  即検出: main の集計 print 挿入インデント・OK 行の
  インデント消失で import 時出力。測定・検証層への影響
  なし・修正後に 3 回再実行で byte-identical 確認）。
- 次課題:
  (a) 実 df-pn 探索局面での dbg/db re-fit 表と例外非採用
      の実効確認（mount 必須・K2378(a)〜K2394(a) と統合）。
  (b) 残留 102,802（tight）のランタイム側: 早期放棄規則
      （coordinator 証明書候補選択）の実装検証（mount 必須・
      K2392(c)/K2394(b) と同一課題）。
  (c) L4A の fold-back base はそれ自体が census 圧縮の
      痕跡なので、実運用では re-fit base が唯一の比較対象
      （本測定で L4B が主・L4A は参考）。
  (d) K2390(b) closed 過走査の構造（低優先・持ち越し）。
      【→ K2398 で決着: interleave-k walk 掃引・closed 過走査
      の phase-1 depth 分解・ext5 メニュー（flip 0 件で
      ext4 不変）・walk-family floor 1,122,179 を定量測定】
