# 実行記録: SIGMA-ZERO同値 (SZ)・ODD-MIRROR (OM)・個数等価形 (0845z fast lane, 2026-12-27)

## 選定

K3521 出版 (コミット2完了・fetch-back 14/14) 後、記録済み第2ターゲット
(sigma avoid-1 ⟺ tau 遠方 1 回避) に着手。まず偶奇構造の一般仮説
(PARITY-DEEP: s偶の深い行は遠方で偶数値のみ) を走査 → **反例** (s=4 (3,1) z=0 R=4 で
値1など・浅い行に1/3が出現) で棄却。行の深さ別censusで「残るクラス (s偶・ones=1) の
行s-2遠方は一様0・行s-3は{0,2}・行s-4は{0,1}」を確認 (explore4)。

## 経緯

1. **2項mex公式の独立再発見 → 重複確認**: 1-free の pre-merge 行が
   H(t;Y;σ)=mex{v(σ-1,σ,t-1), 1⊕H(t-1;Y;σ-1)} (A子=MERGE-GENERALで明示・B子なし・
   C子) に落ち、場合分けで far-2 形式 (逸脱は遠方の2のみ・位置は行σ-1の値で特徴付け)
   を導出したが、**これは K3511 定理R (ROW-RECURSION)・定理F (FAR-ZONE) として
   すでに出版済み**だった (34,119点の機械確認後にK3511 itemを取得して判明)。
   出版前に既存itemのalias精読で重複を防ぐ教訓 (今回は出版前に判明し無害)。
2. **SZの発見**: K3511-F・OE・PM-EXACT がすべて proved になったことで、
   sigma(R)=mex{A,B,1⊕tau} の A≠0・B≠0 が閉じ、mex=0 ⟺ tau(R-1)≠1 が
   組み立てで証明できることに気づいた (K3521 §5.5 は3条件のまま記録してあった)。
   さらに B子の ones>=2 ルート (PM-EXACT) と全1族 (A子欠如) も同じ議論で閉じる
   ため **SZ は has-1 全族で全称成立**。
3. **OM**: s奇の HR 崩壊の A子・B子が t>=s+2 でともに0になることを確認し
   rho=mex{0,1⊕sigma} を導出。機械確認 (9,636点 bad 0) で確定。
   K3521 §5.5 の「非一様点=sigma=1の発生」は値の誤記載 (実際は sigma=0 の点=
   C子1⊕sigma=1の発生点) であることを実測で確認 (report §5 に明記)。
4. **例外の全1族局在**: sigma=2 (s偶) と rho=2 (s奇) の全発生点を列挙したところ
   **すべて全1族** (R=s+3 / t=s+2)。K3521 P6 の9点の9点目は s=20 spot の全1族と
   整合。tau-avoid-1 が非全1族で s<=18 完全成立 (SZ 経由) することで、
   K3521 の rem-class s=6..14 census を大幅拡張。
5. **個数等価形**: K3511-F を個数に読み替え、367族で直接個数と0不一致。
   ZSTAR-2M+K3512 ⟹ 混合族個数規則の条件付き命題を追加 (K3513 alias に
   同一含意の明示がないことを確認済み)。

## 検証

verify.js 53,094点 bad 0 (S1 14,794 / S2 14,794 / O1 9,636 / O2 9,636 / C1 367族 /
A1 2,427)・TAMPL 5種全検知 (1,629/5/121/5/927)・独立Python 3,566点 bad 0・
audit.json 2回実行 byte-identical (fa8c5984a9a667c4...)。
engine.js/vtoken.js/cf.js は出版ピンと sha256 一致 (865b2f71/0be18a3d/cc006de0)。

## 教訓

- 既存定理の「条件付き」ラベルは前提の証明状況とセットで再評価する (HR・F は
  PM-EXACT/MERGE-GENERAL の全称証明で無条件化されていた)。
- 新構造の候補は出版前に該当itemのalias全文と照合する (今回はK3511 R/Fを再発見。
  34,119点の確認コストは無駄になったが出版前検出で被害ゼロ)。
- 例外点の列挙 (どこで壊れるか) は構造予想より情報価値が高い: 全1族のみ、
  という結果が K3514 の「band境界類=全1族」と一致し次課題を絞った。

## 次課題

1. 非全1族・s偶: tau(R)≠1 (R>=s-1) の全称証明 (K3515/K3516 band-edge・START RULE)。
   成立で sigma≡0・rho≡0 が全称 proved (SZ+均一式)。
2. 非全1族・s奇: sigma(u)≠0 (u>=s+1) の全称証明 (OM 経由で rho≡1)。
3. 全等族の個数規則 (ZSTAR不覆盖)・K3516 START RULE の全称化。
4. 11×11 空盤への接続は本線の範囲外 (UNKNOWN不変・verdicts不消費)。

## 定型

11×11 空盤・二石 root は UNKNOWN のまま。verdicts 不消費・全 row adoption-pending。
WIN/LOSS adjudication は chain owner 専権。check.py/build.py 未実行 (慣例開示)。
