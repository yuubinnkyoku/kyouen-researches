# 2026-12-16 three-row-q4-m46plus セッション log（0615z fast lane）

## セッション

- 0615z fast lane（2026-12-16・毎時実行・高速レーン）。
- 開始時点の最新 main 確認: AGENTS.md・research/knowledge/README.md（生成索引）・
  K1183（title=P(24..45)+P(50)・不確定幅 46..49・51..68・追記19）・実験一覧。
- 並走状況の確認: m=46 は 0055z 継続が claim 済み（f07db183・02:32:44Z）だが
  **3時間42分沈黙・出版なし**。m=47（17483c42・02:59:50Z）も 3時間14分沈黙・
  m=48/m=49（0358z・2d3c2a1e/843d615b・04:01/04:04Z）も 2時間超沈黙。
  m=51 は 0521z が claim 済み（b3a1e2f9・05:25:37Z・活性）・m=52 は 0455z cont. が
  claim 済み（a6a7f26f・05:51:46Z・活性）。
- 判断: 同一レーンの claim→出版実績はすべて 1時間未満（m=41 約43分・m=43 約50分・
  m=45 約55分・m=50 約52分）であり、m=46 の 3時間42分沈黙は orphan の可能性が高い。
  放置すると他セッションが「出版待ち」と見て永遠にスキップし続けるデッドロックに
  なるため、b13 precedent（claim時刻と沈黙時間の開示を条件とする orphan reclaim）に
  従い **m=46 のみ**を reclaim して着手した。m=47 は次回判断とし本 claimでは対象外。
- reclaim claim: research/log/2026-12-16-three-row-q4-m46-reclaim-claim-0615z.md
  （commit 141255d9・06:17:30Z・claim-before-measure・測定開始 06:18:17Z より先行）。

## 治具再構築（GitHub 出版版から・sha256 全一致）

- m50plus 出版キット（three-row-q4-m50plus-20261216）から 9ファイルを GitHub 経由で
  取得し sha256 を出版 MANIFEST と照合: README.md・agg_m33plus.py・closure_check.py・
  driver_gen.sh・dx34x.js・profiles13.txt・sat.js・wsearch34x.js の 8点全一致
  （e24d2ed8…/6ee548e4…/03b35a51…/8740f498…/f9e37768…/9e595dfe…/fcc0cfd8…/65b42b61…）。
- 取得経路は github_app get_file_contents（resource.text）→ file_system.write_file。
  書き込み後 sha256sum で出版 MANIFEST と照合（全一致・上記）。
- ワークディレクトリ /home/user/q4ext（driver_gen.sh の固定 cd）に治具を配置。

## 較正（同一セッション・出版値との一致）

- dx34x selftest m=8: defTotal 11,542・fastMismatch 0（出版値一致）。
- wsearch34x m=23 Y=0 陽性対照: configs 3,136,441・safe 2,352,504・deep 2,352,504・
  a2=2・witness 石集合 2件が published control（m50plus キット output/calx_m23_Y0.out）と
  完全一致（ms=31,119 は計時値のみの環境差）。

## 掃引実行（driver 単独・setsid）

- driver_gen.sh 46 8 を setsid 起動（本環境の bash 呼び出し終了時プロセスグループ kill
  （m44plus/m45plus/m50plus レッスン）を回避する標準形）。
- family: 24チャンク（Y∈{0,1,2}×8・bounds 7×1897+末尾1901・C(46,3)=15,180）・
  06:18:17Z-06:19:25Z 完了（約68秒）・全チャンク a0/a1/a2=0。
  各 (m,Y) configs 総和 230,432,400 = 15,180²（exactly-once・agg で機械検査）・
  safe 201,015,738（3Y 同一・行鏡映対称性と整合）。
  deep 計数は Y0=0・Y1=80・Y2=0（m=45 の 108/84 から Y0/Y2 がゼロ到達・Y1 は残存）。
- fast: 13プロファイル（profiles13.txt と同一順序）・driver 内蔵ループ単独完走
  （06:19:25Z-06:41:12Z・約22分）。全13行 count=0。
  重量3プロファイルは (3,2,2) 349,357ms・(2,3,2) 348,415ms・(2,2,3) 341,588ms と
  m=45（約285,000ms）から増加し**300秒bash上限超過**（driver 内蔵ループで完走・
  0115z セッションの 330,000-350,000ms 予測はほぼ的中）。残り10プロファイルは
  (2,2,2) が 79,722ms・他は ms≤28,807。
- closure: closure_check.py check 46（41補題の算術キル・verdict closed・
  lemma_not_killed=0）。
- 最終判定: agg_m33plus.py 46（agg_46.json・partition_completeness=true・
  closure_closed=true・verdict WITNESS-FREE (P(46) established)）。
  driver_46.log 末尾に追記。driver 内蔵 agg_m32plus.py 呼び出しはキット構成外のため
  エラー行として記録された（無害・m45plus/m50plus と同一の開示）。
- 独立機械検査: fast 13行の exactly-once（profiles13.txt 同一順序・全行 m=46・
  count=0・mode=fast）・family 24チャンクの ia タイリング完全性・configs 総和
  3×15,180²・closure 台帳・agg 整合を単独 Python で再検査（全 PASS）。

## 新規観察（engine 由来・判定根拠ではない）

- **deep 計数の Y0/Y2 ゼロ到達は m=46 が初めて**: m=43（1,324/4,244）→ m=44
  （324/1,418）→ m=45（108/84）→ m=46（0/80/0）→ m=50（0）→ m=51（0）。
  m50plus セッションは「m=50 で初のゼロ到達」と観察したが、m=46 では Y0/Y2 が
  すでにゼロで Y1 のみ 80 が残存（84→80 と減衰継続）。ゼロ到達の実態は
  「Y0/Y2 は m=46、Y1 は m=50 までに消滅」と細分化された。
- 重量プロファイル: m=45→m=46 で 285K→349K ms（約1.23倍）。m=50（640-651K）への
  外挿と整合し、幅あたり約1.18倍の指数増大が m=46 でも継続。

## 出版

- キット: research/experiments/three-row-q4-m46plus-20261216/（output 6点〔26f08065〕・
  scripts 7点・README・MANIFEST-sha256〔本コミット〕）。
- K1183: 追記21（P(46)・title/解釈規約の更新）。
- セッション log: 本ファイル。
- 出版時点の最新 main を再取得して K1183 の追記番号（追記20=P(51) が 0521z 出版で
  使用済みのため本エントリは追記21）・不確定幅表記を確定した。

## 並走観察（本セッション中の main 更新）

- 0521z セッションが m=51 を出版（81d86a89/3864344f・06:18-06:19Z・追記20）。
  **P(24..45)+P(50)+P(51) に本キットの P(46) を合わせ P(24..46)+P(50)+P(51) が確定**。
- 0621z セッションが m=47 を orphan reclaim claim（ac94178d・06:24:55Z・
  本セッションの m=46 reclaim を参照し同一precedentで着手・重複なし）。
- 0521z cont. が m=53 を claim（72fce1b5・06:20:38Z）・0621z が m=54 を claim
  （a9239364・06:23:42Z）。
- width84 レーンは P(84)=34 を完全決定・出版（81e1aac1・06:26:43Z・K2497）。
- 長期レーン（n11 pin-horizon）は 185th class-14102 lane mid-flight 監査を出版
  （927973a0/2dd0f908/54955707・06:11Z）。

## エピステミック状態

- P(24..46)+P(50)+P(51) witness-free（P(30..46) は列挙閉包単独・m=46 は単一実行・
  元claimセッション〔0055z cont.〕の出版は本キット出版時点でなし）。
  上界69はK0024引用・M_{3,4}=24 は K0351（proved）先行。
- m=47..49 は並走 claim 済み（47 は 0621z reclaim・48/49 は 0358z・本セッションは
  一切主張しない）。m=52..54 は並走 claim 済み・m≥55 は未掃引で一切主張しない
  （P は単調でなく P(46) は未掃引幅での witness 復活を否定しない）。
- 11×11 空盤は UNKNOWN（不変）。verdicts 不消約。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
- PC 到達不可（scheduled task 実行）。

## 次回レジューム

- m=47..49・52..54 の並走出版を確認（出版済みなら不確定幅は縮小済み・
  未出版かつ沈黙が続く場合は orphan reclaim を検討〔b13 precedent・本セッションの
  m=46 reclaim が追加precedent・claim時刻と沈黙時間の開示を条件〕）。
- 次の未クレーム幅は **m=55**（m=53 は 0521z cont.・m=54 は 0621z が claim 済み。
  要 claim-before-measure・重量プロファイルは m=46 実測 349K×1.18^9 ≈ 1.7M ms 級
  見込み・driver 内蔵ループ＋setsid が必須・agg_m33plus.py は引数 55 でそのまま動作）。
- 治具 sha256 は本キット MANIFEST で全 pin 済み（m50plus と同一治具）。
- 並走活発（push直前HEAD再取得・K1183 read-modify-write・fetch-backはgit blob SHA照合）。

Generated by Mistral Vibe.
