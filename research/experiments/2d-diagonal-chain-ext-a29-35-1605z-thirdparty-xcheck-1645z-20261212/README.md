# 2d diagonal chain ext a29-35 1605z — 第三者検証 (xcheck) 1645z 長期レーン

検証対象: `research/experiments/2d-diagonal-chain-ext-a29-35-1605z-20261212/`
（1605zレーン出版・対角連鎖 a=29..35 延長・cap(a,a)≥a+7 の28連続値・
幅22ストリップ新出・2026-12-12 16:23Z 出版）。

検証日: 2026-12-12 1645Z 長期レーン（1615zセッション継続）。repo checkout なし
（GitHub API 経由で取得・sha256/git blob SHA で輸送を担保）。検証ホストは Vibe 実行
sandbox（出版コンテナと別系統・Node.js v22 + python3）。
**XCHECK_A2935 verdict: OK（X1〜X7 全軸 PASS・欠陥ゼロ・1605zキットは第三者検証済み）**。

## X1: 輸送 pin（git blob SHA + MANIFEST sha256）

- キット全ファイル 11件の git blob SHA1 を GitHub API で直接計算し、ローカル転写
  ファイルと **11/11 完全一致**。
- 出版キット MANIFEST-sha256 の pin **10/10 一致**。
- 連鎖の出発点 a=28 証人（35点・T=35）は 1555zキット
  `2d-diagonal-chain-ext-1555z-20261212/output/extdiag_28x28_35.json` から取得
  （cross-kit依存・連鎖連続性検証の入力）。

## X2: 出版検証器 indep_verify_ext.py の完全再実行

出版 `scripts/indep_verify_ext.py`（sha256 cdcca37e…）を検証環境で再実行
（11.6秒・exit 0）:

- 7証人すべて **WITNESS-OK・forbiddenTotal=0**・連鎖連続性 6ステップすべて
  True・タイトボックス (19,28)/(19,30)/(22,30)/(22,32)/(22,33)/(22,34)/(22,34)
  がキット主張と完全一致。

## X3: 第4述語族（BigInt 4×4 行列式）による全証人再検証

`scripts/indep_verify_a2935.js`（当キット同梱・出版2述語・キット内
indep_verify_ext.py の Fraction 外接円・verify_witness.py の行列式ルーチンと
**コード共有ゼロ**）:

- 述語: BigInt 4×4 行列式 det[[x²+y²,x,y,1]] = 0 ⟺ 共円 or 共線
  （厳密整数算術・法なし・基底3点探索なし）。
- **a=28（出発点）+ a=29..35 の8証人すべて forbidden=0**
  （走査組合せ計 637,966・違反 0）・各証人の点数 = T = a+7。

## X4: タイトボックス（明示的8変換 dihedral）

- 恒等・回転3・反射4の8変換を明示的に列挙し最小面積 bounding box を再計算:
  **a=29→19×28・a=30→19×30・a=31→22×30・a=32→22×32・a=33→22×33・
  a=34→22×34・a=35→22×34** — README主張2の表と完全一致。

## X5: 連鎖連続性（28→35 の7ステップ）

- 各証人から1点除去した集合が直前証人の dihedral×平行移動像であることを
  全候補で独立に再構成: **7/7 ステップ成立**（出版検証器は29→35の6ステップ。
  当xcheckは28→29を含む7ステップ）。
- **所見（主張より強い機械事実）**: 7ステップすべて **恒等変換（純平行移動）**
  で一致。dihedral の自由度は不要。追加点は
  28→29: (8,27)〔=出版 index 259〕・29→30: (13,29)・30→31: (21,10)・
  31→32: (11,31)・32→33: (11,32)・33→34: (3,33)・34→35: (15,32)。

## X6: 面下限9件の埋め込み証人再構成（構成的確認）

README主張3の面下限更新 (19,28)→36・(19,29)→36・(19,30)→37・(22,30)→38・
(22,31)→38・(22,32)→39・(22,33)→40・(22,34)→42・(22,35)→42 を、
ソース証人のタイトボックス枠配置を対象盤面に生成して独立検証:

- **9/9 すべて盤面内フィット・forbidden=0・点数=主張T**。
  （(22,34) は a=35 証人（42点・同一22×34ボックス）から。

## X7: ストリップ算術

- **cap(19,b) ≥ b+7 for b=28..30**: 最良T 36/36/37（b=28は36=b+8 overfill。
  b=24..27 は1555z先行主張の引用で本xcheckでは再導出せず）。
- **cap(22,b) ≥ b+7 for b=30..35**: 最良T 38/38/39/40/42/42
  （b=30は38=b+8・b=34は42=b+8 overfill）。

## 再現手順

```sh
# 環境変数: KIT_A2935 = 2d-diagonal-chain-ext-a29-35-1605z-20261212 のローカルパス
#           （output/ の7証人JSON + 1555zキットの extdiag_28x28_35.json が必要）

# X2: 出版検証器の再実行（output/ をcwd相対で読む）
python3 "$KIT/scripts/indep_verify_ext.py"   # 7 WITNESS-OK・forbiddenTotal=0

# X3-X7: 独立Node.js検証器（BigInt行列式・明示dihedral・連鎖・埋め込み・ストリップ）
node scripts/indep_verify_a2935.js            # verdict: A2935-INDEP-OK
```

## エピステミック状態

- 11×11 空盤は **UNKNOWN**（本キットは構成的下限の検証であり勝敗を変更しない）。
- verdicts 不消費。check.py/build.py 未実行（repo checkout なし・慣例開示）。
- cap(a,a)≥a+7 の全称化（∀a≥8）は引き続き未証明（本検証は a=8..35 の有限部分）。
