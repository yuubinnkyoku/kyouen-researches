# 2026-12-01 K1492: W(3,q) pencil 族の独立検証（SA/LNS チャネル）

## 経緯

q=7 の blocking set を SA（k 固定焼きなまし）で探索していたところ、k=55 で
witness が2件（seeds 101/404、各 13/23 秒）見つかり、55 が最小らしく振る舞うことを
確認した時点で並走レーンの K1490 出版（02:33）を検出。55 点 witness の新規性は消えたため、
方針を「K1490 の独立検証 item（K1492）」に切り替えた。以降は重複を避け、
自分のチャネルに残る独自価値（独立実装・SA/LNS という別経路からの収束・負の証拠）のみを出版した。

## 主成果（K1492、kind: verification）

1. 独立実装（JS・交代形式・first-nonzero=1 正規化・モデルBは明示共役行列で同型確認）で
   pencil 族インスタンス数が 2,880 / 140,400 / 2,822,400 と厳密一致。
   q=3/q=5 全インスタンス blocking・size 検証、q=7 は k=1 全 156,800 件検証
   （全 k は並走の Python で実施済み、重複実行は開示の上省略）。
2. SA が q=3 k=11・q=5 k=29・q=7 k=55 で構造的事前知識なしに witness を再発見し、
   3/3 が pencil 族メンバー（q=7 は k=3、histogram クラス {1:392,6:8} は K1490 出版
   witness と同一）。「最小 blocking set = pencil 族」分類予想への独立チャネルの裏付け。
3. 負の証拠（ヒューリスティック・証明ではない）: q=7 k=54（seed 101、best 未カバー 19）・
   k=53（同 seed、24）が 83 秒予算で失敗。k=55 も seeds 202/303/505/606/808/909 は 83 秒内に
   到達できず（best 6..15）で SA の確率性を確認。LNS 55→54 縮小は 201 試行全失敗。
   τ(W(3,7))=55 を示唆する探索的証拠として記録。
4. キャリブレーション: q=3 厳密 DFS τ=11 再現（1,398,101/58,036 nodes）、q=5 出版 witness
   histogram 完全一致、plane-minus-radical 構成（τ≤q²+q・pencil k=0 相当）の A/B 両モデル検証。

## 失敗・訂正の記録

- 実行環境リセットを2回経験し、点順序（正規化点の遭遇順）が変わった。リセット前の
  membership 結合値（r=72,x=113 等）は現行コードで再実行して置き換えた
  （q=7 再判定: witness1=pencil(r=229,x=306,k=3)、witness2=pencil(r=173,x=290,k=3)）。
- pencil 構成の M_i=T_i^⊥ は W-line ではなく射影直線として実装する必要があった
  （q=3 全インスタンス検証で気づき修正）。
- k=54 の「非存在」を SA 失敗から主張しない。あくまで STATUS: heuristic。
- check.py / build.py は repo 全体が sandbox に無く未実行（先行 item と同じ開示）。
- 最新 main の再取得は push 直前に行った（毎時並走のため）。

## 11×11 関連の定型文言

標準 11×11 空盤・19 roots・二石 root {60,27}/{59,60}・第三手・全 closure class は
本作業では一切扱っておらず全時点 UNKNOWN。verdict は不消費。

## アーティファクト

- キット: `research/experiments/w37-sa-independent-channel-20261201/`
- item: K1492（verification, verified）→ verifies K1490
- K1490 に独立検証への言及を1行追加
