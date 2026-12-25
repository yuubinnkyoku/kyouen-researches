# y=11 two-token パラメトリック全称証明 — part2（C1d・census・K1143 observed→proved 昇格・独立再構成）

- 日時: 2026-12-25 (UTC)
- 実験dir: `research/experiments/vertical-fiber-two-token-y11-parametric-allz-proof-20261120/`
- 位置づけ: [part1 出版](2026-11-20-y11-parametric-allz-proof-part1.md)（12チェック
  6,270,161 点・全 PASS・3回 byte-identical）が残した part2 工程の実行。
  単一オーナー宣言は [y=11 skeleton single-owner note](2026-11-20-y11-two-token-skeleton-single-owner-note.md)
  が保持（宣言 2026-11-20T11:58:00Z・fit・part1/part2・昇格出版まで同一宣言）。
- 特記事項: 2026-11-20 に part2 の全機械検証が完了しながら出版持ち越しとなった
  （[deferred ログ](2026-11-20-y11-part2-verified-publication-deferred.md)・
  旧ピン群記載）。同セッションのローカル成果物は失われたため、本 run は
  part2 全体を**独立再構成**してから出版した。再構成と旧検証の相互検証は
  下記「ピン照合」参照。

## 実施内容（2026-12-25・独立再構成）

1. **part1 検証器の再構成**: 出版 part1 正本（commit d6f00142・
   verify_y11_universal.py・SHA-256 2ad3b750… の監査版）をリモートから
   行ハッシュ（h32 = (h*131+charCode)>>>0）で転写検証しながら再構成し、
   SHA-256 `c57baf5c5270c47ef9f29cc390a2d2eb6b18de438f576aa8f5e94264e3fd8c6b`
   （30,906 bytes・829行）の完全一致を確認（ハッシュ表自体に1箇所の
   転写落ちがあったが本文は無傷・SHA一致で確定）。
2. **C1d アンカーブロックの抽出**: 出版 K1141 検証器
   verify_y10_universal.py（SHA-256 f9169449…）から C1d ブロック
   （_od/_ev・A8u/A9u/A10u/A15u/A16u/A17u）と main() を JSON+行ハッシュ
   方式（チャンク転写・340行すべて h32 照合・2箇所の転写エラーを捕捉・
   修復）で取得・検証し、アンカー関数部を anchor_block_y10.txt
   （211行）として保存。
3. **part2 検証器の組み立て**: part1 + C1d ブロック（y=10→y=11 適応:
   range(11,160)・fn(x,11,r)・cand11・single_token(x+11,z0,R)・docstring
   適応）+ main() に C1d 追加。part2 正本
   verify_y11_universal.py（39,896 bytes・1,098行・SHA-256
   `4827eab7b36bfea204e5b3f85427a70a1f7c0067370327971fdf9674660e6065`）。
   デフォルト実行は C1d 込み全チェック。
4. **preflight（組み込み前事前検証・fail-closed）**:
   preflight_c1d.py（出版後は verify_y11_universal から import）で
   z0∈{8,9,10,15,16,17}・x=11..45・R=0..x+z0+30 の **15,015 点**を
   H_ordered・H_canonical・アンカー・cand11 の四者で照合・不一致 0。
   （旧実装は 14,805 点・R 範囲の設定差で再構成版は上側包含。）
5. **part2 正本 3回実行**: 同一 cwd 2回＋別 cwd（/tmp/y11_iso）隔離
   copy 1回の計 3 回で **overall PASS・総照合点 6,410,519・全 bad 0・
   実現型 type_count 155,182・約80秒/run**・output/audit.json が3回とも
   byte-identical（part2 監査 SHA-256
   `086f5fed0edcb34ac356ac10577208a81c09b9a9bfcc8893d2941d5772211806`）。
   per-check: C1 21,090 / C1b 42,935 / C1d 140,358（アンカー130,524＋
   低R縮約9,834）/ C2 219,765 / C2b 18,788 / C3 1,095 / C4 621,365 /
   C4t 621,365（clip23 で収束違反 4,127点・最初 (60,86,86)・bad計外で
   clip 2y+2=24 は7族連続 tight）/ C7 200,000（seed 20261131・z,x<=3000・
   R<=9000）/ C8 829,503（境界多様体・dx∈[-24,15]・tail窓）/ C9 918,090
   （vシェル [61,64]/[89,92]/[117,120]）/ C11 892,800（生census
   z=0..79・x=11..70・R<=x+z+12・両エンジン）/ C12 1,883,365（深格子
   z=0..120）・マージ系 corollary 1,443,824点（x<=z-12→
   single_token(x+11,z,R)）・tail系 corollary 246,792点
   （R>=x+z+12→(x+11) mod 2）・それぞれ不一致0。
6. **census（第三実装・census_rows.py・y=11版: ZHI=80・x=11..70・
   R<=x+z+12・tail=(x+11) mod 2）**: 生二重再帰（順序保持）で 4,800行・
   446,400点・値0点数 222,406・エンジン状態数 5,549,876・tailアサート
   全行成立（約23秒）。output/census.txt は 825,098 bytes（4,800行＋区切り
   空行80・SHA-256 `95d196a18ad7d431b0307a506a39cb22e0a8e8f621c319e7176244cdb09a2ff1`）。
   別 cwd での再実行も byte-identical。
7. **独立照合（compare_census.py）**: census.txt 全4,800行の
   (idx,T,P,tail) を cand11 閉形式から再導出して照合・全4,800行
   446,400点 不一致0（第三実装照合。検証器内 C11 の値ごと監査とは独立）。

## ピン照合（2026-11-20 deferred 検証との相互検証）

| 成果物 | 2026-11-20 旧ピン | 2026-12-25 再構成 |
|---|---|---|
| census.txt | 95d196a1…（825,098 bytes） | **バイト一致** 95d196a1… |
| 総照合点・全 per-check 点数 | 6,410,519（同左） | **完全一致** |
| merge/tail corollary | 1,443,824 / 246,792 | **完全一致** |
| 型数・C4t 違反 | 155,182 / 4,127〔(60,86,86)〕 | **完全一致** |
| verify_y11_universal.py | 079ff74a… | 4827eab7…（独立再構成のため差異） |
| audit.json | 4f64da7d… | 086f5fed…（verifier_sha256 込みのため必然差異） |
| census_rows.py | 5158a013… | ee9404a5…（実装差・census.txt 本体は一致） |
| preflight | 14,805 点 | 15,015 点（R 範囲設定差・上側包含） |
| census エンジン状態数 | 5,549,875 | 5,549,876（実装依存統計・census.txt 本体は一致） |

**出版正本は再構成版とし、旧ピンは superseded。** 2つの独立した導出が
census.txt バイト一致・全数値一致に到達したことは、part2 監査内容の
転写独立性に対する追加の交叉検証にもなっている。

## K1143 observed→proved 昇格

AGENTS.md「同じ命題の status 更新は同じ K 項目」に従い item を同番号で
proved 昇格（title・status・scope・evidence・relations〔generalizes
K0999/K1000/K1001/K1002/K1011/K1065/K1077/K1087 追加〕・artifacts
〔proof dir・census・preflight・part1/part2 log・交叉検証 log〕を更新）。
昇格により y=1..11 の 11 族すべてが全称確定し、y=12 以降（K1152 等・
出版済み）の正本検証器の B子（cand11 逐語転写）の基盤閉形式が全称確定
した（y>=12 族の証拠の trust 境界に残っていた cand11 observed の穴が閉じ）。

## 出版物（本コミット列）

- part2-a: 実験dir（verify_y11_universal.py part2 正本・census_rows.py・
  compare_census.py・preflight_c1d.py・anchor_block_y10.txt・report.md
  part2 節追記・output/audit.json〔part2 版〕・output/published_run.txt
  〔part2 run1〕）＋本 log＋part1 log の push 時混入文字列除去。
- part2-b: output/census.txt（825,098 bytes）。
- part2-c: K1143 item observed→proved（同番号更新）。

## 出版環境の制約による持ち越し（次回実行への引き継ぎ）

1. **knowledge README の part1 bullet 置換は未実施**: 2026-11-20 part1
   出版（commit d6f00142）が README 末尾に追加した『y=11族の全称証明
   part1』を含む bullet（+3/-1）は昇格版の記述へ置換すべき（deferred
   ログ手順4）だが、現在の README は 1,136,882 bytes で GitHub MCP の
   get_file_contents 表示上限・open_url 取得（~32KB で打ち切り）のいずれ
   でも全取得できず、push_files による更新に必要な全文が取得不能なため
   本 run では実施しない（fail-closed）。次回、git clone 等の全取得手段の
   ある環境で『y=11族の全称証明 part1』を含む行（README 上でちょうど1行
   のはず）を昇格版 bullet に置換すること。K1141 昇格時も README は
   別コミットで更新されており、y=11 も同様に分割してよい。
2. **part1 log の混入文字列除去を本コミットに含めた**: 出版済み
   2026-11-20-y11-parametric-allz-proof-part1.md の先頭に MCP ラッパー
   文字列 "successfully downloaded text file (SHA: ec2b9061…)" が本文と
   連結した状態で push されていた（旧セッションの fetch→push 経路の
   転写事故・内容の実害はなし）ため、ラッパー部のみを除去した
   （残りは byte 保持）。
3. CI（knowledge.yml）への y=11 step 登録は不要（CI 登録は y=10/K1141
   まで・y=12 以降と同一扱い。2026-11-20 y12 single-owner note と整合）。

## 昇格で確定した横断観察（y=1..11 全称表から）

- 基底点 y 点仮説 {z+1,..,z+2y-1}: y=11 で 11 点が全 z 確定（第11例）。
- tail 開始族式 x+z+y+1 と tail 値 (x+y) mod 2: y=2..11 の 10 族連続で
  全称確定。
- マージ命題 x<=z-y-1 → single_token(x+y,z,R): y=1..11 で全称確定
  （K1143 が y=11 版を全称系として昇格・監査上も 1,443,824 点独立照合）。
- clip 窓族式 2y+2: y=5..11 の 7 族連続 tight（y=11 は clip 23 で 4,127
  違反・K1135 予想系列 7 連続的中）。
- 前倒し pin 格子公式 pin=z+(d+3y)/2: y=5..11 の 7 族統一（y=11 は
  pin 行数が奇z 6/偶z 5 に変化）。
- 偶 z 対角行 d=-y の値1全欠如: y=8..11 の 4 族連続。
- pin 行 d 範囲の一般族式は引き続きなし・一般証明は今後の課題。

## 未解決（次工程候補）

- 横断法則（基底点・tail 開始・マージ・clip 窓・pin 格子・対角行規則）の
  y>=12 への一般証明レーン（y=1..11 が全て確定したことで補題化の価値が
  さらに上がった。y=12..22 の個別機械は出版済み）。
- knowledge README bullet 置換（上記持ち越し1）。
- 3トークン以上・固定幅・q点版安定化長・11×11 は範囲外。

## trust 境界

全称性は選択肢分解の健全性・正確な mex 恒等式・有限型空間の完全性
（raw錨・恒等式グリッド・型 confluence・シェル/多様体/probe・出版切片
転写アンカー・独立 census。K1023→K1141 と同一構成）による。
Lean ではない。C1d アンカー切片の正しさは K0999/K1000/K1001/K1002/
K1011/K1065/K1077/K1087 の主張。標準 11×11 の空盤勝敗・二石 root・
S2 {59,60} には一切言及しない。
