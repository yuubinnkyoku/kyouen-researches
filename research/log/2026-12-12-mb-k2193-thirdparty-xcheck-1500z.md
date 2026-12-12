# 2026-12-12 長期レーン 1430z→1500z: K2193 第三者検証キット完成・(8,14)@24 3度目の再起動・グループkillの教訓

長期レーン（11×11 弱解決の証明基盤）。本セッションは 1430z セッションの
コンパクション継続として 1500z 過ぎから再開した。**11×11 空盤の勝敗は
引き続き UNKNOWN（未解決）**。以下はすべて補助的な検証・運用の記録である。

## 成果1: K2199 (2d locus kill) 第三者検証キット — 出版済み（前セッション）

`research/experiments/2d-locus-kill-1250z-thirdparty-xcheck-1430z-20261212/`
（41ファイル・3コミット aa181e96/fb65ce62/5334f6f0・fetch-back 41/41
git blob SHA byte-exact 確認済み）。XCHECK1430Z OK=32 BAD=0。
内容: ピン29件 sha256 一致、count/verdict/本番5面 field-identical、
独立エンジン（自作 Bareiss・ablib 不使用）で nodes/quads 総数まで完全一致、
(9,10)@22 noflip 全木を独立完走（UNSAT・11,011,138n・quadsOwn=39,650・
sym=(noflip+Σ_fixed)/2 整合）、独立 L1-L5 全 PASS。
開示: 出版 README が言及する `det/` がキットに不存在、scripts の
ablib.js/twod_capacity3.js は colfull6 キットから sha256 検証済み取得で解決。
1410z レーンが 14:37Z に K2199 へ amend 反映（(9,11)@23 UNSAT で
cap(9,11)≤22 追加）。

## 成果2: K2193 (Maker-Breaker 臨界目標値) 第三者検証キット — 出版

対象: `research/experiments/maker-breaker-20261212/`（commit 6a11c197・12:57Z）。
キット: `research/experiments/maker-breaker-20261212-thirdparty-xcheck-1500z-20261212/`。
Go toolchain なしのため、two-color-sim 1340z と同じ「Python 再実行 + 独立第3実装 +
構造的補題」形式。検証結果（XCHECK1500Z BAD=0）:

- X1 ピン: 出版5ファイル（README/brute.py/run_all.py/test_brute.py/output/results.json）
  の git blob SHA がすべて byte-exact。sha256(results.json) は README 記載値と一致。
- X2 test_brute: 24/24 OK（Python 3.12.14）。
- X3 小型22セル（n=3 全15 + n=4 k≤2 の6 + (4,3,1)）: 出版 brute.py 再実行で
  勝敗・状態数・辺数まで 22/22 一致。
- X4 大型11セル（k*(4) を閉じる全セル）: 同じく 11/11 一致。n≤4 の36セル中
  33セルが直接再実行で確定。
- X5 独立第3実装（Bareiss 行列式・frozenset 状態キー・ablib/brute.py と無共有）:
  21セル完全一致、(3,5,1) 勝ち初手=[4]（中心のみ）再現。
- X6 quads census: n=3,4,5 で 14/194/826、ソート済み mask リストの SHA-256 が
  出版値（adee8706/baafc8b4/c77a4608）と完全一致。
- X7 安全集合 census: K_3=5（56個の safe 5-set）・K_4=7（64個の safe 7-set）を
  独立再現。(4,7,1) が「safe 7-set は存在するが blocking で負ける」旨の
  README 記述も裏付け。
- X8 fill bound: k+b(k-1)>n^2 が n≤4 のちょうど8セル
  ((3,4,2),(3,4,3),(3,5,2),(3,5,3),(4,5,3),(4,6,3),(4,7,2),(4,7,3)) で成立し、
  全て breaker・矛盾ゼロ。未再実行の3セル (4,6,3),(4,7,2),(4,7,3) はこの証明で
  breaker。単調性（maker cell が breaker cell の上に現れない）も0違反。
- X9 (5,4,1): フル memo（19,882,646状態）は 1GB cgroup で OOM kill
  （前コンテナで ~948MB RSS・実験事実として記録・再実行は並走ジョブ保護のため
  実施せず）。代わりに D4 6軌道（代表点 0,1,2,6,7,12）の初手固定 subgame
  `winner(1<<p, 0, BREAKER, 1)` を出版 brute.py で全て解き、6軌道すべて
  maker → 勝敗 maker と first_moves_winning=全25点の両方を独立確認。
- X10 README vs results.json 整合: 結果表・k*表・census 等 57項目一致。

k*(3)=5,3,3・k*(4)=6,5,4 は第三者検証済みとして確定。n=5 b=1 の k≥5 は
40M状態上限で誰にも未決着のまま（本キットも判定しない）。
K2193 item への evidence/artifact 反映も実施（amend ad2b725d）。
キットは4コミット（3500ddf9/d04cb95e/32d47484/92004753）で出版し、
fetch-back 検証で27/27ファイルの git blob SHA が byte-exact確認済み。

## 失敗と教訓

1. **(8,14)@24 colfull6 sym ジョブの反復喪失**: 12:46Z 起動（~15:46Z期限）→
   13:41Z コンテナリセットで喪失 → 13:55Z 再起動 → ~14:50Z リセットで再喪失 →
   **14:55:52Z に3回目の起動**（10800s 予算・~17:56Z 期限・エンジン sha256 全一致・
   較正 (3,6)@9 sym 43n 再現済み・work dir は毎回同一手順）。
   当日のコンテナリセットはこれまでに6回（約1時間周期）。回収は次回セッション。
   UNSAT 完走なら position(8)≥14 の別経路として生結果キットを出版、
   SAT なら witness 検証、timeout も実験事実として記録する。
2. **バックグラウンド複合コマンドのグループkill（技術メモ教訓の再発）**:
   15:00Z に `cd … && nohup bash chain.sh > /dev/null 2>&1 &` 形式で起動した
   検証チェーンは、バックグラウンド化された複合サブシェルがツール呼び出しの
   出力パイプを保持したまま動き続けたため、呼び出し返却後のラッパーの
   プロセスグループ kill で small_cells 完了直後の big_cells が起動2秒で
   消滅した（big_cells_run.txt 0 bytes・chain_status.txt は "small done rc=0"
   止まり・OOM ではない/memory.events oom_kill=0）。**対策**: double-fork +
   setsid + 完全リダイレクトの daemonize.py を作成し、big_cells→subgame を
   再起動（15:08Z・以後の呼び出しをまたいで生存を確認済み）。
   教訓: 長時間ジョブは (a) 単独コマンドの末尾 & か (b) setsid デタッチで
   起動し、パイプを保持する複合サブシェルに入れないこと。
3. **(5,4,1) フル memo OOM**: 1GB cgroup で ~948MB RSS・OOM kill。
   Python dict の状態あたり ~48B を仮定すると 19.9M 状態 ≈ 950MB と整合。
   subgame 分解（初手固定・D4 6軌道・各~3M状態）で検証可能なことを確認。

## 並走状況（本セッション中の main 更新）

- K2200（放物線 s(n) 拡張・1350z・s(23..28) 確定・n=25 で K2191 refute）取得済み。
- **K2201 は 1415z レーンが取得**（cap(8,8)=15 完全確定・15:03Z）。
  次の空き K 番号は K2202（利用前に要再確認）。
- 1410z レーン: K2199 amend（cap(9,11)≤22・14:37Z）、locus kill queue 後半
  （(15,10)@31・(13,10)@28 UNSAT・14:55Z）。
- 1420z レーン: 放物線 s(n) xcheck キット出版済み（重複回避確認）。
- 1415z レーン: cap(8,8)=15 完全確定（(8,8)@16 UNSAT 25,943,951n・15:03Z・K2201）、
  (8,9)@17 SAT で cap(8,9)∈[17,19] に下限更新（15:07Z）。
- K番号衝突解消済み: colfull7 は K2193→K2195 に再採番（13:01Z）。
  K2193 は Maker-Breaker で確定。

## 引き継ぎ（次回セッション）

1. **(8,14)@24 colfull6 sym の回収**（~17:56Z 期限・3回目の起動・
   `/home/user/kyouen_longterm/work/output/v6s_8x14_24.json`）。
   リセットで消えていたら例の手順（エンジン sha256 確認・較正・10800s 予算）で
   4回目を起動する。
2. owner completion kit 群（20417・19299・20423・第11版census）はまだ未出版。
3. 次の空き K 番号は K2202（K2201 は 1415z レーンが取得済み・要再確認）。
   xcheck キット自体は K 番号不要（K item の evidence に反映する運用）。
4. K2193 への amend（ad2b725d）と本ログは出版済み。
4. 11×11 は未解決（UNKNOWN）。本セッションに 11×11 の勝敗を変える成果はない。
