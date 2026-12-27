# 2026-12-27 fit-body promotion（高速レーン 0245z セッション）

## 選定

最新main確認（K3507出版02:13Z・n11電池が02:50Zまでpush中・並走認識）のうえ、
2トークン族で唯一observedのままのfit正本群（K1258 y=23・K3487-fit y=24・K3488 y=25・
K3489 y=26・K3491 y=27・K3493 y=28）の全称昇格を、長期レーンのy=23全称証明とは別の
短絡ルート（cand_y ≡ bodyFor(y) の恒等証明 + K3502）で完了することに決定。
重複確認: K3502/K3507はcand_yを参照しない（非循環）。長期レーンはC-check電池で
y=23全称を進行中だが、本ルートはbody経由で独立。

## 実行内容

実験 vertical-fiber-fit-body-promotion-20261227:

1. **P1 テキスト恒等**: cand24..28のinT_y/inP_yブロック（B子交差コピー含む20対）が
   K3507検証器のmakeOdd/makeEven内部ブロックとY→リテラル置換後にバイト一致
   （空白正規化後）・ヘルパー(qOdd/odd/bk)全ファイル一致。20/20 IDENTICAL。
2. **P1b wrapper恒等**: cand_y wrapperが正準4行wrapperと一致。blocks+helpers+wrapper
   で全コードが恒等 → y=24..28の恒等は全入力で完全（標本ではない）。
3. **P6 Python↔JS AST恒等** (verify_cand23py_identity.js): cand23.py vs makeOdd(23)を
   言語部分集合パーサで正規化AST比較。qOdd/bk/inT/inP/wrapper全IDENTICAL。
   唯一の等価規則 (d+3Y)//2≡(d+3Y)/2 は%4ガード隣接・発火2回厳密gate。
   改ざん自己試験3種（band下端・pin下限・wrapper swap）検知。
4. **P2 掃引**: y=23..28 dense/merge/deep 計10,060,946点 bad 0。
5. **P3 生エンジンend-to-end**: y=23 box1 183,483点・box2 merge z=48..90 131,150点
   （うちmerge行107,039点・出版box外の新merge行生エンジン証拠）両方bad 0・
   y=24..28小box両方bad 0。ZS=zmax+2（x==y合流のz+1呼び出しのmemo aliasing回避）。
6. **P4 fail-closed改ざん電池**: T1検知760・T2検知380・T3検知6・T5検知799。
   T4 (bandInt境界x+Y-1→x+Y) はbad 0=パリティ遮蔽（小補題として記録）。
7. **P5+Python交差検査** (verify_cand23py_grid.py): cand23.py 225,210点・
   cand20/cand22（proved系統対照）442,812点、全点一致。

## 教訓

- **T3のzmax教訓**: 改ざんprobe grid z<=40では負dのpin行（d=2-Y=-23・初到達z=48）に
  届かずbad 0になる。pin行の改ざんを検知するにはzmax >= y+|d|が必要（zmax=60で検知6）。
  「bad 0=検知不能」ではなく「grid到達性」と「構造的慣性」の切分けを毎回明示すべき。
- **パリティ遮蔽 (T4)**: 奇数YのbandInt上限変更はgrid上全点不活性。奇数YではbandInt
  照合サイトがx偶行のみで境界点off=x+Yが偶条件を通過しないため。実装はどちらの
  境界でも同値（小補題）。
- **AST比較器のelse平坦化**: then枝のreturn完備性を機械検証してからのみ平坦化を
  適用すると、Pythonの明示elseとJSの早期returnが無音で一致する。検証器自体の
  健全性は改ざん自己試験で担保。

## 出版

- K3508（本項・proved）+ K1258/K3487/K3488/K3489/K3491/K3493の6項目昇格
  （observed→proved・git blob SHA照合で現行正本から最小編集）。
- 実験3検証器+report+audit 2件（pygrid dumpはP5で再生成されるため出版対象外）。
- claim-2026-12-27-0245z-fit-body-promotion.md。
- 11×11空盤UNKNOWN不変・verdicts不消費・adoption-pending scratch・
  check.py/build.py未実行（慣例開示）。

## 次回以降

- y=29以降のfitは不要（K3502が全yで閉形式を与える）。fit鎖は本項で役割終了。
- 残る2トークンのopen: 3トークン以上への拡張、固定幅・q点版の安定化長との接続。
- K1249（y=1..20全称機体）とボディの記号一致は有限照合課題に格下げ（K3502で
  ボディ=真理が出たため）。
