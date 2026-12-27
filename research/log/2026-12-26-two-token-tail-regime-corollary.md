# 2026-12-26: 2トークンtail則のレジーム補題からの系とスライス報告の訂正（K3487）

## 開始時の確認

- 対象リポジトリ: yuubinnkyoku/kyouen-researches。最新mainをlist_commitsで確認。
  並走3レーンを確認: n11-23766 battery（1845z・ck6まで）、pellband-daware（1850Z・j31-46）、
  fastlane（2100z・K3485/K3486でclaim CLOSED）。本セッションは直前fastlaneの次の
  時間枠であり、対象が並走レーンと直交するかを確認してから着手した。
- AGENTS.md、research/knowledge/SCHEMA.md、K3486 item/report/log/claim、K3485 report、
  K0832（全t定理・単一トークン閉形式・height-only collapse・全1族）、K1101、K1152を確認。
- lightweight実行環境（ネイティブPython/Node不可）。重いバッテリー計算は不可のため、
  fastlane系の構造仕事が本セッションの最適と判断した。

## 発見

K3486のreport「限界」・log「次の課題」は「tailの2則
（開始 R>=x+z+y+1・値 (x+y) mod 2）の一般証明は未解決」と記録していた。
しかしK0832の全t定理レジーム補題（構成要素5、2026-11-16証明済み）は
任意の残余ゲームで R >= L-1 ⟹ H = (L-n) mod 2（L=ΣX+|X|+z、n=|X|+z）を与え、
|X|=2とすれば L-1 = x+y+z+1、L-n = x+y であって、観測されていたtail 2則は
そのまま系になる。K0832のheight-only collapse節も既に
「残容量窓 z+2 <= R <= S+|X|+z-2（2トークンで幅 S-1）」を記録していた。
つまり「未解決」記録は誤りで、証明は1か月以上前から存在していた。

## 実施内容

1. 系の導出をreport.mdに定式化（レジーム補題の特化+自己完結な再導出スケッチ）。
2. 独立監査をサンドボックスTSランタイムでチャンク実行:
   - A1 正準化直接再帰 vs tail則: 24,800点（z∈[0,24]・y∈[1,8]・x∈[y,y+30]）不一致0
   - A1-deep: 2,718点（6組の(z,y)でx∈[y,y+150]）不一致0
   - A2 順序保持+入れ替え開始: 4,992点 不一致0
   - A3 出版閉形式（f132/f123/cand3、verify_z13_y3.jsから逐語転写）のtail領域:
     8,147点 不一致0
   - A5 単一トークンtail（R>=v+zでv mod 2）: 7,516点 不一致0
   - A5b 空状態: 3,904点 全0
   - A7 全1族tail（R>=2k+z-1）: 3,771点 不一致0
   - A6 決定性二重実行: 同一結果
   - A4 pre-tail線 R=x+y+z の鋭さセンサス: 4,368点中2,520点（58%）がparityから
     逸脱、値2が168点。最小witness (2,1,0,3) H=2。閾値L-1が実質的であることを示す。
   定理照合合計 55,848点・不一致0。
3. 検証器を verify_tail_corollary.js として単一ファイル化（ネイティブnodeでの
   一括再実行用・決定的）。
4. K3487 item・report・log・claimを作成しmainへ直接反映（branch/PRなし）。

## 反映時に観測した並走コミット

反映直前のlist_commitsで、fastlaneレーンが21:27:08Z（commit facbf2e）に
K3485/K3486を正典K1025/K1026（2026-11-19先行公開）のsuperseded重複として
是正したことを確認した（K3485/K3486 itemはstatus: superseded、relationsに
正典へのrelatedを追記）。よってK3487のrelationsはK3485/K3486ではなく
正典K1025/K1026へのrelatedとし、「未解決」記述の出所は重複記録側であると
明記した。正典K1025/K1026のevidenceは既に「K0832から一般tailも従う」と
述べており、本項はその暗黙の依存を明示化するものだと位置づけを更新した。
競合・取得失敗はなく、verify_tail_corollary.js（6bd22fe）と本コミットで反映完了。

## セッション品質記録

A5の初回は published makeSingle パターン（v<=1でo[0]=true）をv=0まで適用し
223件の偽不一致を出した。空状態にトークン手は存在しない。出版済み
verify_z13_y3.js はv>=2のみ照会しており出版結果への影響はないが、
同パターンを再利用する将来の検証器への注意としてreport・audit.jsonに記録した。
修正後はv∈[1,55]で0不一致、空状態は別検査で全0。

## 意義と波及

- K3485/K3486が残課題としていた「tail 2則の一般証明」は既に存在し、閉じた。
- 今後の境界スライス証明（z=14,y=2 / z=12,y=4 など）はtail部をK3487経由で
  K0832に引用でき、per-slice tail監査は任意の転写確認に格下げされる。
  スライスごとの署名帯表は窓 R∈[z+2, x+y+z]（幅x+y-1）だけを処理すればよい。
- 11×11空盤はUNKNOWN不変・verdicts不消費・adoption-pending。

## 次の課題

- z=14,y=2（B=K1018・C=1⊕K1025）と z=12,y=4（B=K1021・C=1⊕K1015）は両子証明済みで
  着手可能。tail部は本項を引用する形式で証明を軽量化できる。
- 窓内の一般分類（K0832の3族予想）は引き続き未解決。
- ネイティブnodeによる verify_tail_corollary.js 一括再実行（統合レーン）。
