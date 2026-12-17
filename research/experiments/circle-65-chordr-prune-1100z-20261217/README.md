# circle-65-chordr-prune-1100z-20261217 — 予算結合変位枝刈り（P1/P2）の実装と測定: 葉9〜10%削減だがオーバーヘッドが上回り純損失（不採用・測定ベースの否定結果）

K2571（canon65正準列挙エンジン）への追加枝刈りとして、SM枝刈り（flo予算）と
mnX/mxX枝刈り（座標区間）が独立に働いている点に着目し、両者を結合する
2つの新しい枝刈りを実装・検証・測定した。

- **P1（chord側・予算結合）**: 残りchord位置（i..nF−1のskip）は閉包でちょうど
  (SUFx[i]−(TX−sx), SUFy[i]−(TY−sy)) に和が一致しなければならない。一方
  |Σc| ≤ Σ|c| ≤ (R+ncf)/1e12（R = effBound − 消費済みskip flo = 残りchord予算、
  ncf = 残りchord数、floor(|v|·1e12)の切り捨て損失<1/個で+ncfの緩み）。
  必要変位のユークリッドノルムが残り予算を超えるなら予算内の完了は存在しない
  ⟹ 刈る。ncf<0（skip過多）もR負で刈られる。
- **P2（taken側・最大残flo）**: 残りtaken（rem個）は (TX−sx, TY−sy) に一致し、
  flo合計は高々 SM[i][rem]（flo降順尾側のrem個の和）なので
  |sum| ≤ (SM+rem)/1e12 を超えるなら刈る。

健全性: 閉鎖集合は定義により予算内なので、この枝刈りが閉鎖集合を落とすことはない。
実装は Math.sqrt + 絶対緩み+1（Float64丸めが刈りを強める方向に働かない保証）。
閉鎖/closedMultSum/cyclic は不変で、leaves/nodes 診断値のみ変化する。

## 実装と派生

`canon65b.js` は公刊 `canon65.js`（sha256 451556e1…）に
`scripts/patch_canon65b.js`（8箇所の厳密文字列置換・各置換の出現回数1を検証）を
適用して導出する。派生ファイル sha256:
`2d3b1916da5159fc2b9198c6da63852e082e5efc058c020d8264ad7c279b7fb6`（116,350 bytes）。
`--nochordr` フラグで P1/P2 を無効化（参照挙動に戻る）。

```sh
node patch_canon65b.js   # canon65.js から canon65b.js を導出
node canon65b.js canon-selftest
node canon65b.js canon-validate66on65 --published run66on65.jsonl
node canon65b.js canon-bench
```

## 検証（本キット output/ 収録）

1. **canon-selftest**: 7ケース×4チェック全PASS（P1/P2 ON）。
2. **canon-validate66on65**: 公刊 run66on65.jsonl 全1,009行と
   closedMultSum/cyclic 完全一致（不一致0・sumClosedMultSum 10,994,600 厳密一致）。
   正準葉合計 211,747,619（参照 237,835,848 の 89.0%）。
3. **canon-bench A/B**（idx421/153/0・|H|=8）: 葉 0.9089/0.9015/0.8923
   （9〜11%削減）だが葉速度 0.82/0.78/0.80 に低下、net 4.66→4.07 / 4.53→3.98 /
   4.38→4.15 と**純損失**。
4. **tier-3 実rep A/B**（m=65-on-65 plan rep 1000〔k=4・h=1・e=1.04e9〕と
   rep 98822〔k=3・h=8・e=1.22e9〕の完全実行）: 葉 0.9016/0.9073、
   実時間 1.218x/1.089x と**純損失**。closed/closedMultSum/cyclic は両repで完全一致。
   測定値はリセット前後で byte-identical（決定性）。

## 結論（測定ベース）

**P1/P2は不採用**。grindは引き続き参照エンジン canon65.js（K2571）で行う。
予算（boundK(k,65) ≈ 253.7〜254.8実単位）に対してchord変位の三角形束縛が
ほぼ飽和している（原始ベクトル域 l²≤265 は小ベクトルを全て含むため、
任意の変位dが Σ|c| ≈ |d| で達成可能）ため、P1が刈る枝は木の深部のわずかな
割合（9〜11%）にとどまり、sqrt・hypot・表引きのノード単価増がそれを上回る。
0930zログの「構造的改善の優先順位」に対するこの方向の答え: **予算結合変位枝刈り
族はm=65-on-65では大幅な計算量削減を与えない**。whale攻略は canon-slice65
（実装済み）+並列化+複数セッション配分が現実的経路。

## 開示

- 本セッション（1100z）は12:00Zに実行環境リセット（プロジェクト史上5回目）で
  ローカル全喪失。canon65b実験はリセット前に一通り実施済みで、リセット後は
  公刊blobから再構築して全測定を再実行した（leaves/closed/mult/cyclic/nodesは
  リセット前と完全一致・実時間は±数%で一致）。kit内の測定値はリセット後の再実行。
- 1100zセッションの前半成果（tier-2完走・リセットで喪失）は別キット
  （circle-65-canon-grind-1130z）で再確立する。
- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。本キットは
  計算量測定であり勝敗の断定要素を含まない。verdicts 不消費。
