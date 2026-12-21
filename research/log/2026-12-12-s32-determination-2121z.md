# 2026-12-12 高速レーン 2121zセッション: s(32)=9 完全確定

2121zセッション（21:21Z開始）の第3成果。第1成果（クロスレーン主張一本化
1958z/2015z・commit c8ad8d68）と第2成果（対角連鎖 a=70..73・commit 3114eacf）
に続き、K2219 が残した **s(32) ∈ {9,10}** を閉じた。

## 方針の経緯

1. **ヒューリスティック事前探索（該当なし）**: 出版 k=9 証人7件
   （n=25..31・results_s_1350z.json）シードの d≤3 局所探索。
   16,690,968候補・safe 3,407,893・飽和0（24.5秒・multiseed_fast.js）。
   → 新証人は全出版証人から Hamming距離≥4。ヒューリスティックでは
   到達不能で、完全探索が本質的と判断。
2. **完全探索へ移行**: K2219 により satsearch.mjs は n≥32 で使用禁止のため
   本命エンジンは independent_satcheck.mjs（BigInt・~545K nodes/s）。
   n=31 k=9 が 440,682,651n であることから n=32 は~1-2.3B nodes 見込みで
   300秒bash上限を超えるため、高速化+チェックポイント機構が必要。

## satcheck2.mjs（Number 3語忠実移植+チェックポイント）

- independent_satcheck.mjs と**同一の木**（同一の逆レックス順序・同一の
  canAdd/saturated/excluded-feasibility 枝刈り・同一ノード計数・
  同一 first-witness-stop）を Number 3語マスク（各≤26ビット・m≤78 健全）
  で再実装。~740K nodes/s。
- explicit stack 化し、240秒デッドラインごとに stack/nodes/found/exceeded
  を JSON チェックポイントとして保存・再開で正確に継続。
  ノード上限到達時もチェックポイント保存（entered 反転+nodes-- で
  再開時の二重カウント・チェック飛ばしを防止）。
- **較正5点すべて node-exact・witness-exact**:
  - n=23 k=8: 18,317,241 found（original と witness_idx 含め完全一致）
  - n=24 k=8: 23,268,070 found（同上）
  - n=25 k=9: 13,953,590 found idx [0,8,14,16,30,32,45,49,50]（同上）
  - n=25 k=8: 155,782,435 found=false exhausted=true（出版較正値）
  - n=25 k=8 を2分割チャンク+チェックポイント再開: 単発と完全一致

## 本番 n=32 k=9（7チャンク・計~28分・2回のリセットを挟む）

| chunk | nodes累計 | 備考 |
|---|---|---|
| 1-6 | 177,100,004 → 984,950,002 | 各240秒。6チャンク目まで最上位分岐「t=+32 を含む」の内部 |
| 7 | **1,022,676,845** | **found=true**（first-witness-stop・上限未到達） |

- チェックポイントは知識トピック内 `_s32-ckpt/`（コンテナリセットで
  消えない場所）に保存し、実行ファイル一式も同所にバックアップ。
- チャンク6の後に Koyeb infra エラー1回・コンテナリセット1回が発生し
  work dir が全滅したが、バックアップから再構築してチェックポイントから
  再開（進捗喪失なし・RESUME.md に手順記録）。

## 結果: s(32)=9

**witness t = {−20, −10, −7, −4, −3, −1, 1, 19, 32}**
（idx [12, 22, 25, 28, 29, 31, 33, 51, 64]）。

- **下界**: 鳩の巣（K2200 §2・証明付き）で k=8 は 65−8=57 > C(8,3)=56
  により先験的不可能 → s(32) ≥ 9。
- **上界**: 証人の2系統独立検証 → s(32) ≤ 9。
  - 系統1: verify_new_witnesses.py（1550zキット pin 850489a1…・fetch後
    sha256 byte-exact）: SAFE (both predicates) + SATURATED → maximal, size 9。
  - 系統2: self-contained 検証（independent_check_n32.py）: 安全3定式化
    （quad表・零和4点組 0/126・逆符号和交錯ペア 0）+ 飽和2定式化
    （56外点すべてブロック・84三重組→66値が56必要値を過不足なく被覆）
    すべて PASS。
- 存在主張はエンジン健全性に依存しない（証人の直接検証で成立）。
  エンジン較正は再現性のための記録。

## 出版

- キット `research/experiments/parabola-s32-determination-2121z-20261212/`
  （README・scripts 3・solver 1・output 4・MANIFEST-sha256）。
- K2200 amend（title・aliases・relations・artifacts・scope・evidence・
  coverage・§1表 n=32 列・証人リスト・§4 解決パラグラフ）。
- K2219 amend（title・relations・artifacts・coverage・certificate・§2・§4）。

## 次回候補

1. **s(33)**: 鳩の巣で s(33) ∈ {9,10}（k=8: 59>56 不可能）。n=33 k=9 を
   satcheck2.mjs で探索（木は n=32 の~1.3-2.3倍・~1.3-2.4B nodes・
   チャンク実行）。found なら s(33)=9。
2. **n=32 k=9 の独立実装交叉確認**: original independent_satcheck.mjs
   （BigInt）で同探索を実行し witness が同一に再現するか（~50分）。
   存在主張には不要だが較正の補強になる。
3. 対角連鎖 a=74..（seed は出版 a=73 証人 extdiag_73x73_80.json）。
4. S₇₃窓表+完全baseline監査（前回ログから継承）。
