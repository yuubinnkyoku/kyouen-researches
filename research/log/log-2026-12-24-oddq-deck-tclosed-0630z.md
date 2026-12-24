# log: oddq DECK-FACTOR直接証明(K3175) + TDEC相互確認(K3174 PN-deck) + q=41/q=47/53 — 0630z fastlane (2026-12-24)

前セッション(0600z、K3173 pencil-trace橋)の継続。0600zノート§6の
残課題から(f)(deck→t_j閉形式)・(d)(双璧線へのBRIDGE拡張)・(e)
(q=41照合)を解決し、その系のデッキ恒等式に直接証明(DECK-FACTOR)を
与え、さらにK3162の残課題だったq=47/53抽出のメモリ障害を
GF4Liteで解決した。

## 1. 開始時の確認

- 最新main: 0600z fastlane(K3173)まで出版済み・丸レーンはK3172。
  次の新規K番号はK3174以降(commit走査で確認)。**出版前に並走0540zが
  K3174(Theorem PN・系PN-deckはdeck→t(ℓ)閉形式そのもの)を出版した
  ことを検出。本セッションが独立導出したTDEC合成と完全に同一内容
  だったため、TDEC合成自体のitem化は取りやめ(相互確認として記録)、
  出版対象を新規内容のみに絞ってK3175として再採番した
  (AGENTS.md再採番規約・自ファイルのみ更新): DECK-FACTOR直接証明
  (任意triple・PN-deckは線由来のみ)+CLASS-ELEM(離散対数除去)+
  P2境界+q=47/53抽出。**
- 0600zノート§6次課題: (b) G[Q][P]文字和評価(√障害物残存・困難)、
  (c) ker B零和3分割のt空間接続(探索的)、(d) 双璧線へのBRIDGE拡張
  (正規化のみの課題)、(e) q=41照合(分割実行)、(f) (P5a) deck→t_j
  閉形式候補の検証。
- 情報価値順に(f)→(d)→(e)と着手し、時間が残ればK3162のq=47抽出
  (ストリーミング抽出器)へ。

## 2. TDEC デッキ→t_j閉形式(K3174 PN-deckと相互確認・item化せず)

0500z §8リード「(P5a)で接線対τ_jがデッキだけから得られる。
t_{τ_j}=t_j(K3109)ならdeck→t値の閉形式候補」を完成させた。
**並走0540zセッションが同じ合成をK3174系PN-deckとして同時出版
していたため、本合成はK項目化せず相互確認として記録する
(重複内容: C≠0/C=0両ケースの閉形式が完全一致。本セッションの
追加価値はCLASS-ELEM・q=41等式レベルカバレッジ・DECK-FACTOR
独立ルート):**

- **CLASS-ELEM補題**: x ∈ K* に対し ζ^{class(x)} = x^{q−1}
  (x = λg_c・λ ∈ GF(q)* の1行証明)。閉形式から離散対数が消える。
- **TDEC(a)** C≠0: t_j = Tr(m²(W∓2sNu)^{q−1})/2。
  合成: K3171 (P5a)〔接線類要素〕→ K3109〔t_P(τ_j)=t_j〕→
  K3099〔t_P(c)=Tr(m²ζ^c)/2〕→ CLASS-ELEM。m² = n²−4NuNvは
  K3111 Lemma DISC。
- **TDEC(b)** C=0: n = λNu(λ ∈ GF(q)・0も可)のとき
  t_j = Tr(m²·Nu^{q−1})/2 = Tr(m²(λ²Nu−4Nv)^{q−1})/2。
  λ²Nu−4Nv ≠ 0はΔ(·)≢0から(全類接線の矛盾)。
- **C=0 ⟺ 退化接線行**: C=0 ⟺ n ∈ GF(q)Nu ⟺ det(n,g_{c₀})=0
  ⟺ K3173 (DEG)の退化接線行。q≤37の17行と完全一致
  (verify_tdec_twin.pyのP5/TDECで数値確認)。
- **系(デッキ恒等式)**: Tr(nn^q−4NuNv^q) =
  Tr((n²−4NuNv)(W−2sNu)^{q−1})(C≠0)。2つのデッキ表現の等式。
  直接証明は§2.5でセッション内に解決。
- 位置づけ: K3109(2350z)と同型の「見落としクロージャー」
  (既存proved項目の合成で閉じる)。U1ルートへの寄与は接線側のみ
  (secant側の√Δ_c障害物は残存)。

## 2.5 デッキ恒等式の直接証明(DECK-FACTOR・K3175の主張)

次リード#1「デッキ恒等式の直接証明」をセッション内で解決した。

- まず構造プローブ(probe_deck_identity.py/2.py)で恒等式が
  **ランダムデッキ**(線由来の制約なし)でも成立することを発見
  (q∈{5,7,11,13,17}・P1は0失敗)。一方でs ∈ GF(q²)\GF(q)では
  不成立(P2・~400反例/q)で、TDECのasym限定スコープが代数的に
  確定された。C=0の両錨もランダムデッキで成立(P3/P3b)。
- 多変数整数多項式の厳密計算(prove_deck_identity.py・辞書式
  モノミアル演算・外部ライブラリなし)で主因数分解恒等式
  **E(W−2sNu) = −8dC²(s²−A²−BC)**(チャートGF(q²)=GF(q)[ω]/(ω²−d)・
  E(x)=P·N(x)−Re(m²·x̄²)・P=t_j)が零多項式であることを確認
  ((I)〜(VIb)全てPASS)。E(Nu)=−2dC²も別途証明。
- 数値交差検証: 主因数分解をs無関係のランダム設定で3000/3000
  (q=11・両辺一般には非零)で確認。
- 系として: (1) デッキ恒等式は任意デッキtriple・標数≠2で無条件
  成立(K3109/K3099/K3171不要・第2独立ルート)、(2) 符号独立性
  (Eのs依存はs²のみ)、(3) C=0ケースはC²因子で即従う
  (m²=Nu(λ²Nu−4Nv)による3行証明もある)、(4) P2の負の結果が
  asymスコープの境界を示す。
- C=0の3行証明: n=λNuならm²=Nu·y(y=λ²Nu−4Nv)なので
  Tr(m²Nu^{q−1})=Tr(y·Nū)=λ²·2N(Nu)−8Re(NvNū)=2P。

## 3. 双璧線への橋拡張(並走セッションと重複・item化せず)

- K3173の証明を再検討すると、LINはKのみの命題・XLAMはLINをN(x)に
  適用したもので線非依存・K3109 Lemma (D)は2350zキットで「全非拡散
  線軌道・正規化基底」に対して純展開証明済み(非対称性は不使用)。
  よってBRIDGE = XLAM + (D)は双璧線でもそのまま成立(合成のみで
  スコープ注記が閉じる・新規計算は不要)。
- **pencil二分法**を定式化: Δ(·)(PG(1,q)上の非退化2次形式)は
  非対称線で双曲型(零点2個=接線対τ_j)・双璧線で楕円型(零点なし)。
  行レベル二分法χ(A²+BC)=±1(K3077 Thm SZ・K3111)のpencil版。
- **DEGT**: 双璧線の退化類c₀ではβ ≠ 0が常に成立
  (双璧線の退化類は決して接線にならない)。
- **出版前に並走0630z実行が同じ拡張をK3173のin-placeスコープ更新
  (commit 6fe8d61b・キットoddq-pencil-trace-bridge-all-0630z-
  20261224・BRIDGE-ALL+接線pencil側判定+T1-T4・q≤37全2q非拡散
  軌道)として出版していることを検出。彼らのT2=本セッションのDEGT・
  接線判定/T1=pencil二分法に相当。重複回避のため橋拡張のitem化は
  取りやめ、ノート§3・README・claimに「独立導出の相互確認+q=41
  カバレッジ拡張」として記録した。**
- 検証: verify_tdec_twin.pyで双璧線全軌道×全類の
  BRIDGET/XLAMT/DISCT/CHIT(等式レベル)+TWINSEC(Δ_c≠0・
  profile∈{0,2}・t(l)∉{t_P(c)})+DEGT+SZ(χ(A²+BC)=−1)を
  q∈{5,...,41}でALL PASS(q=41は40双璧軌道・並走キットq≤37の延長)。

## 4. q=41補完(K3173への追加検証)

- 0600zキットはq≤37で停止(幾何構築が300s窓)。今回はsetsid nohup
  バックグラウンド実行で q=29(87s)・q=31(56s)・q=37(147s)・q=41を
  実行し、verify_tdec_twin(TDEC+双璧)に加えて
  verify_asym_bridge.py(非対称rep線per-class XLAM/DISC/BRIDGE/CHI/TAN)
  でK3173のq=41 coverageを補完。

## 5. GF4Lite低メモリfield(q=47抽出の基盤)

K3162の残課題「q=47,53のE_qデータ」は3回のOOM killで抽出不能
だった(0400zノート§7・RSS≈1.03GB)。原因を分析:

-オリジナルGF4は4テーブル(log/alog/frob1/frob2)をPythonリストで
  保持し、q=47では各q⁴=4.88M要素×約30Bで計~660MB。
- GF4Lite(gf4_lite.py): array('i')化(4B/要素・約8分の1)+
  frobeniusテーブルをlog指数演算で構成(a^q = alog[(log a)q mod (n−1)]・
  値は同一)。log/alog構築時のみ一時的にリスト2本(計~350MB)が
  存在し、変換後に解放。
- 等価性検証(check_gf4lite.py): C1テーブル要素一致・C2演算一致
  (mul/inv/_pow vs _pow_slow)・C3 full-pipeline一致
  (cprime_data.extractのJSON一致・time欄除く)。
  当初C3がq=5,11でFAILしたが原因はextract()のtimeフィールド
  (実行時刻)で、GF4Liteではなく検証側のバグだった。
  time欄を除いて再検証し全q PASS。
- extract_lowmem.py: 0400zパイプライン(cprime_data.extract +
  cprime_core.analyze)をコード変更なしで実行。RSSモニタ付き。

**q=47抽出結果(414s・peak RSS 536MB・outputs/cprime_core_q47.json)**:

- det E_47 = 22810311262208 = 2²³·2719201 ≠ 0 → U1有限証明書を
  q≤47に拡大(K3164の残課題を解消)。
- det C_47 = 2719201 = 1649² = 17²·97²。奇数部平方パターンの継続
  (97², 571², 1059²に続き)。97はdet C_29=97²の再出現。
  corank mod 17 = corank mod 97 = 2でSNF γ=δ=1649パターンと整合。
- dim ker B = 0・v2(det C) = 0: K3162のCR3等式(dim ker B =
  v2(det C))をq=47に拡大。Lemma SNF等式 v2(det E)=(h−1)+dim ker B
  も 23 = 23+0 で成立。
- **q=47は3|h(h=24)にもかかわらず影例外でない**(dim ker B=0)。
  3|h不十分性の4例目(q=23,29に続き)。影例外はq≤47で{11,17,41}の
  まま。K3163の必要条件読み(影例外⟹3|h)には影響なし。
- q=53(h=27・3|h・q≡1 mod 4)も完了(734s・peak RSS 817MB):
  - det E_53 = −228378766106165248 = −2²⁶·3403108807 ≠ 0 →
    **U1有限証明書をq≤53に拡大**。
  - **det C_53 = 3403108807 = 7·17²·1297² = 7·22049²**: 奇数部は
    非完全平方(単一因子7・q=29の5と同型)。17はdet C_47から再出現。
    corank mod 7=1・17=2・1297=2 → SNFは[1²⁵, 22049, 7·22049]型
    (γ≠δ・q=29/41と同じ非ペア型)と整合。
  - dim ker B = 0・v2(det C)=0: CR3等式をq=53に拡大。
    Lemma SNF等式 26=26+0 ✓。**3|h(h=27)なのに影例外でない**
    (不十分性の5例目: 23,29,47,53)。影例外はq≤53で{11,17,41}。
  - **det F_53 = 5866165579982498 ≠ 0**(保存抽出データから
    cprime_full.build_F+厳密Fraction行列式でオフライン計算・
    detF_from_data.py)→ **U2有限証明書をq≤53に拡大**(従来q=41)。

## 6. 障害・運用

- q=41検証(オリジナルGF4・~500MB)とq=47抽出(~450MB)の並行は
  メモリ上限(約1.09GB)を超えるため、検証ジョブ完了後に抽出を起動
  (0400zの教訓「extract中は計算を禁止」を遵守)。
- 重いqはsetsid nohup+ポーリングで分割実行。

## 7. 次課題(次回の優先順位)

1. ~~デッキ恒等式の直接証明~~ → セッション内で解決(§2.5 DECK-FACTOR)。
   follow-up: secant側のy値(P3の√Δ_c)に同型の因数分解恒等式が
   あるか(Eの因数分解構造が新しい把手)。
2. ~~q=53の結果確定~~ → セッション内で完了(§5: U1/U2証明書を
   q≤53に拡大・dim ker B=0・3|h不十分性の5例目)。次の3|hテストは
   q=59(h=30)・q=71(h=36)。q=47/53のSNF直接計算(corankからは
   [1^21,1649,1649]/[1^25,22049,154343]型と整合済み)も残課題。
3. ker B零和3分割(K3163・q=11,17,41)のt空間構造: PN-deck+CLASS-ELEMで
   (t_j, τ_j)がデッキから計算可能になったので、正準3分割の
   ブロックがt値データのどういう構造に対応するか調査。
4. G[Q][P]文字和評価(√(t_j−t_P(c))のj和)は依然として最難関。

## 8. push記録

- 出版方式: main直接push(branch/PRなし・本コミット一括)。
- push前に最新mainを再取得(commit走査)し、K3174が並走0540zにより
  使用済み(Theorem PN)であることを確認。TDEC合成はK3174系PN-deckと
  完全同一のためitem化を取りやめ、新規内容(DECK-FACTOR直接証明+
  CLASS-ELEM+P2境界)のみをK3175として出版(AGENTS.md再採番規約)。
- 出版ファイル: キット research/experiments/oddq-deck-tclosed-0630z-
  20261224/(README・MANIFEST-sha256・MANIFEST-dependencies.txt・
  notes/notes-0630z.md・scripts 9本・outputs 10本) +
  research/knowledge/items/K3175-oddq-deck-factor-direct-proof.md(新規) +
  K3162/K3163/K3164更新item(同名パス上書き) +
  research/claims/2026-12-24-0630z-oddq-deck-tclosed.md +
  本log。
- push後のfetch-back検証: get_file_contentsで読み戻し・sha256比較を
  実施(結果は本文追記または次回セッションで記録)。
