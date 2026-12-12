# 2d diagonal chain ext 1645z — 対角連鎖 a=29..51 構成 + 218面下限更新

高速レーン（2026-12-12 1645z セッション）。前キット
`2d-diagonal-chain-ext-1555z-20261212`（連鎖 a=18..28）の続き。

## 主張（すべて構成的証人による存在主張・UNSAT なし）

1. **対角連鎖 a=29..51**: 各ステップ a→a+1 で phase1 (+1点) 拡張に成功。
   対角線列 a=1..51 は
   1,3,5,7,9,11,14,15,16,17,18,...,58
   （a=18..51 は T=a+7）。**a=8..51 の44連続値で cap(a,a) ≥ a+7**。
   - a=41..51（T=48..58）は K2162 extras 表の範囲外（a≤40）であり、
     **a=41..51 では本連鎖値が既知最良の対角下限**（出版時点）。
   - a=29..40 の対角値は K2162 extras（45,47,49,49,52,52,53,54,56,58,59,60）
     が全て上回る。価値は連鎖の連続性と下記のタイトボックス。
2. **タイトボックス**（dihedral 8変換の最小矩形・output/boxes_29to51.json）:
   a=29→19×28・a=30→19×30・a=31..41→22×(30..41)・a=42,43→24×41,24×43・
   a=44→25×43・a=45..47→27×(43..47)・a=48..51→29×(47..49)。
3. **218面の下限更新**（w=19..29, b=28..51・output/faces_improved2.json・
   各面の埋め込み証人明示・出版独立述語 verify_witness.py で全件検証）。
   ハイライト:
   - cap(19,28) ≥ 36（1555z の 35 から更新）・cap(19,29) ≥ 36
     （**K2202 未解決⑥「cap(19,29) ≥ 36?」を肯定解決**）・
     cap(19,b) ≥ 37 for b ≥ 30（chain a=30 ボックス 19×30）。
   - 新ストリップ: cap(22,b) ≥ b+7 級（b=30..41 で 38..48）・
     cap(24,43) ≥ 50・cap(25,43) ≥ 51・cap(27,47) ≥ 54・cap(29,49..51) ≥ 58。
   - cap(29,49) ≥ 58 = b+9 overfill（chain a=51 ボックス 29×49）。
4. **追加点の観測**（帰納構成の手がかり・定理ではない）: 34ステップ
   （a=18..51）の追加点は約8割が拡大盤面の最上段 y=a−1 に位置するが、
   約2割（a=19,23,31,35,40,42,44,45,48,51 等）は内部行に落ちる。
   閉形式の帰納則は未発見（全称化 ∀a≥8 は引き続き未証明）。

## 方法

- `scripts/extdiag_fast.js`（出版 1555z キットと同一ファイル・sha256 pin）:
  出版 extdiag.js の探索意味論の高速再実装。較正: a=16→17 ステップが
  出版証人と逐語一致（1555z キット output/cal_extdiag_fast_17x17.json）。
- `scripts/chain_driver.sh` が全ステップを再現（各ステップ 6〜100 秒・
  決定的）。a=28→29 ステップの再実行で決定性を確認
  （output/determinism_a29.txt）。
- 各連鎖証人: エンジン内蔵の両述語 C(T,4) 全組検査違反 0
  （witnessVerified=true・quadsScanned 記録）+ 出版独立述語
  `verify_witness.py`（det[[x²+y²,x,y,1]]=0・外接円/直線の行列式実装・
  数論系とは独立）で 23/23 WITNESS-OK（output/verify_witness_29to51.txt）。
- 面解析 `scripts/bbox_faces2.py`: 出版 bbox_faces.py と同一手法
  （dihedral 8ボックス・平行移動自由の埋め込み判定）。baseline は
  出版証人族すべて（83面表・1555z 44面表・extras a=19..40 のボックス
  fit・chain a=18..28 のボックス fit）の最大値。改善面のみ抽出し
  埋め込み証人（面盤面 index）を生成・全件独立検証。
  extras のボックスは出版証人ファイル（K2162 キット）から計算
  （input/extras_boxes.json・a=32 以外はすべて正方形 a×a）。

## エピステミックな区分

- 構成的証人（存在主張）: 連鎖 a=29..51・218面の埋め込み証人。
- 全称定理: なし（∀a≥8 で cap(a,a) ≥ a+7 は未証明・44連続値の観測のみ）。
  埋め込みによる cap(w,b) ≥ T の主張は (w,b) ≥ box の全 (w,b) で
  構成的に有効（平行移動のみ）だが、監査表は w≤29, b≤51 の有限範囲。
- ヒューリスティック/観測: 追加点位置の傾向（最上段偏好）。
- check.py/build.py は未実行（repo checkout なし・慣例開示）。

## ファイル

- scripts/: extdiag_fast.js・verify_witness.py・bbox_faces2.py・chain_driver.sh
- input/: extdiag_28x28_35.json（出版 1555z 証人・seed）・extras_boxes.json
  （K2162 extras a=19..40 の T と dihedral boxes）・published_improved_faces.json
  （出版83面表・byte-exact）・faces_improved_1555z.json（1555z 44面表・byte-exact）
- output/: extdiag_{29..51} 証人23件・verify_witness_29to51.txt（23/23 OK）・
  boxes_29to51.json・faces_improved2.json（218面・証人配列入り）・
  verify_frontier2.json（218件の独立検証結果）・determinism_a29.txt
