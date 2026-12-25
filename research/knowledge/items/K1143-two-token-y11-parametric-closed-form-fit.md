---
id: K1143
title: 2トークン残余ゲーム y=11族のパラメトリック閉形式の全称証明（全z>=0・全x>=11・全R>=0）
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [two-token y=11 parametric all-z universal proof, P11, cand11 fitting and box-out spot verification (fitting stage)]
relations:
- type: depends_on
  target: K0832
  note: 残余ゲームHの定義・Theorem T・単一トークン閉形式のraw anchor・マージ行回帰に使用する
- type: depends_on
  target: K1141
  note: B子（y=10子）の評価にy=10パラメトリック全z全称閉形式cand10を使用する（x=11合流子(10,11)≡(11,10)も同一）。cand10は出版検証器verify_y10_universal.py（SHA-256 f9169449...）からの逐語転写。B子にy=10全称閉形式を使う初の族
- type: extends
  target: K1138
  note: y=9族（y奇型）の族法則（値1無限帯・tailがx偶の行・pin d≡y mod 4・偶z対角行の値1全欠如）をy=11が引き継ぎ、2トークン族の系列観察を11族目に延長した
- type: generalizes
  target: K0999
  note: z=8・y>=9境界切片のy=11行は本項の特殊例である（転写アンカーA8uとして照合）
- type: generalizes
  target: K1000
  note: z=8・y>=9一様全Grundy分類のy=11行は本項の特殊例（転写アンカーA8uとして照合）
- type: generalizes
  target: K1001
  note: z=9・y>=9一様全Grundy分類のy=11行は本項の特殊例（転写アンカーA9uとして照合）
- type: generalizes
  target: K1002
  note: z=10・y>=6一様Grundy候補のy=11行は本項の特殊例（転写アンカーA10uとして照合）
- type: generalizes
  target: K1011
  note: z=10・y>=9一様全Grundy分類（K1002候補の証明範囲）のy=11行は特殊例（転写アンカーA10uとして照合）
- type: generalizes
  target: K1065
  note: z=15・y>=6族のy=11行は本項の特殊例（published closed formを転写アンカーA15uとして照合）
- type: generalizes
  target: K1077
  note: z=16・y>=6族のy=11行は特殊例（転写アンカーA16uとして照合）
- type: generalizes
  target: K1087
  note: z=17・y>=6族のy=11行は特殊例（転写アンカーA17uとして照合）
artifacts:
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-proof-20261120/report.md
  role: proof
  note: z偶奇別T/Pパラメトリック集合表による全称定理と、マージ系（対角線下・y=11の全称昇格でマージ命題はy=1..11確定）・選択肢分解・恒等式・型機械（clip 2y+2=24の±24/±25がtight、7族連続tight（y=5:12,...,y=10:22,y=11:24）・K1135予想系列6連続的中）による証明構成、part2 published切片転写アンカーC1d（z=8/9/10/15/16/17のy=11特殊化・組み込み前生両エンジン事前検証・低R縮約R<=z+6のy=11行照合）、独立census・第三実装照合、tail開始式x+z+y+1のy=2..11確定、基底点11点・pin格子公式pin=z+(d+3y)/2のy=5..11統一・対角行格子規則の横断観察、2026-11-20 deferred検証と2026-12-25独立再構成の相互検証注記
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-proof-20261120/verify_y11_universal.py
  role: verifier
  note: 13機械チェック（C1/C1b/C1d/C2/C2b/C3/C4/C4t/C7/C8/C9/C11/C12）6,410,519照合点（マージ系1,443,824点・tail系246,792点）・不一致0・実現型type_count 155,182・3回実行（同一cwd 2回＋別cwd隔離copy 1回）でaudit.json byte-identical、純Python約80秒、seed 20261131、part2正本SHA-256 4827eab7...
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-proof-20261120/census_rows.py
  role: verifier
  note: z=0..79・x=11..70・R<=x+z+12の生二重再帰センサス、446,400点（4,800行）・エンジン状態数5,549,876・値0点数222,406・tailアサート全行成立・約23秒
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-proof-20261120/compare_census.py
  role: verifier
  note: census.txt全4,800行をcand11閉形式から独立再導出して照合する第三実装（446,400点・不一致0）
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-proof-20261120/preflight_c1d.py
  role: verifier
  note: C1dアンカーブロック（anchor_block_y10.txt・出版K1141検証器から行ハッシュ照合抽出・211行）組み込み前の生両エンジン事前検証（z0∈{8,9,10,15,16,17}・x=11..45・R=0..x+z0+30の15,015点・四者一致・不一致0）
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-proof-20261120/anchor_block_y10.txt
  role: data
  note: 出版K1141検証器から抽出したA8u/A9u/A10u/A15u/A16u/A17u転写アンカーブロック正本（行ハッシュ検証済み）
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-proof-20261120/output/audit.json
  role: data
  note: 検証器の決定論的監査出力（固定seed・ソート済みキー・part2監査SHA-256 086f5fed...・verifier_sha256込み）
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-proof-20261120/output/census.txt
  role: data
  note: センサスの決定論的行表出力4,800行＋空行80（825,098 bytes・SHA-256 95d196a1...・2026-11-20 deferred検証のピンとバイト一致）
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-proof-20261120/output/published_run.txt
  role: data
  note: part2版run1の標準出力抄録（786 bytes・per-check点数・merge/tail corollary・C4t tightness）
- path: research/log/2026-11-20-y11-parametric-allz-proof-part1.md
  role: log
  note: part1（12チェック6,270,161点全PASS・3回byte-identical・監査SHA-256 2ad3b750...・検証器SHA-256 c57baf5c...・採番衝突K1143→K1145の解消記録）
- path: research/log/2026-12-25-y11-parametric-allz-proof-part2.md
  role: log
  note: part2（2026-11-20検証の独立再構成・転写検証方式・ピン照合・3回byte-identical・K1143 observed→proved昇格・出版記録）
- path: research/log/2026-11-20-y11-part2-verified-publication-deferred.md
  role: log
  note: 2026-11-20のpart2検証完了・出版持ち越し記録（旧ピン群・再構成の相互検証相手）
- path: research/log/2026-11-20-y11-two-token-skeleton-single-owner-note.md
  role: log
  note: 単一オーナー宣言ノート（宣言2026-11-20T11:58:00Z・commit ed778278・fit・part1/part2・昇格出版の全工程を保持）
- path: research/log/2026-11-20-y11-fit-independent-cross-verification.md
  role: log
  note: 並走レーンによる出版cand11への独立交叉検証（probe全点一致＋追加31,488点のbox外spot bad 0・第2実装の意味同一性）
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-fit-20261120/report.md
  role: data
  note: cand11のz偶奇別T/P集合表全文（S=x+11偶奇反転のy奇型・奇z 6行/偶z 5行のpin格子・偶z対角行の値1全欠如4族連続・最終pin行d=yのI[2y+z+1)型・band下端2y+2=24・y=10全称表との構造同一性観察）とfitting段階の検証規模の記録
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-fit-20261120/cand11.py
  role: verifier
  note: 閉形式の正本cand11（in_T11値2表・in_P11値1表・Y=11）とprobe全点照合（70,680点・mismatch 0・SHA-256 8a083400...）。正本検証器は本ファイルを逐語転写する
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-fit-20261120/probe_y11.py
  role: verifier
  note: 生二重再帰probe（z=0..30・x=11..z+27・R<=x+z+26・992行・70,680点・SHA-256 ef40fae8...）
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-fit-20261120/spot_y11.py
  role: verifier
  note: box外spot 28,238点bad 0＋merge回帰26,015比較不一致0＋tail raw回帰84点0（SHA-256 07ed055b...）
- path: research/experiments/vertical-fiber-two-token-y11-parametric-allz-fit-20261120/output/audit.json
  role: data
  note: probe・spot・merge・tailの監査数値とSHA-256・再生コマンド
- path: research/log/2026-11-20-two-token-y11-parametric-fit.md
  role: log
  note: fit段階の宣言確認・全行構造抽出の経緯（初稿一発一致）・出版記録
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族X=(x,11)、全z>=0・全x>=11・全R>=0。
  HのGrundy値0/1/2をz偶奇別のパラメトリックT/P集合表（閉形式cand11）で
  完全分類する。K0999/K1000（z=8）・K1001（z=9）・K1002/K1011（z=10）の
  y=11行とK1065/K1077/K1087（z=15,16,17のy>=6族）のy=11行は本項の特殊例
  であり、z>=18のy=11行も主張に含まれる（以後のy=11スライス出版は不要）。
  系としてx<=z-12（S=x+11<z-1）の全R行が単一トークン値
  single_token(x+11,z,R)に一致するマージ命題のy=11版が全称に昇格する
  （マージ命題はy=1..11で全称確定）。tail R>=x+z+12=(x+z+y+1)の
  (x+11) mod 2も全称に含む。y=12族以降の正本検証器（K1152等）のB子は
  cand11の逐語転写であり、本項の全称証明はそれらの機械のB子基盤を
  確定させる。
evidence: >-
  証明はK1023/K1099/K1104/K1112/K1126/K1127/K1131/K1135/K1138/K1141と
  同型の3部構成。(1) 選択肢分解：A子=H(R-1;(x-1,11);z)（x>=11）、
  B子=K1141のy=10全称閉形式cand10、C子=1 xor cand11(z-1,x,R-1)。
  x=11では2つのトークン減少手が同一多重集合(10,11)≡(11,10)子に合流し
  A≡B=cand10(z,11,R-1)のz行x=11になる。分解が素再帰の選択肢値集合と
  一致することをraw二重再帰で錨止めする（C3・1,095点）。単一トークン
  閉形式・y=10子・x=11合流子もraw錨（C1b・42,935点）。cand10は出版
  検証器（K1141・SHA-256 f9169449...）からの逐語転写。(2) 恒等式：
  cand11(z,x,R)=mex{A,B,C}（子は閉形式評価・Cはz外帰納）がR帰納の
  本体で、z=0..48×x=11..56×R<=x+z+40の219,765点（マージ・tail系込み）、
  深部tail z∈{60,72,84,96,108,120,240,400}の18,788点、
  z=0..120×x=11..120×R<=x+z+16の1,883,365点で直接照合。(3) 型機械：
  型=(x==11,z==0,z%2,x%2,R%2,6差分族w0..w5の±24窓±25番兵)、自由座標
  (v0,v1,v3)=±60ボックスで実現型（全走型）type_count 155,182個
  （C4ボックス内150,083型＋シェル・多様体・probe・深掃引で追加実現した型を
  含む）を完全列挙し、型内confluenceと証人恒等式を
  機械検証（621,365点・identity_bad 0・confluence_bad 0）。clip窓は
  2y+2=24の±24/±25がtight（clip 23では収束違反4,127件〔identity不変〕・
  初違反(z=60,x=86,R=86)・中間帯下端R-z=2y+2=24が番兵24と衝突する型。
  族式候補2y+2はy=5..11と7族連続tight・K1135予想系列6連続的中）。
  ボックス外新規型ゼロをv空間シェル掃引918,090点
  （|v|∈[61,64]∪[89,92]∪[117,120]）、境界多様体829,503点
  （z∈{0..5,29..31,59..61,299..301,999..1001,2999,3000}・dx∈[-24,15]・
  tail窓[x+z+12,x+z+14]明示照合）、seeded遠方probe 200,000点
  （z,x<=3000・R<=9000・seed 20261131・tail境界x+z+12を跨ぐ窓）で確認。
  既出版のz=8（K0999/K1000）・z=9（K1001）・z=10（K1002/K1011）・
  z=15/16/17（K1065/K1077/K1087）を転写しy=11特殊化を照合
  （C1d・140,358点=アンカー130,524点〔x=11..159・R<=x+61〕＋低R単一
  トークン縮約R<=z+6のy=11行9,834点〔z=15,16,17でR<=21,22,23〕・
  不一致0）。アンカー組み込み前にy=11行を生両エンジンで事前検証
  （preflight_c1d.py・z0∈{8,9,10,15,16,17}・x=11..45・R=0..x+z0+30の
  15,015点でH_ordered/H_canonical/アンカー/cand11四者一致）。生エンジン
  直接照合C1がz=0..14・x=11..29・R<=x+z+46の21,090点、深z生census
  アンカーC11がz=0..79・x=11..70・R<=x+z+12の892,800点（両エンジン・
  cache clearエンジン間）。監査計6,410,519照合点（マージ系1,443,824点・
  tail系246,792点・それぞれ不一致0）・全チェック不一致0・同一cwd 2回＋
  別cwd隔離copy 1回の計3回実行でaudit.json byte-identical
  （SHA-256 086f5fed...）。加えてcensus_rows.pyがz=0..79・x=11..70・
  R<=x+z+12の446,400点（4,800行）で生tuple二重再帰の行構造
  （Thue-Morse指数・T・P・tail）を抽出しtailアサートR>=x+z+12の
  (x+11) mod 2が全行成立、エンジン状態数5,549,876、値0点数222,406、
  census.txtはcompare_census.pyによる閉形式からの独立再導出照合で
  446,400点不一致0（第三実装）。有限監査は転写・実装照合であり、
  全称性は選択肢分解の健全性・正確なmex恒等式・有限型空間の完全性
  （K1023/K1099/K1104/K1112/K1126/K1127/K1131/K1135/K1138/K1141と同一
  trust境界）による。
---

## 命題・範囲

すべての z>=0、x>=11、R>=0 に対して H(R;(x,11);z)=cand11(z,x,R) が成り立つ。
cand11 は z 偶奇別のパラメトリック T/P 集合表（proof 実験dir の report.md に
全文掲載・fit 実験dirの cand11.py が正本）で、y=11 は y 奇族（y=9 と同型）で
S=x+11 の偶奇は x と反転する。値2位置はマージ行 O[1, q_odd(x+11)]（x<=z-12）、
対角行 d=-11 の cap z+y-[z≡y (mod 2)]（奇z z+10/偶z z+11）・前倒しpin格子行
（奇z d≡3 (mod 4) 6行 d∈{-9,..,11}→pin z+12..z+22・偶z d≡1 (mod 4) 5行
d∈{-7,..,9}→pin z+13..z+21・pin=z+(d+33)/2）、掃引行 d=12 の帯
O[2y+z, x+z+y]（奇z偶offset）/O[2y+z+1, x+z+y]（偶z奇offset）、定常pin
{z+22}（奇z）/{z+23}（偶z）（2y+z／2y+z+1）に整理される。値1位置は基底点
{z+1,z+3,...,z+21} の 11 点（y 点仮説の全z確定・y=1..11 連続 11 例）、
中間帯 O_z[z+24, x+z+11]（下端 z+2y+2=24）、無限帯・tail は偶数 x 行
（y 奇族・y=9 と同じ型）。tail R>=x+z+12=(x+z+y+1) の (x+11) mod 2 も
全称に含む。z=0..10 でも例外行なし。奇 z の全行の base rank は
k(d)=floor((d+34)/4) の単一式で統一され（y=10 にあった最終 th 行の飽和が
ない）、偶 z は base 行が同一式・I 帯行が k(d)=floor((d+32)/4) の別式。
偶 z の対角行（d=-11）は値1を一切持たない（y=8/9/10 に続き4族連続）。

## マージ系（対角線下・y=11 の全称昇格）

x<=z-12（S=x+11<z-1）の全行で H(R;(x,11);z)=single_token(x+11,z,R)
（全R）。行全体が z 非依存になる。K1101 が y∈{1,2} で全称証明し、
y=3..10 が K1104/K1112/K1126/K1127/K1131/K1135/K1138/K1141 で全称昇格済みの
マージ命題の y=11 版が本項の閉形式から系として全称に昇格した（監査上も
1,443,824 点で独立照合・不一致 0）。これでマージ命題は y=1..11 で
全称確定した。y=11 では S=x+11 の偶奇が x と反転するため、値1無限帯は
x 偶の行（y 奇型・マージ行では x 偶のみ I[x+12,∞)）。

## 出版切片との関係

y=11 行を含む固定z切片 K0999/K1000（z=8・y>=9）・K1001（z=9・y>=9）・
K1002/K1011（z=10）と z=15,16,17 の y>=6 一様族 K1065/K1077/K1087 の
y=11 行は本項の特殊例である。これらの published closed form
（uniform (x,y,r) 形）は検証器に転写して y=11 特殊化と全点一致を確認した
（C1d・140,358点・組み込み前の生両エンジン事前検証15,015点込みで
不一致0）・低R単一トークン縮約 R<=z+6 の y=11 行も直接照合（z=15,16,17
で R<=21,22,23・不一致 0）。z>=18 の y=11 行は本項が直接分類するため、
z=18,y=11 切片を含む以後の y=11 スライス出版は不要。z<=14 の y=11 行は
C1 の raw 直接照合と C11 生censusアンカー（z=0..79）に含まれる。

## y=12 以降の機械の B子基盤

y=12 族の正本検証器（K1152・出版済み）の B子は cand11 の逐語転写であり、
y=13 以降（y=12..22 が出版済み）も B子連鎖を通じて cand11 に依存する。
これらの機械は cand11 を「y=11 の正しい閉形式」として仮定して
構成・監査されていたため、本項の全称証明により B子基盤が確定した
（K1143 が observed の間に出版された y>=12 族の証拠の trust 境界は
本項で閉じられた）。

## 導かれる構造（y=2..11 全称表からの横断観察）

- 値1基底点 y 点仮説 {z+1,..,z+2y-1} が y=11 で全 z>=0 確定（y=1..11 で
  連続 11 例。y>=12 は予想）。
- tail 開始式 x+z+y+1 が y=2..11 の 10 族連続で全称確定。tail 値
  (x+y) mod 2 も 10 族連続（y 奇で値1無限帯が偶数x行・y 偶で奇数x行）。
- マージ行の境界 x<=z-y-1 が y=1..11 の 11 族で確定（y=11: x<=z-12）。
  マージ命題（K1101）は y=1..11 で全称確定。
- 掃引行 x=z+y+1・帯 O_z[2y+z, x+z+y]（y=11: 掃引行 d=12・offset基準）・
  中間帯下端 z+2y+2（y=11: z+24）・定常pin 2y+z（奇z）/2y+z+1（偶z）は
  族式どおり（y=11: {z+22}/{z+23}）。
- 前倒しpin格子公式 pin=z+(d+3y)/2〔pin行の(x-y)+z≡2 mod 4・pin行のdは
  d≡y (mod 4)（奇z）・d≡y+2 (mod 4)（偶z）〕が y=5..11 の 7 族で統一。
  pin 行数は奇z 6/偶z 5（y=10 の 5/5 と異なる）。pin 行 d 範囲の一般族式は
  なく、一般証明は今後の課題。
- 対角行上端格子規則 cap=z+y-[z≡y (mod 2)] が y=11 の全 z で成立
  （y=2..11 の 10 族の全称表で全 z 一致。y>=12 は予想）。
- 型機械の clip 窓は K1135 出版時の予想系列どおり ±24/±25（2y+2）が
  tight に確定（clip 23 では中間帯下端 R-z=2y+2=24 が番兵 24 と衝突して
  confluence 違反 4,127 件〔identity は不変〕。族式候補 2y+2 は
  y=5..11 と 7 族連続 tight・予想 6 連続的中）。
- pin 行の追加値1点 2y+z+1：y=11 奇z の最終 pin 行（d=11）の
  I[2y+z+1) 型（z+23=2y+z+1 追加）は y=6/8/9/10 と同じ最終 pin 行
  パターン（5 族連続）。
- 偶 z 対角行の値1全欠如が y=8..11 の 4 族連続。

これらの横断法則は y=2..11 の全称表からの観察であり、y>=12 での
成立を含意しない。

## fitting 段階から全称証明までの経緯（observed → proved）

本項は 2026-11-20 に fitting（probe box 70,680 点＋box 外 spot 28,238 点＋
merge/tail 回帰・合計 125,017 点比較・不一致 0）として status observed で
出版された後、同日に正本監査 part1（12チェック 6,270,161 照合点・3回
byte-identical・出版 commit d6f00142）まで進んだ。part2（C1d+census）は
2026-11-20 に検証完了したが出版持ち越しとなり（deferred ログ・旧ピンは
検証器 079ff74a...・census_rows.py 5158a013...・crosscheck_census.py
772540fa...・preflight_c1d.py 02b16c05...・audit.json 4f64da7d...）、
同セッションのローカル成果物は失われた。2026-12-25 に part2 を独立再構成
した（part1 検証器は出版正本から行ハッシュ転写検証で再構成・SHA-256
c57baf5c... 完全一致、C1d アンカーブロックは出版 K1141 検証器から行
ハッシュ方式で抽出・検証）。再構成版は census.txt が旧ピンとバイト一致
（SHA-256 95d196a1...）し全監査数値（総照合点 6,410,519・全 per-check
点数・merge 1,443,824/tail 246,792・型数 155,182・C4t 違反 4,127〔初違反
(60,86,86)〕）が deferred ログ記載値と完全一致したため、2026-11-20
検証と相互検証された。出版正本は再構成版（検証器 SHA-256 4827eab7...・
監査 SHA-256 086f5fed...）とし、旧ピンは superseded（AGENTS.md
「同じ命題の status や証拠の更新は同じ K 項目」・新規採番なし）。
fitting 段階の生probe・構造抽出の実測事実（S=x+11 偶奇反転・奇z base rank
単一式・pin 行 6/5）は閉形式にそのまま含まれ、正本監査で全 z・全 x・全 R
で確定した。

## 現在の根拠と限界

全称性は (i) 選択肢分解の健全性（raw錨）・(ii) 正確な mex 恒等式の有限
グリッド照合と型ごとの機械検査・(iii) 実現型空間の有限性（ボックス完全
列挙＋シェル・多様体・遠方probe・深掃引で新規型ゼロ）に基づく。
K1023/K1099/K1104/K1112/K1126/K1127/K1131/K1135/K1138/K1141 と同一の
trust 境界にあり、Lean 形式化ではない。H の定義は K0832、B子の評価は
K1141（さらに K1138..K1023）に、C1d アンカー切片の正しさは
K0999/K1000/K1001/K1002/K1011/K1065/K1077/K1087 に依存する。y>=12 族の
横断法則の一般証明、基底点 y 点仮説と前倒しpin格子公式・対角行格子規則・
clip 窓一般式の一般証明、pin 行 d 範囲の族式化、低R単一トークン縮約
R<=z+6 の全 z 一般化、3トークン以上、固定幅・q点版安定化長、11×11 は
範囲外。REFUTED-D10 型の実験とは異なり LOSS 証明を含まず、標準 11×11
盤面の各種パラメータの値は本項では UNKNOWN のまま。
