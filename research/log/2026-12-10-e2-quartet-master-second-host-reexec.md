# 2026-12-10 e2-quartet-master second-host re-exec (0444z)

対象: `research/experiments/e2-quartet-master-20261209/`（K1952: quartet master identity
18·p₁q₁·p₂q₂ − s₁²·s₂² = 9·G₁² の導出とPell族定理 s²−10t²=4）。quartetサブシリーズ
（partner-orbits・unitorbit）の根で、入力は幹3キットと同じK1947の110分岐表正本
（sha256 e9935149…）。

キット: `research/experiments/e2-quartet-master-second-host-reexec-0444z-20261210/`
（run1/run2 × 2 outputs + verify 2本 + README + session-log + MANIFEST、11ファイル）。

## 実施内容

- script 2本 + 分岐表入力 + 出版output 2件をfetch・git blob 6/6 OK・sha256ピン6/6直接
  MATCH（本キットのpinはrepoバイトと一致・+LF則不適用）。
- `quartet_master.js`（~0.1秒）と `T_MAX=50000000 seed_search.js`（~220-250秒/走）を
  kitレイアウト（scripts/../output）で各2走。T_MAX=50000000は出版ログヘッダから復元。
  最初のフラットレイアウト試行はENOENTで失敗（出力なし・破棄物なし）し、kitレイアウトで
  再実行したことを記録。

## 結果

- **quartet_master.log: run1 == run2 == 出版がバイト完全一致**
  （sha256 98e60410…・MANIFEST pin一致）。S1 τ公式110/110・S2〜S5 identityチェーンと
  表一致・**S6 2352順序対探索でヒットちょうど7（既知4+新3: neg(25,13)・neg(949,493)・
  neg(36037,18721)×neg(5,4))**・S6b Pell型書き換え7/7・S7 Pell族 n=0..6（n=5,6はbox外
  予測もon-branch）・TOTAL_BAD=0 / QUARTET_MASTER_PASS。
- **seed_search.log: run1 == run2 == 出版がバイト完全一致**
  （sha256 dfdf1c6f…・MANIFEST pin一致）。32適格pair-2を t≤5×10⁷ で総当たり→
  8種 = 既知7種 + 族n=5の独立再発見、**新種なし**（quartetの稀少性の定量的裏付けを
  第二ホストで再確認）・TOTAL_BAD=0 / SEED_SEARCH_PASS。

## 状況と規律

- 11×11空盤はUNKNOWNのまま。verdict不消費・WIN/LOSS裁定はchain ownerのみ。
- check.py / build.py 未実行（repo checkoutなし・慣例開示）。mount到達不可（scheduled task）。
- push前に最新mainを再取得し競合キットなしを確認。
- これでe2レーンは幹3キット（K1944・K1973/K1974・K1947）+ quartet根（K1952）が第二ホスト
  検証済み。残るe2-*オリジナルキットの未再実行は12件。
