# claim 2026-12-25 1045z: aut-emxn-odd

- **status: CLOSED**
- session: 2026-12-25 1045z fastlane
- kit: research/experiments/aut-emxn-odd-1045z-20261225/
- K item: K3258-emxn-odd-aut

## claim

K3257 XMIN-GEN の open「最小類交差構造から Aut(E_m×E_n) 上界を
立てられるか」の m 奇・非正方パートを解決する定理パッケージ
THM-ODD-CLASS を出版する。

主要な結果:

1. **THM-ODD-CLASS（全称・紙証明＋機械アンカー）**:
   m ≥ 3 奇・n ≥ 3・n ∉ {m,4} ならば Aut(E_m×E_n) = S_m×S_n。
   証明は 3 補題の組合せ:
   - LEM-A（column coherence）: 列ペア族の star 構造
     I_F((i,j)) = star_j から π は列コヒーレント (ρ_j, τ)。
   - LEM-B（row independence）: m 奇 ⟹ ρ_j ≡ ρ
     （奇パリティ・E_m の S_m 分離・2-集合固定）。
   - タイ最小類は TIE-SIG-OO（(m,m+2)）・TIE-SIG-OE（m,2m）の
     ∧-signature 公式で族分離し、行語のみ最小類は THM-ROW
     （wt-2m の 2-per-row 語は n=4 のときのみ存在）で閉じる。
2. **新確定値（完了法 DFS・有限完全）**:
   - |Aut(E_3×E_4)| = 2304 = 24·4²·3!（full 12-cycle 192 =
     grid 12 + exotic 180）。
   - |Aut(E_5×E_6)| = 86400 = |S_5×S_6|（leak なしを機械確定）。
   - |Aut(E_5×E_4)| = 737280 = 24·4⁴·5!（n=4 leak 家族の新値・
     full 20-cycle 36864）。
   - (3,n) n=3..8 と (6,3) の |Aut|（n≥5 は 6·n! と完全一致・
     K3223/K3254 回帰含む）。
3. **E34-RM**: E_3×E_4 ≅ 穿孔 RM(1,4)（{3}×F_2² を穿孔）で、
   Aut = AGL(4,2) の穿孔コセット安定化子
   (x,y)↦(Ax⊕t_x, Cx⊕Dy⊕t_y)（|stab| = 6·6·16·4 = 2304）と
   集合として一致（stab ⊆ Aut・DFS 全列挙一致・全要素
   (σ,ρ_i) 形を機械確認）。K3256 leak 機構の m=3 実体。
4. **AUT-M4（予想）**: m 奇 ≥3 で |Aut(E_m×E_4)| = 24·4^{m−1}·m!
   （m=3,5 で機械確認・m≥7 は open・転置 G-EMBED 群の 4 倍 =
   列側並進込みの stab 型構造）。
5. **COR-CYC-E3**: E_3×E_n が cyclic ⟺ 3∤n（全称・証明）。
   3∤n 側は witness (i+1,j+1)（gcd(3,n)=1）、3|n 側は
   THM-ODD-CLASS で grid のみ + 型ペア論法
   （Σ_{a,b} gcd(a,b) ≥ 2・3|n≤30 を機械掃引）。K3253 の
   「E_3×E_9 は 27-cycle なし」を全称化。
6. **観測（computed）**: 全 cyclic ケースで #full-cycles = |Aut|/N
   （6 ケースで成立・閉形式は open）。

検証: 単一ファイル検証器（stdlib のみ・決定的・約39秒・
byte-identical 再実行 2 回・meta.elapsed_sec 以外）が
13 checks ALL PASS:
- K3257 XMIN-GEN 回帰 15 対・重量ヒストグラム閉形式 (3,n) n=3..10。
- TIE-SIG 公式 (3,5),(5,7),(7,9),(3,6),(5,10)・転置同型 (6,3),(10,5)。
- 純度掃引 24 対（OO (3,7)..(7,11)・OE (3,8)..(5,14)・
  ROW (5,6)..(9,6)・escape (3,4),(5,4),(7,4)）。
- LEM-B 3 事実（m=3,5,7・m=3 は全ペア直接も）。
- DFS 9 ケース完全決定（extra 追跡語はすべて C 内語のみで
  健全性を明示・(6,3) は colwords+rowpairs）。
- S_m×S_n 包含（生成元 11 対＋小ケース全要素）。
- E34（穿孔RM 語集合一致・stab=Aut 集合一致・full 内訳）。
- CYC-E3 witness 9 ケース＋型ペア掃引。
- pinning 標本 (5,6),(5,7)（混合 ρ_j は全滅・均一のみ保存）。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- THM-ODD-CLASS の全称証明は紙レベル。機械は m=3（n≤8 DFS）・
  (5,4),(5,6) DFS・掃引・標本の有限アンカーであり、
  m≥5・n≥9 個別ケースの直接 DFS は未実施（予言値と無矛盾）。
  有限計算を全称定理として過大主張しない区別を README に明記。
- K番号 K3258 は出版時点の最新 main で空き確認
  （K3258-emxn-odd-aut.md の取得 404・HEAD 3938ede7 は n11 レーン）。

## CLOSE

- 出版コミット: 57b0c958（7ファイル・1コミット・main）。
- fetch-back 照合: 7/7 byte-exact（remote 取得内容 == local 生テキスト・
  文字列完全一致・長さ一致で確認）。
- 検証: ALL PASS・13 checks・決定的（byte-identical 再実行 2 回・
  meta.elapsed_sec 以外）・stdlibのみ・約39秒。
- K番号 K3258 は出版時点の最新 main で空き確認
  （items/K3258-emxn-odd-aut.md の取得 404・claim パスも空き）。
- 並走: 同時間帯の n11 長期レーン（10583/13170）は頻繁にコミットするが
  K番号を使用せず・パス衝突なし（出版直前 HEAD 1c432fbc を確認後 push）。
- セッション途中で実行環境リセット1回（work ツリー再作成で継続・
  成果は全て出版時に保全）。