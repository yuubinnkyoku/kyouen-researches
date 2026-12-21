# five-row-q7-band-closure-35-157-20261115

IN FLIGHT (claim) — 高速レーン。(5,7) の現在の境界は **19 ≤ M_{5,7} ≤ 158**
（下界 19: K0332 の 5×18・29石・occupancy (5,6,6,6,6) 欠損極大証人・最小不在幅 19 は
K0738–K0759 の 5×19 全 occupancy クラス完全列挙で確定。上界 158: K0332 の同和弦
energy + Melchior による全称証明・SAT に依らない）。witness-free 幅集合は
{19,...,34}（K0738–K0759・K0816・K0821・K0834–K0847 の class-split / 完全列挙）に
**5x35 = K0849（five-row-q7-m35-class-split-20261115・63 deciding instances 全 UNSAT）**
を加えた {19,...,35}（鋭い形は M = 19 または ≥ 37）。本実験は残る帯
**m=35..157（123幅）** を掃引し、**M_{5,7} の完全決着**を狙う
（全幅 UNSAT なら **M_{5,7} = 19 exact・w=5 で初の真の安定化長の完全確定**。
帯内 SAT なら witness 発見として dual-verify して下界を更新し前線を進める）。

## 手法

- CNF 生成: **genfast3.js**（弦対抽象円 census・q≥w+2 限定・
  `six-row-q8-band-closure-22-370-20261114` と同一 blob sha a2fc1cb5・
  `seven-row-q9-band-extension-201-612-20261114` 由来）。(5,7) は q=7=w+2 で
  適用条件を満たす。完全性論は同 script のヘッダコメント（q≥w+2 なら全 q点円が
  ≥2つの double row を持ち、(ya,yb,ℓ,ℓ') の弦対抽象で決まる・4点は自動的に共円）。
  O(C(w,2)·m²·w) で m=157 は秒級。sat2.js 全三つ組 census の OOM 壁を回避。
- 較正（`output/controls/` に記録）:
  - **CNF byte-identity vs sat2.js 全三つ組 census**: 5x18 def / 5x18 def+lex=H,V,HV /
    5x19 def / 5x19 def+lex=H,V,HV / 5x24 def+lex=H,V,HV / 5x34 def の6サンプル全て cmp 0 diff。
  - **陽性対照 instance-identity**: 5x18 def-mode kissat SAT（conflicts 2,412,032・75.6s）、
    decode 29石 witness rows [6,6,6,6,5]（K0332 の occupancy (5,6,6,6,6) と V-鏡像で一致）、
    js census-free verifyConfig + Python Fraction verify_witness.py の二重検証 PASS。
  - **honest negative**: 5x19 def-mode は 230s cap で INDET（6,046,287 conflicts）。
    m=19 の不在は K0738–K0759 の完全列挙が担保（def-OR は小 m で難しい・既知パターン）。
- **第三系 census 検証**: 水平弦+第3点列挙による方法非依存の独立 census
  （`scripts/ts_verify_census5q7.js`・sat2 全三つ組・genfast3 弦対のどちらとも
  方法が異なる・完全性論は「≥7点円は水平弦を持ち4行以上に触れる」）。
  掃引済み13幅で genfast3 の curves 数と **13/13 一致**
  （`output/ts-census-check.json`）。さらに**全帯 m=35..157 の予測曲線数表**を
  第3系で計算済み（`output/ts-census-fullband.json`・123幅網羅・欠落なし）—
  掃引進行に合わせて各幅の meta curves と照合する。
- **K0726 アンカー検証**（`scripts/ts_census_k0726_anchor.js`・
  `output/ts-census-k0726-anchor.json`）: 新規に書き直した2系統
  （A: 水平弦対+第3点、B: 全三点組 Cramer 整数解・被覆論非依存）が
  **K0726 の 5×19 census（95円 = 7点8本+8点87本・5行直線・64,980 行対構成・
  132,180 非共線三点組・83,471 distinct 円）と全数値完全一致**、
  5×18（84円 = 7点4本+8点80本）も完全一致、両系統互いに一致・self-check 0失敗。
  帯頭 m=35 も 239円+5直線=244 曲線で records.jsonl と一致。
  これで K0726 ↔ 本レーン検証スタック ↔ genfast3 掃引記録（13/13）↔ sat2
  byte-identity の鎖が帯頭で接続し、全帯予測表は repo 確立済み census に錨止めされた。
- 帯掃引: 各幅 genfast3 def-mode CNF → kissat 4.0.4（230s cap）→ 記録は
  `output/records.jsonl` に resume-safe に追記。**def-mode UNSAT はその幅の
  欠損極大非存在の完全証明（1インスタンスで完結）**。INDET 幅が出た場合は
  rowY=0/1/2 行固定分割（V-鏡像 y↔4-y で 3クラスが全5行を被覆・K0829 と同一の
  被覆論の w=5 版）で継続。交差確認は代表幅で def+lex=H,V,HV、決定性は代表幅の
  再生成・再解 bit-exact。
- ソルバ: kissat 4.0.4 official linux-amd64（md5 3a5eba830aa6008a604fcc9bbe99a325）。

## 進捗

- 2026-11-15: IN FLIGHT claim。較正完了（byte-identity 6/6・陽性対照二重検証 PASS・
  honest negative 5x19・第三系 census 13/13・全帯予測表 123幅・K0726 アンカー一致）。
- 帯掃引（def-mode・230s cap・INDET 0）: **m=35, 36, 37, 40..49 の13幅 UNSAT**
  （conflicts 2,809,004 (m=35) → 漸減 → 1.36M..1.79M の平台帯・m=49 で 1,483,146。
  records.jsonl は main に checkpoint push 済み・各幅の curves は第三系表と一致）。
  **未実行: m=38, 39（次の実行で最優先）、残り帯 m=50..157。**
- 2026-11-15 (追記): 実行環境の長時間障害（アップグレード環境が一時利用不能）により
  m=50 の実行が中断。m=50 以降と m=38, 39 は環境復旧後に再開する。
  生 kissat ログは環境復旧後に batch push する。
- **2026-11-18: レーン再開（resume）。** 再開時較正: m=35 def-mode CNF を再生成し
  meta が既存 record と完全一致（vars 9604・clauses 34349・curves 244）・
  kissat 再実行で **conflicts 2,809,004 が既存 record と bit-exact 一致**
  （process-time 112.5s・`output/raw/kissat-5x35-q7-def-recal.txt`）。
  決定性の錨が再確認された状態で **m=38, 39 がともに UNSAT**（rc=20・
  conflicts 2,337,347 / 2,257,859・90.7s / 90.1s・curves 271 / 280 は
  どちらも第三系全帯予測表と一致・生ログ `output/raw/`）。
  **witness-free 幅集合が {19,...,49} に拡大し、鋭い形は
  M_{5,7} = 19 または M_{5,7} ≥ 51。**
- **2026-11-18 (同日継続): 帯掃引 m=50..60 の11幅すべて UNSAT**（rc=20・
  curves 391,402,413,424,435,446,457,468,483,498,513 は全て第三系全帯予測表と
  一致・conflicts 1,675,003..3,343,973・32..192s/幅は単 sensitive 直列実行
  ・並行2実験は実行環境のCPU総枠で230s capに到達するため直列で実施）。
  **witness-free 幅集合は {19,...,60} 連続42幅。鋭い形は
  M_{5,7} = 19 または M_{5,7} ≥ 61。** records.jsonl 26行（m=35..60・38,39込み）・
  生ログは `output/raw/` に逐次追記。driver: `scripts/sweep_driver_5xq7.sh`
  （resume-safe・records.jsonl 重複回避・curves 予測表照合込み）。
- **2026-11-18 (同日継続2): m=61 UNSAT・m=62 def INDET→rowY 分割で完全決着。**
  m=61: def-mode UNSAT（conflicts 3,353,888・203.5s・curves 528 = 予測表）。
  m=62: def-mode は 230s cap で INDET（~3.8M conflicts）に到達したため、
  レーンの事前プロトコル通り **rowY=0/1/2 行固定分割**（V-鏡像 y↔4-y で
  3クラスが全5行を被覆・K0829 と同一の被覆論の w=5 版・`--rowY=Y` は
  「行Yが欠損」単位節で def 節 ∨_y ¬rowFull(y) のクラス分割）で決着:
  **rowY=2: 67,141 conflicts・4.0s / rowY=1: 461,909・27.3s / rowY=0:
  1,024,449・57.3s、すべて UNSAT → 5×62 欠損極大非存在の完全証明。**
  分割3クラス合計は def 1インスタンスの数十分の一で、難しいクラスは
  外側行 Y=0 のみ（順に 27s < 57s）。記録は `output/records-split.jsonl`
  （スキーマに mode:"rowfixed"・rowY を追加）・生ログは
  `output/raw/kissat-5x<M>-q7-rowY<y>.txt`。
- **2026-11-18 (同日継続3): 環境リセットをはさんで m=62,63.. の分割を
  bit-exact 再現。** 実行環境がスイープ中にリセットされ未pushの
  m=62..65 分割記録が失われたため、スタック（kissat md5
  3a5eba830aa6008a604fcc9bbe99a325・genfast3 blob・sat/sat2）を
  46f7f73f の raw から再構築し **m=62, 63 の分割を再実行したところ
  conflicts が環境リセット前と全桁一致**（m=62: 67,141/461,909/1,024,449・
  m=63: 69,715/442,102/1,287,619）。これは決定性の主張を2環境で
  実証した追加検証として記録に値する。以後は小幅ごとに checkpoint push
  して環境リセット被害を最小化する。引き続き **m=64 以降は分割
  ファースト**（def INDET を270s待ってから分割する2度手間を省く）で
  掃引し、 records-split.jsonl に追記する。

## 並走協調ノート

- **5x35 は二重決着**: class-split レーン（five-row-q7-m35-class-split-20261115・
  K0849・63 deciding instances 全 UNSAT・66 records）と本レーンの def-mode
  UNSAT（2,809,004 conflicts・1インスタンス）が**独立な符号化で一致**した。
  以降の幅でも、class-split レーンが先行して決着した幅は本レーンの def-mode
  掃引と交叉確認として機能する（両者とも各幅で完全な非存在証明）。
- 本レーンの def-mode 掃引が m=36 以降の幅を先に決着した場合、class-split レーンの
  同幅エントリは省略可能（省略しない場合は交叉確認として価値がある）。
- 本レーンは実行環境障害中。復旧後は records.jsonl への追記で resume する
  （m=38, 39 → 50..157 の順）。

## スコープ

有限機械検証（genfast3 弦対 census の完全性論 q≥w+2・CNF byte-identity・
陽性対照の witness 再発見、kissat 4.0.4 の正確性まで）。m=35..157 の各幅
def-mode UNSAT はその幅の欠損極大非存在の完全証明。全幅 UNSAT の場合、
witness 幅 {7..18}（K0808..K0815 系）・witness-free {19..35}（class-split 系・
K0849 含む）・m≥158 witness-free（K0332 全称上界・証明済み）と合わせて
**M_{5,7} = 19 が exact に決着**する（w=5 初・q=w+2 帯では (6,8) に次ぐ例）。
SAT 幅が出た場合はそこで停止し、witness を dual-verify して下界更新として記録する。

- **2026-12-01: レジューム（高速レーン）。m=61 の喪失 record を復元し、m=85..87 を完走（88 進行中）。**
  - **環境再構成**: genfast3.js（main の six-row-q8-band-closure kit と同一 blob・sha256 `07265e61...`）・
    sat.js/sat2.js（3 kit で同一 sha・`fcc0cfd8...`/`14ceb854...`）・kissat 4.0.4（md5
    `3a5eba830aa6008a604fcc9bbe99a325` 公式 binary・出版 pin と一致）。
  - **較正**: m=35 def CNF 再生成（vars 9604・clauses 34349・curves 244・meta 完全一致）→
    kissat 再実行 **conflicts 2,809,004 が出版 record と bit-exact 一致**（3環境目の決定性錨）。
  - **m=61 record の復元**: m=61 は README 進捗に conflicts 3,353,888 と記録されたまま
    record/raw が環境リセットで喪失していた。再測定の結果 **UNSAT・conflicts 3,353,888 が
    README 記載値と全桁一致**し record を復元した（curves 528 = 予測表一致）。
    これで witness-free 幅 {19..84} の全幅が record 裏付け済みに戻った。
  - **帯掃引の再開 m=85..**: rowfixed 3クラス（rowY=2,1,0）split-first・直列実行
    （CAP=1500・旧230s cap では rY=1/0 が cap に届くため引き上げ）。
    m=85: rY2 131,693 / rY1 2,326,093 / rY0 1,463,601・m=86: 141,077 / 1,953,404 /
    1,494,437・m=87: 141,351 / 1,987,253 / 1,523,161・いずれも UNSAT・curves は
    全て第三系予測表と一致（928/945/962）。**witness-free 幅は {19..87} に拡大**
    （m=88 以降掃引継続中）。
  - **開示**: 旧230s cap での暫定 INDET 行（85/1 2,226,225・86/1 1,050,848・
    86/0 1,134,244・87/1 871,425・いずれも rc=124）は、環境のCPU総枠で並行 solver が
    SIGTERM/timeout を受けていた期間の artifact であり、決着 UNSAT run に置き換えた
    （並行実行は本環境で禁止・以後直列のみ）。85/1 の決着 run は CPU 競合下で完走したが
    UNSAT 判定と process-time 245.55s は有効（kissat は自process時間を計上）。
    決定論的再現として 85/1 は独立 2 run が conflicts 2,326,093 で完全一致した。

- **2026-12-01 (同日継続): m=88..92 を完走（93 進行中）・witness-free {19..92}。**
  rowfixed 3クラスすべて UNSAT（CAP=1500 直列）。conflicts:
  m=88: 137,755 / 1,977,516 / 1,400,939・m=89: 97,394 / 1,676,451 / 1,690,966・
  m=90: 113,662 / 1,754,189 / 1,276,781・m=91: 129,472 / 1,912,602 / 1,389,769・
  m=92: 137,903 / 1,789,019 / 1,411,665（いずれも rY2/rY1/rY0・curves 979..1039
  全て第三系予測表一致）。**88/1 は環境リセット前の喪失 run（1,977,516）と
  再測定が bit-exact 一致**（5環境目の決定性証拠）。rY=1/0 の conflicts は
  1.3M..2.0M の平台帯を維持し難度の急増なし。

- **2026-12-07: レジューム（高速レーン）。残帯 m=93..157（65幅）の掃引を開始
  （2ワーカー並走: A=m=93..125・B=m=126..157・各ワーカー内で rowfixed 3クラス
  rY2→rY1→rY0 直列・CAP=1500s・INDET は --lex=H 交叉符号化で再試行）。**
  - 較正: m=93 rY2 CNF 再生成 meta（vars 40148・clauses 143953・curves 1064）は
    出版 record と完全一致、kissat 再実行の conflicts 118,545 も bit-exact 一致。
  - **m=93 決着・witness-free 幅集合が {19,...,93} に拡大**: rY0 UNSAT・
    conflicts 1,350,504（143.58s・curves 1064 = 第三系予測表）。
  - 事故の開示: ワーカーの誤再起動により (93,0) が一時二重実行され、元 run の
    生ログが重複ワーカーに上書きされた。二重実行の 2 run は conflicts が全桁一致
    （1,350,504）しており、決定性の交叉確認として記録した後、重複 record を
    除去して正常運用に復帰。出版 raw は同一 CNF から再生成した完走 run
    （3 run 目・conflicts 全桁一致）。main の旧 kissat-5x93-q7-rowY0.txt
    （2026-12-01 の ~24s 中断 run・判定なし）はこの完走 run で置き換え
    （m=35 recal と同じ置換パターン）。
  - m=94 rY2/rY1・m=126 全3クラス・m=127 rY2/rY1 すべて UNSAT（conflicts
    109,134 / 1,761,281・134,241 / 1,238,112 / 937,405・154,259 / 1,351,401・
    curves 1081 / 1637 / 1658 はすべて第三系予測表と一致）。掃引継続中
    （小幅ごとに checkpoint push・records 96→104 行）。
