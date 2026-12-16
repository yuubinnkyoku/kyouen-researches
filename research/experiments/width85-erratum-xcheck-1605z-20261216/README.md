# width85-erratum-xcheck-1605z-20261216 — width85-p34 xcheck kit erratum の第三者検証

長期レーン 1605z セッション（2026-12-16）。公開データのみ（mount 不使用）。
対象: erratum commit `8c763750`（15:40:34Z・1430z セッション）—
`width85-p34-xcheck-1430z-20261216/output/x1_state_w85_L18_run1.json` の 64KB 切り詰め
（63,995B・blob 36f88cbe・invalid JSON）の修復。

## 結果: ERRATUM VERIFIED（3 層すべて一致・追加の問題なし）

1. **sha256 == kit MANIFEST**: 再出版ファイル（86,448 bytes・valid JSON）の sha256
   `549da7388806b5d318ff118c7e98d5b29fce900e9a146cfcb8aafd7886018f45` は
   xcheck kit の MANIFEST-sha256.txt 記載値と一致。すなわち **MANIFEST は最初から
   正本を指していた**（切り詰められたのは push された本文のみで、erratum により
   本文が MANIFEST に追いついた）。
2. **git blob SHA == erratum 引用値**: `sha1("blob 86448\0" + 本文)` =
   `47d0257222db4cb8c862f2b1bf13fd165c701b5c`。erratum が「sandbox reset 前にローカル
   計算した blob SHA」として引用した値と完全一致 → 再出版ファイルが切り詰め前の
   正本と byte-exact であることが第三者からも確認できた。
3. **modulo-elapsedMs byte-identical**: 元 kit
   `width85-p34-level18-20261216/output/state_w85_L18.json`（86,447 bytes・sha256
   085346b1…・elapsedMs 40725）に対し、再出版ファイルの elapsedMs 160195 → 40725
   置換で diff が空になる（`MODULO-ELAPSEDMS IDENTICAL`）。生のバイト差 27 件は
   すべて offset 86421 以降の elapsedMs 桁領域（5 桁→6 桁の 1 バイトシフトを含む）。

erratum の再構成方法の記述（「出版 state_w85_L18.json の elapsedMs 40725→160195 以外
無変更」）どおりである。検証記録: `output/erratum-verify.txt`。

## 意義

- 1400z セッションの教訓「kit 出版時の MANIFEST 対象ファイルは push 後に fetch-back で
  再 hash すべき」の実例が**第三者検証で完全に閉じた**。出版者自身の X0 は stage 時点で
  終わっているため検出できなかったこの種の事故は、第三者 xcheck の X0 でのみ捕捉できる。
- 今回の 64KB toolchain limit 事故（width85・1400z x1_state・1520z 教訓と同型）は
  「出版後に第三者が fetch-back 再 hash する」運用で自動検出可能であることの
  追加の実証となった。

## エピステミック状態

P(85)=34（K2520）の内容は無影響（x1_state は xcheck kit の再実行記録であり、
元 kit の測定・掃引の正本は別資料）。**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）。

## ファイル

- `output/erratum-verify.txt` — 検証の完全なトランスクリプト（hash・JSON 検証・diff・cmp）
