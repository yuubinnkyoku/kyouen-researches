# Claim: DECK-FACTOR直接証明(K3175)・CLASS-ELEM・TDEC相互確認(K3174 PN-deck)・q=41補完・q=47/53抽出 — 0630z 2026-12-24

Status: CLOSED(K3175として出版。キット:
research/experiments/oddq-deck-tclosed-0630z-20261224/、
log: research/log/log-2026-12-24-oddq-deck-tclosed-0630z.md)

高速レーン 0600z継続セッション。0600zノート§6の残課題(f)「deck→t_j
閉形式候補の検証」を合成として解決したが、実行中に並走0540z
セッションが同じ合成をK3174系PN-deckとして出版していたため
(TDEC=PN-deck・相互確認)、本セッションの出版対象は
「デッキ恒等式の直接証明(DECK-FACTOR・任意tripleで普遍)」と
「CLASS-ELEM(離散対数除去)」に絞った(K3175)。さらに(e)「q=41の
照合」とK3162/K3164残課題「q=47/53のE_q抽出」をGF4Liteで達成した。

## 主張(K3175・すべて全称証明)

1. **[PROVED] (CLASS-ELEM)**: x ∈ K* に対し ζ^{class(x)} = x^{q−1}。
   類のゼータ値が離散対数なしで取り出せる。K3174 PN-deckの
   閉形式 t(ℓ)=Tr(m²ζ^{class(W∓2sNu)})/2 に適用すると
   deck→t値写像から離散対数が消える。
2. **[PROVED] (DECK-FACTOR・直接証明)**: 任意のデッキ triple
   (Nu,n,Nv) ∈ GF(q²)³（線由来の制約不要・標数≠2）と s ∈ GF(q) に
   対し、チャート GF(q²)=GF(q)[ω]/(ω²−d) で
   E(W−2sNu) = −8dC²(s²−A²−BC) が**整数多項式恒等式**として成立
   （E(x)=P·N(x)−Re(m²·x̄²)・P=t_j・E(Nu)=−2dC²・
   W=Cn+2ANu・A=−det(Nu,Nv), B=det(Nv,n), C=det(Nu,n)）。
   s²=A²+BC ならデッキ恒等式
   Tr(nn^q−4NuNv^q)=Tr((n²−4NuNv)(W−2sNu)^{q−1}) が従う
   (K3174 PN-deckは線由来デッキのみ・本証明は無条件代数)。
   符号独立性（Eのs依存はs²のみ）とC=0ケース（C²因子・
   m²=Nu(λ²Nu−4Nv)による3行証明も可）は系。
   s ∈ GF(q²)\GF(q) では不成立（probe P2・asym限定スコープの
   代数的確定）。記号証明: prove_deck_identity.py（多変数整数
   多項式の厳密計算で(I)〜(VIb)全て零多項式）。

## TDEC合成(K3174 PN-deckと重複・本セッションではitem化せず)

本セッションで独立に導出・検証した合成(TDEC-a/b: K3171(P5a)/(P5b)
+K3109+K3099+K3111 DISC+CLASS-ELEM・ノート§2)が、実行中に並走の
0540z実行が同じ合成をK3174の系PN-deckとして出版していた。
C≠0/C=0両ケースの公式は完全に同一のため、重複回避として合成自体は
K項目化しない(AGENTS.md・K番号規約)。本キットが追加するのは
(i) CLASS-ELEMによる離散対数除去(PN-deckのζ^{class}形は
離散対数を必要とする)、(ii) q=41等式レベルカバレッジ
(0540zキットはq≤37)、(iii) DECK-FACTORによる独立第2ルート
(恒等式自体は線なしで任意tripleに成立)の相互確認のみ。

## 双璧線への橋拡張(並走セッションと重複・本セッションではitem化せず)

本セッションで独立に導出・検証した(ノート§3: 合成証明+pencil二分法
+DEGT)が、実行中に並走の0630z実行が同じ拡張をK3173のin-place
スコープ更新(commit 6fe8d61b・キット
oddq-pencil-trace-bridge-all-0630z-20261224・BRIDGE-ALL+接線の
pencil側判定+双璧系T1-T4・q≤37で全2q非拡散軌道)として出版した。
彼らのT2は本セッションのDEGT・接線判定/T1はpencil二分法に相当する
ため、重複回避としてK項目は filing しない。本キットが双璧側で
追加するのは q=41 カバレッジ(40双璧軌道・TWINSEC/DEGT等式レベル
ALL PASS・並走キットのq≤37検証の延長)と独立導出ルートの相互確認
のみ。

## 検証(独立実装による照合、証明の一部ではない)

- verify_tdec_twin.py: DISC2/SZ/P5(a)(b)/TDEC=PN-deck閉形式(非対称rep線)+
  BRIDGET/XLAMT/DISCT/CHIT/TWINSEC/DEGT(双璧線全軌道)が
  q∈{5,7,11,13,17,19,23,29,31,37,41}でALL PASS・fails 0。
  退化接線計数は0600zと完全一致。
- verify_asym_bridge.py: q=41の非対称rep線per-class
  XLAM/DISC/BRIDGE/CHI/TAN ALL PASS(21行・882チェック・
  0600zキットのq≤37 coverageへの補完)。
- prove_deck_identity.py: (I)〜(VIb)全て零多項式。
- probe_deck_identity.py/2.py: ランダムデッキでP1/P3成立
  (0失敗)・P2(GF(q²)値のs)は不成立・主因数分解の数値照合
  (q=11・3000/3000)。
- 出力 outputs/。

## q=47 E_q抽出達成(GF4Lite・K3162/K3164残課題を解消)

- gf4_lite.py: GF(q⁴)の4テーブルをarray('i')化(約8分の1)・
  frobeniusテーブルをlog指数演算で構成。q=47で~660MB→~80MB。
  check_gf4lite.py: C1/C2/C3(0400zパイプラインとのfull-pipeline
  一致・time欄除く)がq∈{5,7,11,13}でALL PASS。
- **q=47抽出完了(414s・peak RSS 536MB・0400zのOOM障害を解消)**:
  - det E_47 = 2²³·2719201 ≠ 0 → **U1有限証明書をq≤47に拡大**。
  - **det C_47 = 2719201 = 1649² = 17²·97²**(奇数部平方の継続・
    97はdet C_29=97²の再出現・corank mod 17/97 は各2で
    SNF γ=δ=1649パターンと整合)。
  - **dim ker B = 0・v2(det C) = 0**(CR3等式をq=47に拡大・
    Lemma SNF等式 23=23+0 ✓)。
  - **3|h(h=24)なのに影例外でない**: 3|h不十分性の4例目
    (23,29に続き)。影例外はq≤47で{11,17,41}のまま。
    K3163の必要条件読み(例外⟹3|h)には影響なし。
  - **q=53も抽出完了(734s・peak RSS 817MB)**:
    det E_53 = −2²⁶·3403108807 ≠ 0(**U1有限証明書をq≤53に拡大**)・
    **det C_53 = 3403108807 = 7·17²·1297² = 7·22049²**(奇数部は
    非完全平方・q=29/41と同型の「単一小素数因子」形・17は
    det C_47から再出現)・dim ker B = 0(3|h不十分性の5例目・
    CR3等式も拡大)・**det F_53 = 5866165579982498 ≠ 0**
    (保存データからcprime_full.build_Fでオフライン計算・
    **U2有限証明書をq≤53に拡大**・従来はq=41まで)。

## セッション記録

- 0600zキットの依存3本をmainから取得(sha256一致確認)。
- 重いq(29-41)はsetsid nohupバックグラウンドで分割実行
  (q=37: 147s・q=41: 218s[TDEC/PN-deck照合側]/417s[asym bridge側])。
- q=47抽出はメモリ競合を避けるため検証ジョブ完了後に起動
  (0400zの教訓「extract中は計算を禁止」を遵守。ただし
  GF4LiteのRSS余裕(536MB peak)により軽量プローブは並行可と判明)。
- 並走0630zセッションとの重複(双璧線橋拡張)を出版前に検出し、
  橋拡張のitem化は取りやめた(上記)。
- 次課題: (1) secant側のy値へのDECK-FACTOR型因数分解の探索、
  (2) 次の3|hテストはq=59(h=30)・q=71(h=36)・q=47/53のSNF計算、
  (3) ker B零和3分割(K3163)のt空間構造
  (K3174 PN-deck+CLASS-ELEMで接線錨がデッキ計算可能になった)。
