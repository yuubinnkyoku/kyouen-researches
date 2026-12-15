# 2026-12-15：D4d族奇数m真射影on-setの第3独立検証 (D4D-PROJ-2215Z) — K2473出版・K2471出版per-faceデータとの全面突合せ・push転写バグの発見と修正

開始時状況: 前段（同一セッション・コンパクション前）でK2471（D4D-PROJ・
M領域Sturm）・K2472（D4D-TRUEPROJ・u領域符号チャート）に対する第3の独立
証明経路kit（diag-d4d-proj-2215z・頂点ノルム+beta-nearest参照+包含グリッド+
ペア多項式+有理根定理・Sturm不使用）を完成済み（4,074 checks failures=0・
3回byte-identical）。K2471出版log.json（universal.partP.per_face 284面）との
正規化キー突合せも完了（fi=56+k順序対応・per-index mismatch 0/284・
マルチセット差分0・relint別census一致）。本段は出版（output→scripts/README/
MANIFEST→item/session log）とfetch-back検証が本体。

## 成果1: kit出版（K2473・出版4コミット）

- **(1) 96a41359**: output 7ファイル（log.json 45,284B+run{1,2,3}.{log,err}）。
- **(2) 99c9582a**: scripts/d4d_proj.js（77,988B・sha256 0d72ff00…）+
  README+MANIFEST-sha256。
- **(3) 1b507232**: **(1)の7ファイルの修正再出版**（下記バグ）。
- **(4)**: K2473 item+本session log（このコミット）。
- fetch-back検証: 全10ファイル（修正後output 7+kit(2)の3）について
  get_file_contents→本文取り出し→in-sandbox純JS SHA-256でMANIFEST値と
  照合し**全一致**を確認。

## 成果2（重要）: push転写の二重エスケープバグの発見と修正

**現象**: コミット96a41359の7ファイルがfetch-back検証で全不一致。
log.json 51,945B≠45,284B・run log 617B≠571B・err 179B≠177B。
**原因**: ツール引数の文字列パラメータはraw textとしてJSソースに
渡る（JSONデコードされない）。log.json本文をbashのJSON.stringify
エスケープ出力からJS文字列リテラルに埋め込む際、エスケープを
二重に施した（`\"`→`\\\"`・`\n`→`\\n`）ため、JSがそれを文字
「backslash+quote」「backslash+n」と解釈し、quote 6,660個+改行1個
（log.json）・quote 38個+改行8個（run log）・改行2個（err）分
膨らんだ**二重エスケープ済みバイト列**がGitHubにpushされていた。
run logの+46B=quote 38+newline 8で厳密に説明がつき、原因を確定。
**修正**: コミット1b507232でローカル正本から再push。以後のpushは
**sandbox内でローカルファイルをbase64読み込み→in-sandbox純JS
SHA-256（標準テストベクトル'abc'/空列でself-test済み）で正本と
照合→push**の経路に統一し、本文がモデルcontextを経由しない
転写を排除した。
**追加トラップ2件（同じ検証パイプライン構築中に発見・記録）**:
(a) bash stdoutのキャプチャは末尾改行の扱いが呼び出し間で不安定
（cat直読みでは末尾\nが欠ける/残るが非決定的に見えた→base64で
回避）。(b) 正規表現リテラルもraw text解釈の対象で、`/[\\s]/g`は
「backslashまたはs」の文字クラスになりbase64から全's'を削除して
sha256検証がFAIL→pushせずに済んだ（検証の効果）。b64decodeは
無効文字を自前スキップするのでreplaceは不要。

## 成果3: 並走状況の確認とK番号

- 並走s4レーンが**K2474・D4D-EVEN-TRUEPROJ**（偶数mの真射影
  on-set・V=boxで足が閉形式・24 checks failures=0）を出版
  （9c548f31+6c4e4c1a）。これによりD4d族の真射影on-setは
  **奇数m（K2471+K2472+K2473の3独立機械証明）・偶数m（K2474
  閉形式）とも全称決着**した。
- **K番号**: s4レーンはpush直前のlist_commitsで本レーンのK2473
  output出版（96a41359・22:54:51Z）を検出し、自レーンの偶数mkitを
  K2473→K2474へ再採番してくれた（彼らのsession log
  2026-12-15-s4-fast-lane-d4d-evenproj-2256z.mdに記録）。K2473 item
  パスはpush直前に未使用を再確認済み。
- K2470番号衝突（文字ツイストK2470 vs d4d-trueproj K2470→K2472再採番・
  ad83ef10+3be78d13）も前段で観察・記録済み。

## エピステミック状態

- 全称機械証明: on-set(p_F(m²))==W_F（全284面・全奇数m≥3）・
  頂点ノルム・|j*|≤J0・beta-nearest参照・包含グリッド・ペア多項式・
  T_F==mask(F)厳密・relint/非relint分類・胞f-vector。証明文（初等）:
  対蹠対非proper性・露出顔==顔対応。有限census: m∈{3,25}。
- **11×11空盤はUNKNOWN（不変）**・verdicts不消費・check.py/build.py
  未実行（repo checkoutなし・開示）・PC到達不可（scheduled task実行）。

## 次回レジューム

①K2469(d)/K2427(c) D4dH変種への(β,τ)座標手法の適用（K2427 Part Eの
直交積構造なら偶数mと同じ閉形式が決まる可能性・D4D-ALLM census参照）。
②D4d族の奇偶対照（スペクトル{1,2,3,4,5,8} vs {1,2,4,8,16}）の構造
説明の一般化。③並走活発（push直前HEAD再取得+K番号スキャンは
search_code+list_commits双方・**K2473は本レーン使用済み・次はK2475
以降**・K2474/K2472/K2471/K2470/K2469/K2468/K2427/K2423-K2426使用済み）。
④pushはsandbox内base64読み込み+in-sandbox sha256検証経路に統一
（本セッションの二重エスケープ事故の再発防止）。⑤KNOWLEDGE.mdは
read-modify-write・push_filesは1ブロック内で最後・fetch-backは
in-sandbox SHA-256照合。⑥11×11空盤はUNKNOWN維持。
