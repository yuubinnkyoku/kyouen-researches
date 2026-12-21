---
id: K2397
title: "K2396 follow-up EXC-KCURVE: 例外個数K掃引CV——L4B「re-fit上例外は常に悪化」は単一動作点（全正savingオーバーライド）の読みすぎで、db族re-fitにはout-of-sample中間最小値（mod5 argmin K=64: 1,533,160）があり、train側だけのnested K選択（inner CV modulus 2m・空fold除外）は1,533,190（mod5）/1,541,720（mod2）で両splitとも最良同-split表dbg re-fit（1,542,444/1,549,476）を下回る新最良deployable表族——dbg族re-fitは全Kで単調（nested +295/+94）でL4B結論はdbgに限定して確定"
kind: computation
status: computed
topics: [n11, pruning, certificates, measurement, coordinator, cross-validation]
aliases: [EXC-KCURVE, K-SWEEP, NESTED-K-SELECTION]
relations:
  - {type: extends, target: K2396, note: "L4B単一動作点測定を例外個数Kの全域に拡張。db族re-fitでは中間最小値で反証・dbg族re-fitでは全Kで単調を確認"}
  - {type: depends_on, target: K2396, note: "kit（exc_rule.py）のparts A〜Lをverbatim再利用（全pin再現含む）・part MのK=0とhindsightを同一runのL4 fold costsにpin"}
artifacts:
  - {path: research/experiments/n11-exc-kcurve-1115z-20261215/scripts/exc_rule.py, role: measurement, note: "K2396 kit verbatim + part M（census loop再実行・M1 K掃引/M2 nested K選択/M3 pin・決定論的・stdlibのみ・float不使用）"}
  - {path: research/experiments/n11-exc-kcurve-1115z-20261215/output/exckcurve-log.json, role: log, note: "EXCRULE_OK checks=15336140（A〜L・K2396 kitと同一）+ EXCKCURVE_OK checks=15428169 failures=0・M1〜M3全出力・3回byte-identical（run log sha256 bea10a58…・JSON 1,079,615B sha256 fa4fc5c6…）・stderr空"}
  - {path: research/experiments/n11-exc-kcurve-1115z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# Exception-count K-sweep and train-side K selection (EXC-KCURVE)

K2396 L4B の「re-fit base 上では例外は常に悪化」は、
例外を「train正savingグループ全件オーバーライド」の
1動作点で測定したものだった。本 item は例外個数 K を
0〜全件まで掃引し、K を train 側だけの nested CV で
選ぶ規則まで含めて deployability を確定する。測定は
K2370〜K2396 と同一の 229 合成局面（568,836 ペア・
126,518 未解決）。K2396 kit の parts A〜L を verbatim
再利用し、part M を追加した。part M は part L と同一の
census loop を再実行して集計を part J/part L に pin
する（per-pair soundness 検査の重複は省略・開示）。

## 設計

各 CV fold で train dcls グループを train saving 降順
（tie は repr）に並べ、上位 K 件だけ dcls 決定へ
オーバーライドする。K=0 は base 表・K≥グループ数は
全件オーバーライド。任意の部分オーバーライドも全ペア
で sound なので、任意の K の CV 表も sound（CV は費用
のみを測る）。K=0 と正savingのみオーバーライド
（hindsight）は同一 run の part-L L4 fold costs に
pin。全 grid 点が per-fold test re-fit 下界以上である
ことを機械検査（dev で全 8 設定×全 K で違反なしを
事前確認済み）。

## 命題

1. **K-SWEEP CURVES（computed・M1）**: re-fit db 曲線は
   両 split で中間最小値を持つ: mod5 base 1,556,224 →
   argmin K=64 で **1,533,160**（−23,064）・mod2 base
   1,561,083 → argmin K=32 で **1,539,249**（−21,834）。
   re-fit dbg 曲線は両 split で K=0 から単調増加。fb
   base は db/dbg とも中間最小値（mod5 fb/db base
   1,678,024 → 1,570,588 @K=256）。
2. **NESTED TRAIN-SIDE K（computed・M2・新最良deployable
   表）**: K の選択自体も train だけで行う nested 規則
   （inner CV は modulus 2m・空 fold 除外。同一 modulus
   だと mod2 で inner fold が空train/空test になり
   K 不変で退化——プロトコル artifact と特定済み）は:
   **mod5 refit/db 1,533,190**（K=[64,32,32,64,32]・
   base 比 −23,034）で、最良既知同-split表 dbg re-fit
   base 1,542,444 を **−9,254（−0.60%）** 下回る。
   mod2 も 1,541,720（base 比 −19,363・dbg re-fit base
   1,549,476 比 −7,756）。両 split で一致し、
   **db re-fit + 個数制限例外がこの census の新最良
   deployable 表族**。fb base は nested でも大幅改善
   （mod5 fb/db 1,580,281・base 比 −97,743）するが
   re-fit base 未満。
3. **DBG 族では L4B 結論が全 K で確定（computed）**:
   re-fit dbg は global 曲線が K=0 から単調で、nested
   は K=0/微小 K を選んで悪化（mod2 +94・mod5 +295）。
   per-fold oracle は微小な谷（mod5 1,541,991・base 比
   −453）を持つが train 側選択では捕捉不能。K2396 L4B
   の「常に悪化」は dbg 族には全動作点で正しい。
4. **PINS（computed・M3）**: M census の route counts・
   tight oracle・eb oracle は part J/part L に一致。
   全 8 設定で K=0 が L4 base に・hindsight が L4
   hindsight に一致（同一 run 内 cross-part pin）。
   全 grid 点 ≥ per-fold test re-fit 下界。

## 意味

coordinator の実測最適方針は K2396 の「dbg/db 粒度
re-fit + 例外なし」から「**db 粒度 re-fit + nested K
選択による個数制限例外**」に更新される（同-split 比
−0.60%）。ただし全測定は合成 census 上の証明会計で
あり、11×11 空盤の勝敗は UNKNOWN のまま。

## 次課題

(a) db re-fit + nested K 表の実証機への実装・実測
（mount 必要）。(b) nested K の更なる改善: inner CV の
評価対象に fix64/fix128 や K の per-route 選択を含める
（純計算・mount 不要だが限界利益）。(c) fb base の
nested 改善幅（−97,743）と re-fit base 差（約 +47,000）
の逆転条件の解析（低優先）。
