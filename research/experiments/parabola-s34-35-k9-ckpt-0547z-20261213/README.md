# parabola-s34-35-k9-ckpt-0547z-20261213

n=34・n=35 の k=9 探索（放物線盤 s(n) 表・11×11 弱解決の証明基盤）の
**チェックポイント耐久化キット**。2026-12-13 0547z 長期レーンが作成。

## 1. 背景: フルワイプと ckpt 喪失（実験事実として記録）

- 2026-12-13 05:47Z、サンドボックスの**完全初期化（フルワイプ）**を検出
  （/home/user に INSTRUCTIONS.md 等のみ・前回 0434z セッションの作業
  ファイルは fs ごと喪失）。コンテナリセット（fs 生存）と異なり、
  今回はローカル ckpt も消滅。
- 喪失したのは 0434z セッションが 05:40Z に再開した n34（約 5.5×10⁹
  nodes 分）・n35（約 3.4×10⁹ nodes 分）の探索状態。
  **この損失は探索の数学的結論には影響しない**（未完探索の途中状態
  であり、found/exceeded いずれも未確定。再計算は冗長だが無駄になる
  のは計算時間のみ）。
- 教訓として、以後の ckpt は**repo に出版して durability を確保する**
  （本キット）。ckpt は約 1 KB の小ファイルなので出版コストは無視できる。

## 2. 復元・較正・再起動（0547z セッション）

1. engine `fast_satcheck_v3.mjs`（sha256 87316db8…・出版キット
   `parabola-s33-determination-2254z-20261212/scripts/` から取得・
   sha 照合済み）と instance 生成器 `gen_instances.py`・`geom.py` を復元。
2. instance_n34/n35 を再生成し sha256 が出版ピンと byte-exact 一致
   （n34: 7b1208ce…・n35: 54236bb9…）。
3. 較正: n=25 k=9 found=true nodes=13,953,510 witness
   [0,8,14,16,30,32,45,49,50]・n=23 k=8 found=true nodes=18,317,241、
   両方とも出版値と完全一致。
4. レース耐性版 `fast_satcheck_v3_rf.mjs`（sha256 f579ea67…）を作成
   （saveCkpt に try/catch+再試行+checkpoint_errors・探索ロジック無変更）。
5. 06:07Z に両ジョブ setsid 起動（limit 2×10¹⁰・ckpt 30 秒）。

## 3. 意味論（誤読防止）

- **found=true**（witness 発見）→ s(n)=9。
- **exceeded=false のまま探索完了**（limit 内完全不在）→ s(n)=10
  （出版上界 s≤10 と合わせ s(n)=10 が完全確定）。
- exceeded=true は未決着（limit 不足・limit 拡張して再開が正当）。
- 現在は**実行中・found=false・exceeded=false**。上記いずれの結論も
  まだ出ていない。**s(34)・s(35) は未確定（UNKNOWN）**。
- nodes 数は進捗指標であり勝敗・距離ではない。

## 4. 再開手順（takeover 宣言）

**n=34・n=35 の k=9 探索は長期レーン（0547z）が所有する。**
次回セッションは**本キットの ckpt から resume すること**。
ゼロからの再起動は禁止（冗長計算）。

```sh
# engine・instance は出版キットから sha 照合の上で復元すること:
#   fast_satcheck_v3.mjs  sha256 87316db8cc3eb56da9b7abb24671e1ea5f0b49ef6c650914ec9460dbed5fd6b2
#   fast_satcheck_v3_rf.mjs sha256 f579ea6756a4383b6fac8307ae15a0e084581014ca26b3f2b1fd5f77fb5996f3
#   instance_n34.json     sha256 7b1208ce98115b13882d24ba0b7113b9a0b3eac1fbb049f046d58f7e6ffa2771
#   instance_n35.json     sha256 54236bb98c6d9ae943e20f4f2eec452e7c33678c3937bcbbd785100ec3ca7101
#   gen_instances.py      sha256 24a5092491a25c786e9a265750c0dd0afbd8535b19b7118974bc6adc32e217fd
#   geom.py               sha256 e73cba0f50a875fa040c6735d8a8e542d348b2d08d20bd8a0ce9a7f12b450de6

node fast_satcheck_v3_rf.mjs instance_n34.json 9 20000000000 ckpt_n34_k9.json 30
node fast_satcheck_v3_rf.mjs instance_n35.json 9 20000000000 ckpt_n35_k9.json 30
```

- ckpt を渡すと自動 resume（v3 は v2 ckpt 形式をそのまま resume）。
- resume 元は repo 出版 ckpt（本キット）をローカルにコピーしたもの。
- 実行中のローカル ckpt は 30 秒毎に更新される。repo 版は出版時点の
  スナップショットであり、最新状態より遅れる（resume は nodes 数が
  多い方を選ぶこと。同一盤の重複探索は無害だが無駄）。
- セッション終了時には最新 ckpt で本キットを更新出版する（amend）。

## 5. エピステミクス

- 11×11 空盤は UNKNOWN のまま（本キットは放物線盤 s(n) 表の構成要素）。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
- パソコン到達不可（scheduled task 実行）。
- K番号は仮番号。

## 6. ファイル

```
README.md                 本書
ckpt/ckpt_n34_k9.json     n=34 k=9 探索 ckpt（出版時点スナップショット）
ckpt/ckpt_n35_k9.json     n=35 k=9 探索 ckpt（出版時点スナップショット）
MANIFEST-sha256           sha256 一覧（ckpt はスナップショット時に固定）
```
