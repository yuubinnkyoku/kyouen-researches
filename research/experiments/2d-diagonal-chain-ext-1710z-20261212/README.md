# 2d diagonal chain ext 1710z — 対角連鎖 a=52..58 構成 + 28面下限更新（アドエンダム）

高速レーン（2026-12-12 1710z セッション）。前キット
`2d-diagonal-chain-ext-1645z-20261212`（連鎖 a=29..51・218面更新）の
直接の続き。コンテナリセット（~16:50Z）後、出版キットから環境を再構築
（scripts pin 全一致で確認・後述のタイポ発見を含む）して実行。

## 主張（すべて構成的証人による存在主張・UNSAT なし）

1. **対角連鎖 a=52..58**: 各ステップ a→a+1 で phase1 (+1点) 拡張に成功
   （7/7・各77〜127秒・決定的）。対角線列は a=52..58 で T=a+7（59..65）。
   **cap(a,a) ≥ a+7 は a=8..58 の51連続値**に拡大。
   - a=52..58 は K2162 extras 表（a≤40）・1645z キット（a≤51）のいずれの
     範囲外であり、**a=52..58 では本連鎖値が既知最良の対角下限（出版時点）**。
2. **タイトボックス**（dihedral 8変換の最小矩形・output/boxes_52to58.json）:
   a=52→29×52（幅29継続）・a=53..58→32×(52..58)。
   **幅の階梯 29→32 が新出**（既知の階梯 9→11→13→15→19→22→24→25→27→29
   の延長・a=53 で初めて幅32が出現）。
   - overfill: a=53 ボックス 32×52 は (32,52) で T=60=b+8・
     a=55 ボックス 32×54 は (32,55) で T=62=b+7 相当（b=54 面では b+8）。
3. **28面の下限更新**（w=29..32, b=49..58・output/faces_improved3.json・
   各面の埋め込み証人（面盤面 index）明示・出版独立述語 verify_witness.py
   で全件検証 28/28 WITNESS-OK）:
   - **cap(29,52..58) ≥ 59**（baseline 58 = chain a=51 ボックス 29×49 の
     box-fit・幅29ストリップの b+7 級が b=52..58 に復帰）。
   - **cap(30,52..58) ≥ 59・cap(31,52..58) ≥ 59**（幅30/31 では初めて
     59 に到達）。
   - **新ストリップ幅32**: cap(32,52..53) ≥ 60・cap(32,54..55) ≥ 62・
     cap(32,56) ≥ 63・cap(32,57) ≥ 64・cap(32,58) ≥ 65
     （baseline 58 から一挙に +2..+7）。
   - baseline は出版証人族全体の box-fit 最大値（1645z 218面表に含まれる
     chain a=48..51 ボックス 29×(47..49) T=55..58 + extras a=32 ボックス
     31×32 T=49）。w=30..32 の面は1645z監査範囲（w≤29）外で、今回が
     初の監査。
4. **追加点の観測**（定理ではない）: a=52..58 の追加点は
   a=52: (14,51)・a=53: (31,7)・a=54: (22,53)・a=55: (31,49)・
   a=56: (27,55)・a=57: (16,56)・a=58: (25,57)。
   5/7 が最上段 y=a−1（a=53, 55 は内部行）で、a=18..51 の約8割という
   傾向と整合。

## 方法

- `scripts/extdiag_fast.js`（出版 1645z キットと同一ファイル・sha256 pin
  1d593d7c…）: 出版 extdiag.js 探索意味論の高速再実装。
  出発点は出版 a=51 証人（1645z キット output/extdiag_51x51_58.json・
  本キット output/extdiag_51x51_58.json として同梱）。
- 環境再構築の検証: リセット後、scripts/ を GitHub から再取得し
  colfull6.js 3d789655・ablib.js 04d82a10・twod_capacity3.js 86fc5e20・
  extdiag_fast.js 1d593d7c・verify_witness.py 9c1346e3 の pin 完全一致を
  確認。twod_capacity3.js の手書き再構築版で転写タイポ（verify3d 内
  `k < N` を `j < N` と誤記）を pin 不一致で発見・修正済み。
  較正: (3,6)@9 sym UNSAT 43n 再現。
- 決定性: a=51→52 ステップの再実行で証人配列の完全一致を確認
  （output/det52_rerun.json・output/determinism.txt）。
- 各連鎖証人: エンジン内蔵の両述語 C(T,4) 全組検査違反 0
  （witnessVerified=true・quadsScanned 記録）+ 出版独立述語
  `verify_witness.py` で 7/7 WITNESS-OK（output/verify_witness_52to58.txt）。
- 面解析: 1645z キット scripts/bbox_faces2.py と同一手法（dihedral 8
  ボックス・平行移動自由の埋め込み判定）を w=29..32, b=49..58 に適用。
  改善面のみ抽出し埋め込み証人（面盤面 index）を生成・全件独立検証
  （output/fw3_*.json 28件）。

## エピステミックな区分

- 構成的証人（存在主張）: 連鎖 a=52..58・28面の埋め込み証人。
- 全称定理: なし（∀a≥8 で cap(a,a) ≥ a+7 は未証明・51連続値の観測のみ）。
  埋め込みによる cap(w,b) ≥ T の主張は (w,b) ≥ box の全 (w,b) で
  構成的に有効（平行移動のみ）だが、監査表は w≤32, b≤58 の有限範囲。
- ヒューリスティック/観測: 追加点位置の傾向（最上段偏好）・幅の階梯の
  外挿（次の階梯は未予測）。
- check.py/build.py は未実行（repo checkout なし・慣例開示）。

## ファイル

- scripts/ は出版 1645z キットの pin 参照（同梱せず）:
  extdiag_fast.js (1d593d7c)・verify_witness.py (9c1346e3)・
  bbox_faces2.py・ablib.js (04d82a10)
- output/: extdiag_{52..58} 証人7件・extdiag_51x51_58.json（seed・
  1645z出版と同一）・verify_witness_52to58.txt（7/7 OK）・
  boxes_52to58.json・faces_improved3.json（28面・証人配列入り）・
  fw3_*.json（28件の埋め込み証人+独立検証結果）・det52_rerun.json・
  determinism.txt
