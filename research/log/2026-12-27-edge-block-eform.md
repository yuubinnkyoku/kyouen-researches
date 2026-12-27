# 2026-12-27 edge-block-eform (1021z fast lane)

## 発見経緯
1. K3513 (5) の「band端 zstar-1 は1-5点でのみ失敗」data-only を完全法則化するのが本セッションの目標。
   K3523セッション⑥から持ち越した「E3b mixed版」証明ルート。
2. body (s-m,m) の行 z0-1=s-2m-1 の遠方2を調べるとブロック [q(s), 2s-2m-1] (連続奇数・両端ぴったり)。
3. mixed族 X の同じ行を body と全点比較すると、**遠方2ブロックのsuffix欠落以外は完全一致**。
   欠落点の値は s%2 (遠方背景値)。これが EDGE-BLOCK LAW。
4. E_X (ブロック終点) の探索: 3トークン (a,b,m) で E=a+2b+(a%2)-1 を発見 (m非依存!)。
   m非依存性からhead (X\{1個のmin}) に一般化を試み、**E_X = q(s-m+m2)** (m2=2番目に小さい
   トークン・重複込み・q(k)=k以下最大奇数) が s<=22 全848 mixed族中846族で成立。
5. 反例2族: (4,3^4)@s16, (4,3^6)@s22 → s<=26 scanで (6,5^4)@s26 も。3族とも (w+1, w^k) 型。
   予測「w奇・k偶なら E=q(s+2)」を s<=46 で検証: (4,3^8), (6,5^6), (8,7^4), (10,9^4) 全部的中、
   対照群 ((4,3^5), (4,3^9), (6,5^5), (5,4^4), (5,4^6), (7,6^4), (9,8^4)) は基底律どおり。
   例外線 predicate: X=(w+1,w^k), w奇, k偶 (k>=4; k=2はZ0-form)。
6. 境界確認: 行 z0-2 はすでに乱雑 (窓付近に散在 0vs1 逸脱)。z0-1 がband直下で唯一きれいな行。
7. 局所化補題 (手): 行 z0-1 の mex の A子は (i) min-m子=自分のband端そのもの (ZSTAR-2M(s-1)条件付きで
   body値)、(ii) min-(m-1)子=自分のband端の2行下、(iii) C子=行 z0-2。m=2では (ii)=has-1族の行 t-4
   (K3523/K3529の行t-3のさらに下) → 証明GAPはちょうど {has-1行t-4, 行z0-2} の2つに特定された。

## 教訓・バグ
- 最初の検証器は tail を偶数点まで含めて検査して偽失敗 (tailは奇数点のみ)。
- 逸脱値は s%2 であって (s+1)%2 ではない (前セッションメモの誤記を訂正)。
- z0-1<0 の2トークン等値対 (m,m) はband端行が存在しない (対象外)。
- s=46 スポットでメモリOOM → 子プロセス分離 + --max-old-space-size=3000 で解決。
- TAMPER T5 (Z0へのmixed律誤適用) はbatteryのクラス分岐を素通りして検知0になっていたのを
  専用分岐に修正 (fail-closedの検知力は tamper側の実装バグで落ちる)。

## レーン調整観察 (所有者への情報・判断は所有者)
- K3529 が2ファイル存在 (K3529-window-ladder-bandm1 / K3529-fixed-axis-selfadjoint-...、
  w37 round29 10:09Z と fast lane 10:15Z の並走衝突)。K3530/K3531 も w37側
  (restricted-s0-trades / drat-a20) と fast lane側 (window W5 / F4, ファイルは
  index遅延のためか filename検索では未確認) で重複の可能性。本項目は K3532 を使用
  (push直前に list_commits 走査で空きを再確認済み)。
- K3529 (window-ladder) の OPEN 一覧の「1-free band (K3513)」が本項目で部分的に埋まった
  (band端行 z0-1 の完全明示形; band内行は K3513 ZSTAR-2M のまま)。

## 慣例
11×11空盤 UNKNOWN 不変・verdicts不消費・全行adoption-pending scratch・WIN/LOSS adjudicationは
chain owner専権・check.py/build.py未実行。

## 次課題 (次回の高速レーン)
1. has-1族の行 t-4 の構造 (m=2証明ルート GAP-1)。K3523 Theorem J の1段深い版があるか。
2. 行 z0-2 の定量法則化 (GAP-2)。
3. 全等族のband端行データの法則化。
4. m=2 スライスの EDGE-BLOCK LAW 手証明 (局所化補題 + GAP-1/2 が埋まれば閉じる)。
5. E_X の例外線の機構解説 (なぜ (w+1,w^k) w奇k偶 だけブロックが2延びるか)。
