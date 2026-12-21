# K1445 — 標数2 対角線定理: 4-arc の決定方向数 u(S)=4 の全称不在 (PROOF)

日付: 2026-11-30 / ステータス: 定理D・系1・系2・定理E・対照定理は PROVEN（全称）。
kit: `probe_k1445.js`（決定的 probe・18 checks）、`verify_k1445.py`（独立検証器・13 checks）、
`out/probe_k1445.json`、`out/verify_k1445.json`。
前提: K1442（external 平行四辺形分類）、K1443（チャート方向公式）、K1444（u-スペクトル・補題L）。

## 0. 設定

PG(2,q), q=2^h。H = {P(t)=(t²,t,1)} ∪ {INF=(1,0,0), N=(0,1,0)}（正規形 hyperoval）。
チャート ℓ∞（external / tangent / conic-secant）とチャート点集合 C = H∖ℓ∞。
S ⊆ C を 4 点部分集合（H は arc なので S は自動的に 4-arc = complete quadrangle）。
6 本の secant と ℓ∞ の交点のうち相異なるものの個数が u(S)。
K4 の 3 完全マッチング Mi={ab,cd} 等に対応する「matching 方程式」の成立本数を
#held(S) とすると u(S) = 6 − #held(S)（K1444 §0 と同一の bookkeeping。

## 1. 補題M1: matching 方程式 ⟺ 対角点が ℓ∞ 上 [PROVEN]

S の 3 つの対角点を
D1 = (P_aP_b)∩(P_cP_d), D2 = (P_aP_c)∩(P_bP_d), D3 = (P_aP_d)∩(P_bP_c)
とする（S に INF / N が含まれる場合も同様）。マッチング Mi の 2 辺
（例: P_aP_b と P_cP_d）が ℓ∞ 上で同じ点を切る ⟺ 2 直線の交点 D1 が ℓ∞ 上。
よって **Ei 成立 ⟺ Di ∈ ℓ∞** であり、**#held(S) = #{i : Di ∈ ℓ∞}**。
（S の頂点は ℓ∞ 外なので各 secant ≠ ℓ∞、交点は常にただ一つ。）
機械照合: λ-ラベル一致判定と対角点判定の完全一致（external 全 c、q=8,16;
probe P3・verifier V4、不一致 0）。

## 2. 定理D: 標数2 では対角点は常に共線（対角線）[PROVEN・全称]

**主張**: PG(2,q), q even。任意の 4-arc S の 3 対角点は相異なるかつ共線。

**証明**: 4 点が一般位置 (4-arc) なら、射影変換で標準枠
e1=(1,0,0), e2=(0,1,0), e3=(0,0,1), u=(1,1,1) に写る（枠の射影一意性）。
直接計算:
- (e1e2): Z=0, (e3u): 点 (s,s,s+t) → D1 = (1,1,0)
- (e1e3): Y=0, (e2u): 点 (s,s+t,t) → D2 = (1,0,1)
- (e1u): 点 (r+s,s,s), (e2e3): X=0 → D3 = (0,1,1)
3 点は相異なる。(1,1,0) と (1,0,1) を通る直線は X+Y+Z=0
（char 2 では X−Y−Z = X+Y+Z）で、(0,1,1) は 0+1+1=0 を満たす。∎
（奇標数では X−Y−Z 上に (0,1,1) は乗らない: −2 ≠ 0 → 対照定理。）
射影変換は共線性・相異なる性・「Di ∈ ℓ∞」を保つ。

**帰結（対角線定理）**: 任意の 4-arc S（hyperoval に限らない）と
S を回避する任意の直線 ℓ について
**#held ∈ {0,1,3}**（対角点 D1,D2,D3 は対角線 δ(S) 上にあり、
ℓ と δ(S) の交点は高々 1 点。2 点が ℓ∞ 上なら δ(S)=ℓ∞ で 3 点とも乗る）。
よって **u(S) = 6 − #held ∈ {3,5,6}, u(S)=4 は構造的に不在**。

## 3. 系1: K1444 観察D の全称閉鎖 [PROVEN]

定理D により external chart（に限らず全チャート・全 4-arc）で
u=4 は不在。K1444 の「external u=4 不在 q≤64 EXHAUSTIVE + CONJECTURE」は
**全称定理に昇格**（観察D の閉鎖）。機械再確認:
external 全 c q=8,16・先頭 c q=32 で held2=0・u4=0（probe P3・verifier V3）。

## 4. 系2: 平行四辺形の幾何学的特徴づけ [PROVEN]

**u(S)=3 ⟺ #held=3 ⟺ δ(S)=ℓ∞**。すなわち K1442/K1443 の
chart-parallelogram は「対角線がチャート直線と一致する 4-arc」に他ならない。
機械確認: #held=3 の全事例で δ(S)=ℓ∞（不一致 0; probe P3・verifier V3）。
K1442 分類（h 偶数で 0 個・h 奇数で (q+1)/3 個）と整合:
q=8 全 c で held3=3、q=16 全 c で 0、q=32 先頭 c で 11=(q+1)/3。

## 5. 定理E: external h 偶数の構成的 u=5 witness [PROVEN・全称]

external chart ℓ∞: X+Y+cZ=0 (Tr(c)=1)、h 偶数とする。
**S = {P(0), P(c), INF, N}** とすると #held = 1、すなわち u(S)=5。

**証明**: 補題L の λ-ラベルで (K1444):
E1: λ(P(s),P(t))=∞ ⟺ s+t=1、E2: λ(P(s),INF)=λ(P(t),N) ⟺ s=t²+c、
E3: λ(P(t),INF)=λ(P(s),N) ⟺ t=s²+c。
s=c, t=0 を代入:
- E2: c = 0²+c = c ✓ 成立。
- E1: s+t = c ≠ 1（Tr(1)=h mod 2 = 0 ≠ 1 = Tr(c) なので c≠1）✗。
- E3: 0 = c²+c ⟺ c∈{0,1}（x²+x の根は 0,1）だが c≠0 (Tr), c≠1 ✗。
4 点は相異なる（P(0)≠P(c) は c≠0、有限点は INF/N と常に相異なる）。
よって #held=1 ちょうど → u=5。∎

**帰結**: external h 偶数では u=3 不在 (K1442)・u=4 不在 (定理D)・u=5 存在 (本証明) より
minDet=5、**max_u(4) = q+1−5 = q−4 が全称確定**
（K1444 定理C の external h 偶数セル（有限 q≤64 + CONJECTURE）を閉鎖）。
q=4 も同じ witness で成立（c∈{2,3}∈GF(4) は上の条件をすべて満たす）。
機械確認: h∈{2,4,6,8,10} (q=4..1024) で held=1・q=4 exhaustive で
全 15 4-subset が held=1（probe P8・verifier V8）。
これで **K1441 max_u(4) bookkeeping の全セルが PROVEN** に揃った
（tangent: q−2 / secant: h 偶数 q−2, h 奇数 q−4 / external: h 奇数 q−2, h 偶数 q−4）。

## 6. 対照定理: 奇素数 p では u=4 が実在 [PROVEN (frame) + EXHAUSTIVE]

標準枠の計算（§2）で奇標数では対角点が非共線（古典的な Fano 公理の現れ;
frame では X−Y−Z 上に D3=(0,1,1) が乗らない、−2 mod p ≠ 0）。
よって u=4 を妨げる機構は消える。機械全列挙 (PG(2,p) 全 quadrangle × 全直線):
p=5: 15,500 quadrangle 中 対角点共線 0、u=4 (held=2) 設定 46,500 組。
p=7: 234,612 中 0、703,836 組。witness (p=5): S={e1,e2,e3,(1,1,1)},
ℓ: X+Y+4Z=0。**u=4 不在は標数2の現象そのもの**。

## 7. 補足: external chart ffff の和の恒等式 [PROVEN・全称]

λ-式 (補題L) で ffff の matching 方程式を
E1: (ab+c)(d+e+1) = (de+c)(a+b+1)、E2: (ad+c)(b+e+1) = (be+c)(a+d+1)
と書くと、char 2 で**展開により E1+E2 = (a+e)(b+d)**（他の対も同型）。
E1∧E2 → (a+e)(b+d)=0 → 2 点一致で矛盾、という定理D と独立な代数的導出
（case ffff の #held∈{0,1} の直接説明）。機械: GF(8) 全 32,768 組で恒等式
零逸脱 (verifier V5)、q≤64 ランダム 20000×4 点で零逸脱 (probe P6)。

## 8. 機械検証 (kit)

- probe P1: char 2 q=4..256 ランダム 4-arc 各 3000: 対角点共線 100%・非零 100%。
- P2: ランダム arc+line: held∈{0,1,3}、u=6−#held 完全一致 (q=8..128)。
- P3: external 全 c q=8,16・先頭 c q=32: held2=0・u4=0・case spectra
  (ffff {0,1}, Ifff {0,1}, Nfff {0,1,3}, INff {0,1,3})・u3⟺δ=ℓ∞・
  λ≡対角点・count3=(q+1)/3。
- P5: 奇 p=3,5,7,11: 対角点非共線 100%・held=2 実在。
- P6/V5: ffff 和の恒等式。P7: tangent chart held∈{0,3}・secant∈{0,1,3} の
  対角点による再導出 (q=8..64)。P8/V8: 定理E witness q=4..1024。
- verifier: 完全独立実装 (carry-less 乗算 GF・射影 cross product・p 乗による逆元)。
  V1..V8 13 checks ALL_OK・probe 出力との cell-by-cell 突合。
- 両者 2 走 byte 同一 (probe json sha256 68c35e01…・verify json db26a88c…)。

## 9. 開示 (開発バグ)

1. 探索フェーズの GF(256) exp/log 表で 0x11B (AES 多項式) を使用し α=2 が
  位数 51 で非原始 → q=256 の対角点検査が偽陰性。結合律スポット検査で検出し、
   0x11D に変更 + 原始性 assert を kit に導入 (最終 kit の結果には影響なし)。
2. verifier V8 初版が minDet を min(#held) と実装 (正しくは 6−max(#held))。
   q=4 exhaustive で mn=1 となり検出・修正。
3. verifier V7 初版の JSON キー int/str 不一致で偽 FAIL → 正規化して修正。
4. probe P2 の「held3 必ず出現」check は大 q では希少で偽 FAIL →
   pooled held1 出現に変更。
5. 事前実行: 宣言前に実験・kit 実装・検証を完了済み (K1443/K1444 と同じ
   事前実行開示の前例に従い、事前登録表は宣言 log に記載)。

## 10. 限界・スコープ

- 定理D/E は PG(2,q) 上の全称定理 (標数2 全素数冪・全 4-arc)。hyperoval・
  チャート構造は系の文脈でのみ使用。
- u-ヒストグラム {5,6} 内訳の閉形式 (K1444 残務) は本項では扱わない
  (probe データとして P3 hist を記録)。
- 5 点以上の部分集合への拡張 (対角線の高次類似) は未着手。
- 標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
  全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。

## 11. 関係

- K1444 を閉鎖・精密化: 観察D (external u=4 不在) を全称証明、定理C の
  external h 偶数セル (q−4) を全称確定。定理B の u=4 部分に統一的根拠。
- K1442: 平行四辺形分類に「δ(S)=ℓ∞」という幾何学的特徴づけを付与。
- K1443: チャート理論の背後の標数2機構を分離 (対角線定理はチャート非依存)。
- K1441: max_u(4) bookkeeping 全セル PROVEN 化の最終確認。
