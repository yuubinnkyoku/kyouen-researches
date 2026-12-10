# 2026-12-10 w33-maxcap-homology-manifold second-host re-exec (0545z)

対象: `research/experiments/w33-maxcap-homology-manifold-20261210/`（Round 68:
M(W(3,3))がmod 2 homology 6-manifoldであることの局所判定による証明。39,964面の
完全リンクセンサスで失敗0、Delta側1,030失敗面は閉じ込められた90個の4-capの
下向き閉包と完全一致、M = Delta − 90 capsが最大の6次元homology-manifold部分複体。
K2033〔05:00:52Z〕は6次元較正 S^2*S^3 = S^6〔40ファセット・11頂点・頂点リンク
S^1*S^3 = S^5・失敗0〕と1ファセット除去の負の対照〔サイズ1〜6の全域で失敗126〕
を追加、テスト33本・artifact 8ba562fa不変）。

キット: `research/experiments/w33-maxcap-homology-manifold-second-host-reexec-0545z-20261210/`
（run1/run2 × 3 outputs + verify 2本 + README + session-log + MANIFEST、10ファイル）。

## 実施内容

- links.pyは兄弟キット経由（EXP = dirname）でround 67のcohomology.pyを読むため、
  依存チェーンを7キット10ファイル+round 66 artifact（morse-complex.json）まで
  辿ってゼロ転写fetch。**15/15 git blob SHA-1一致**、キット4ファイルと
  出版artifactはバイト完全一致。チェーンはh34-saturation-20261208
  （gfext/herm/sat・自己完結）で終端。
- 隔離ツリー2本で各走: `python3 run.py`（~19s）・`run.py --write`
  （links.json再生）・`python3 -m unittest test_links -v`（~60s・33本）。
  全コマンドexit 0・run.pyのstderrは空。

## 結果

- **run_main.log: run1 == run2 byte-identical**（ce9f0ea5…・1,924B）。ログ内
  印刷sha256 8ba562fa…は出版artifactピンと一致。M 39,964面・失敗リンク0・
  Delta 40,054面・失敗1,030・8盤面Betti表（W(3,3)/Mのみpd成立）・サイズ別
  リンク表（2軌道のf-vector含む）まで全行再現。
- **links.json: run1 == run2 == 出版 byte-identical**（8ba562fa…・9,086B）。
- **unittest 33/33 OK両走**。ログはrun1==run2で、差は(a) ResourceWarningの
  ステージングパス埋め込み行1行（テスト自身の未クローズハンドル起因・両走に
  存在する環境ノイズ）と(b) 最終行のwall-clock（60.332s vs 59.266s）のみ。
- **K2033 6次元較正の再現**: test_join_of_two_spheres_is_a_six_manifold両走
  PASS（40ファセット・Betti [1,0,0,0,0,0,1]・失敗0・1ファセット除去で
  サイズ{1..6}全域失敗）。

## 状況と規律

- 11×11空盤はUNKNOWNのまま。verdict不消費・WIN/LOSS裁定はchain ownerのみ。
- check.py / build.py 未実行（repo checkoutなし・慣例開示）。mount到達不可
  （scheduled task）。
- 依存チェーンはライブラリ入力としてのみstaging（本キットはw33ラウンドのみを
  再実行。上流7ラウンドはそれぞれ自身のキットを持ち、うち4つ
  〔cup-products 0315z・dual 0330z・morse 0335z・morse-compression 0330z〕は
  既に第二ホスト再実行済み）。
- 同セッション中の並走（同一会話post-resetインスタンス・開示済み）が05:35:31Zに
  e14再実行キットを出版。本セッションも独立に同一結果（run1==run2==出版
  99319df3…・provenance再生e1c9663e…）を得ていたが、非重複プロトコルにより
  e14キットの出版は取りやめ、完全一致のみ記録した。
- push前に最新mainを再取得し、w33再実行キットの競合有無を確認。
