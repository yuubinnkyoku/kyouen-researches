# log: oddq-t1c-proof-1130z（2026-12-24 1130z fastlane セッション）

前セッション（1100z + addendum 2）からの続き。1100z キットの欠落依存
probe_t3proof.py の vendoring は前回完了済み。本セッションは
T1c の全称証明閉鎖が主結果。

## 実行記録（発見順）

1. **前回バックグラウンドジョブの喪失確認と再実行**: 環境リセットで
   q=23 再現ジョブが消滅していた（log 空・json なし）。CLI 引数を
   修正（verify_* は位置引数）して再実行。anchor q23 と disc q=5..23
   が共に完了。
2. **並走状況確認**: 1300z レーンが K3182 ZPCI-UNIF（secant/tangent
   ラベル積の統一閉形式・終結式証明）を出版済み。K3182 には
   UNIF-HALFBIT tangent C=0 の proved 昇格ルート（z̃(u0)=±A/γ_{c₀}、
   錨規約の符号合わせが残作業）が明記されており、本レーンとの
   重複なし。K3183 を本セッションの新規番号として使用。
3. **K3181/K3174/K3177/K3182 の本文取得・精読**。T1c 証明に必要な
   全原料（PN-eps・NEG-class・NEG-row・NEG-pair・MU・d-odd・h二分法）
   が全て published proved であることを確認。
4. **T1c の完全証明を書き下ろし**（§3）。核は:
   外隙類 e で χ(t_a−t_P(e)) を固定し、ρa 側の類 e+h で
   χ(Δ) = −χ(−1)(−1)^h = +1（割線）、相手類 d−(e+h) で
   χ(Δ) = −χ(−1)(−1)^{d−h} = −1（外隙、d 奇で場合分け消滅）。
   8ステップ・全原料 proved 引用付き。C3 の実装定義（sec 型では
   c_P = 割線類そのもの、skip 条件 P=τ_{ρa} ⟺ sP=τ_a）と主張が
   完全一致することを verifier コードで確認。
5. **定数一致の厳密化**: τ_K = g2^h から τ_K² = g2^{q+1} = η、
   δ = Dg2/τ_K より K3174 の γ_q = −2/(ηδ²) = −2/Dg2² = 模型の
   κ_q が「推測なし」で閉じることを確認。t 規約の橋（t(c)=−t_P(c)）
   は 0830z 確立・出版記録 byte-exact。
6. **verify_disc_exact.py の docstring を正直な依存関係に修正**:
   「別証明として proved」ではなく「K3174 PN の模型規約読み +
   独立値レベル全軌道検査 + T0 行不変量」に。チャート直接展開による
   PN 別証明は route note（未完）として分離。全軌道で q=5..23
   再実行 ALL PASS（3276 検査 0 失敗）。
7. **出版**: キット oddq-t1c-proof-1130z-20261224（notes/README/
   MANIFEST 2種/scripts/outputs 2種）、K3183 新規、K3181 更新
   （status 訂正・K3183 relation・1130z artifacts）、K3174 更新
   （K3183 relation・verifier-addendum）、claims 1件、本 log。

## 判断の記録

- **T1c を K3181 内で処理せず K3183 に分冊した**: T1c は
  RHO-TRANSFER・EPS-XOR・sec型閉包から独立に参照される命題で、
  「後から独立して参照したい知識単位」（AGENTS.md）。K3181 側は
  derived_from K3183 の relation で接続。
- **1100z 一次資料（README/claims）の「not proved」記述は書き換えず**:
  AGENTS.md の「experiment/log/archive は当時の一次資料」原則に従い、
  訂正は K3181/K3174 と本キット notes §5 に置いた。1100z README には
  addendum 3 として 1行ポインタを追記のみ。
- **PN 別証明（直接展開）の主張を取り下げ**: 完全な書き下ろしまで
  至っていないため「別証明」とは呼ばず route note に格下げ。
  T0 + 展開 + 指数一致の最短ルートは次回リード。

## 残課題（次回候補、情報価値順）

1. λ(a)（T3 rank-1 行因子）の明示式。P2 データ採取済み
   （λ(a)∈{±1}、λ(a)λ(ρa)=chN は rank-1+T3-UW の帰結と確認済み）。
   q=7,11,13 で ck1(χ(κ₁))・chN·(−1)^flip では予測不能。
   T3(a,P₀) = 行チャート値 v̂_a(c_{sP₀})·v̂_a(ext_{sP₀}) と
   RHO-TRANSFER 符号の組合せが最有力。q=17,19 parallel 行込み。
2. チャート直接展開による PN 別証明の完成（T0 ルート）。
3. T1c の twin 行拡張（原料は非スプレッド線に一様、検証が先決）。
4. UNIF-HALFBIT tangent C=0 の proved 昇格（K3182 の錨規約符号合わせ。
   1300z レーンが主担当か要調整）。
5. ANCHOR-SWAP の証明（parallel 変種の出現条件、χ(κ₁κ₂)=−1）。

## 教訓

- K3174 の見落とし（1100z が「disc law 未証明」と残課題化）が
  発覚した経緯: ディスク法則を「発見」した後に list_commits ベースで
  knowledge items を検索して既存の PN に気づいた。
  **新規主張の前に items を必ず検索**。generated/index.md は
  統合時しか更新されない。
- verify_* 系スクリプトの CLI は位置引数（--json のみオプション）。
  マニュアルを書く前に main() を読む。
- 環境リセットで nohup ジョブは消える。長い計算は再起動を前提に
  冪等なスクリプトにする。
