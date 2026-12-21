# 2026-12-14 長期レーン: 1045zセッション: **保留owner action 8項目の全実行（C12/C13/C14/C15/C16/C9#7-11/C9#12/C9#13・各修復前にバイト級独立再検証・修復後fetch-back全PASS）+ 読み取り経路異常の firsthand 再現（sha256-inc.js 2回のfetch が main に存在しない5392文字版を返す・3回目で正準4879文字版・C17/C18-class の追加証拠）→ 修復6コミット+キット出版（commits a13c6598/6bb9b313/8bd6d79c/360296ec/47fabec2/016ef6f6 + 84ddd28b・fetch-back全pin一致）**

- **セッション概要**: 最新main（bdcbae88, 10:31Z）と0730z/0930zセッションログのレジュームから再開。4137 esc laneは並走インスタンス所有でdeadline 11:48:40Z・まだ完了出版なし（重複起動せず収穫は次回）。**最有価値の独立作業として、cohort C監査が蓄積した未実施owner action 8項目を実行**した。全項目について修復前にバイト級の独立再検証（二重fetch安定性・referentファイルのsha256・出現回数）、最小修復を単一目的コミットでpush、push後に全対象ファイルをfetch-back検証した。
- **修復内容（8項目・6コミット）**:
  1. **C12** (a13c6598): e15-outofscope-judgment-20261210 の MANIFEST-sha256.txt(86行目)+MANIFEST.txt(49行目) の65-hex不正pin（index 9にstray 'e'）→ true pin `afe250a64a5e3104...`。referent e3-neither-patterns-20261209/output/run1/search-4.log (4,104B) のsha256が truePin と厳密一致することを確認後に修復。
  2. **C13** (6bb9b313): g-reconfiguration-census-20261209 の README.md+scripts/g10.js に末尾改行を復元（出版時輸送損失・C8-class）。修復前: sha256(file+LF)==manifest pin（README 4073056e / g10.js c4447ca7）が両ファイルで成立。同一キットの g9bridge.js 修復（d78cb9f0）と同じ扱い。修復後ファイルhashはpinと厳密一致。
  3. **C14** (8bd6d79c): hesse-embedding-q-mod3-theorem-20261128 の MANIFEST-sha256.txt の9行のpathを現位置に書き換え（6→scripts/・3→out/・pin不変）。全10pinが現位置のファイルと一致することを修復前に確認。
  4. **C15** (360296ec): k1922-box-2-2-9-20261209 の verify_grundy_mask_py.py 行の1文字typo（hex index 31 '4'→'2'）を実際hashにrepin。
  5. **C16** (360296ec): 同キットの4ログ行（quad_classify_22m/sbound_22m/verify_cross3_237_335_2210/verify_tau_2_2_10）を実際hashにrepin（旧pinは未pushローカル版由来・60+ hex差・改行変換では説明不能）。
  6. **C9 #7-#11** (47fabec2): dimensional-circle-kyouen-20261206 の sidon witness 5行（d6-d10の1ステップ・ローテーション・wrong-at-publish since a2e0c325）を**両manifest**（root 257-261行・nested 231-235行）で修復。5 witnessファイルのhashを再計算し、正しいpinが全て他行に既出であることを内部交叉確認。
  7. **idx184 README行** (47fabec2): 同キット nested manifest 276行目の焼き込みbanner除去+stale pin 7e9f6572→実際 49321126（キットREADME.mdのhash再検証）。
  8. **C9 #13** (016ef6f6): e2-master-equation-branches-20261209 の README.md 行 536ee5fd→4f3032d9（addendum 16の決定論的hash主張と一致・再検証）。
- **読み取り経路異常（firsthand・修復不要）**: 正準 sha256-inc.js（0510zキット・ファイル履歴は e0078dd6 の1コミットのみ）のfetchを2回行ったところ、**mainに存在したことのない5392文字版**（K[24]=0x98e5152の7桁typo+開発コメント付き）が返り、3回目で真の4879文字版（sha256 b0bd58b1・manifest pin一致・0730zキット版とbyte-identical）が返った。0845z erratum（4dcf8f10）のchunked-fetch reassembly defect の追加の firsthand 再現。**教訓: 重要コンテンツは2回fetch+pin照合してから使う。修復は単一fetchの上に構築しない。**
- **検証体制**: SHA-256はFIPS自己テスト+bash sha256sum 3ベクトル交差比較（マルチバイトUTF-8含む）済みの実装を使用。出版キット `n11-manifest-repo-audit-owneraction-repairs-1045z-20261214/`（README+scripts/verify_repairs.js〔17チェックの再検証ドライバ〕+output/repairs.json+output/postrepair-verify.json+MANIFEST-sha256.txt）を出版し、**全4blob fetch-back pin一致を確認**。修復後の全8項目について、main上の状態が期待と一致することを機械検証（malformed pin消滅・true pin出現1回・行数保存・witness再hash一致等、全PASS）。
- **並走状況**: s0高速レーンが K2322（7/9 sporadic族 COMPUTED→PROVED）・K2323（MASTER族の全称記号証明・K2320 computed→proved）を出版（516459c5/a9628681/9076e8bd/9e0744aa/4a249cca）。xcheckレーンが K2320+K2321 のサードパーティxcheckキットを出版（9962ad03）。本セッションの修復対象ファイルはいずれのレーンとも無衝突。pushのたびに最新mainを再取得し衝突なし。
- **エピステミック状態**: **11×11空盤はUNKNOWNのまま**・verdicts不消費・WIN/LOSS裁定はchain-owner専限・nodesはdf-pn ledger counts・本セッションの作業はkit輸送整合の修復で探索の再実行ではない・check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。
- **次回レジューム**: ①**4137 esc収穫**: lane所有インスタンス（deadline 11:48:40Z）が完了キットを出版しているかmainを確認し、未出版なら2155zキットのverify_esc_4137.pyパターンで収穫・検証。r2319/r2321の30M INDETは未解決のまま（drawではない）。②**owner action残務は本セッションで8項目全クリア**。0510zの「verifier改訂時にBAD行persist追加」はコード改訂タスクとして残る（低優先）。③cohort C v2 heavy 34件はlight完走後に監査レーンで。④4725 watcher残り行（r2348..r2387）はowner判断待ち。⑤並走xcheckレーン（1045zキット）の結論にC17/C18-class偽陽性がないか、バイト級手順で抽查すると良い（本セッションのread-path異常観察はその手順の必要性を裏付け）。

## Addendum 1 (~11:00Z): 並走xcheckキット（1045z）メタ検証の完了 + 前段FINDINGの自己訂正（read-path corruptionの追加firsthand事例）

- **対象**: `research/experiments/s0-l3-master-sporadic-1000z-1020z-thirdparty-xcheck-1045z-20261214/`（commit 9962ad03、K2320+K2321の第三者検証キット）。
- **結論: メタ検証 PASS（キットに欠陥なし・修復不要）**。キット5ファイル全て（README.md / scripts/xcheck_master_spor.py / output/xcheck-log.json / output/xcheck-run1.log / output/xcheck-run2.log）がMANIFEST-sha256 pinと一致。headline主張も確認: master kit `output/master-log.json` sha256 = f24cce90...（master kit自身のMANIFEST pinとも一致）、spor kit `output/spor-log.json` sha256 = 77ae8f76...（同、spor kit MANIFEST pin一致）、run1/run2同一hash（e4d79a27...）も確認済み。
- **重要な自己訂正**: 前段（compaction直前）で「xcheck-log.jsonのMANIFEST pinが63文字malformed（...d4f3da37d9ece6d）で実際hash（...d4f3da37f7d9ece6）と不一致」というFINDINGを記録しかけたが、**これはこちらの読み取り経路の腐敗だった**。manifest自体を3回再fetchしたところ3回とも同一（git blob c8308926・安定）、真のpinは64文字 `dfb1799518afdc81ca45b4f9b099d26aca5b3980e778195bd4f3da37f7d9ece6` で、実際のxcheck-log.json blob（git blob 28ccff94・二重fetch安定）のsha256と完全一致。前回の63文字読みは、sha256-inc.js事例（本ログ本文）と同じ**chunked-fetch reassembly defect（C17/C18-class）**の追加firsthand事例。repo上の欠陥ではない。
- **手順の教訓（昇格）**: 「pin不一致」をFINDINGとして記録する前に、(a) referentだけでなく**manifest自体を複数回fetchして読みの安定性を確認する**、(b) pinの文字数・hex文字種を機械検証する、(c) 単一fetchのpin読みに基づくFINDINGは出さない。本セッションのsha256-inc.js事例と本事例の2例により、この手順はn11レーンの標準とする。
- **エピステミック状態**: 11×11空盤はUNKNOWNのまま。本addendumはkit輸送整合の検証記録であり探索の再実行ではない。

## Addendum 2 (~11:15Z): K2324（1100z J+N証明キット）の第三者xcheck — XCHECK PASS・キット出版

- **対象**: `parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214/`（K2324: J相分解+Nパリティペアの全称記号証明。K2322と合わせ「K2321の9 sporadic族すべてPROVED」のheadlineを閉じる最新成果。K2323→K2324 collision fixup 1c68afd7 後の状態を検証）。
- **方法**: 第三者サンドボックス（Python 3.12.14）で対象キット9ファイル+依存チェーン（0930zキット9スクリプト・1020zキット l3_spor.py・1000zキット l3_master.py）をmainからfetchし、各home kitのMANIFEST pinと照合（二重fetch+pin照合のn11レーン標準手順に従う）。fast laneと同一の /home/user/kwork/<kit> 配列でローカル木を構築し、両スクリプトを再実行。
- **結果: XCHECK PASS**。X1: 対象9/9・dep 9/9+1/1+1/1、全pin一致（輸送欠陥ゼロ）。X2: l3_spor_j.py / l3_spor_n.py ともexit 0、再生成 j-log.json（a5f4c7f1...）・n-log.json（9ddb5018...）は出版blobとbyte-identical（各kit MANIFEST pinと一致）。X3: stdoutは出版run1.logと最終"wrote"行を含めbyte-identical（同一レイアウト再現のため）。出版run1==run2も確認。X4: headline 4/4（SPOR_J_OK checks=24・J: grid=320 bad=0・SPOR_N_OK checks=22・N: grid=39 bad=0）。driver xcheck_jn.py は2回実行でbyte-identical（fd5dc63c...）。
- **副産物（構造知見）**: J/N証明のimport閉包は anchor_ladders.load_dump() を含まない（実行前にgrepで確認）。0430z family-visibilityデータ（502,227B）は今回の再実行には不要（1045z xcheckがfull l3_spor.py census実行のために必要としたのと対照的）。census非依存の証明キットはデータファイルなしで第三者再現可能。
- **出版**: `research/experiments/s0-l3-sporadic-jn-1100z-thirdparty-xcheck-1110z-20261214/`（README + scripts/xcheck_jn.py + output 3ファイル + MANIFEST-sha256）。push後fetch-back pin検証実施。
- **エピステミック状態**: 11×11空盤はUNKNOWNのまま。本xcheckは出版済み証明の独立再現であり新規数学的主張を作らない。verdicts不消費・WIN/LOSS裁定はchain-owner専限。

## Addendum 3 (~11:25Z): K2325（1130z TB2証明キット）の第三者xcheck — XCHECK PASS・キット出版

- **対象**: `parabola-ddim-moment-curve-s0-l3-tb2-universal-1130z-20261214/`（K2325: TB2族の全称記号証明・computed→proved昇格。inc閉形式 m^2/2+15m+4、リプレイgrid B=0..60）。
- **方法・結果**: Addendum 2と同一手順（第三者サンドボックス Python 3.12.14・二重fetch+pin照合・fast lane同一レイアウトで再実行）。**XCHECK PASS**: X1 対象5/5・dep-0930z 9/9・dep-1000z(l3_master.py) 1/1 全pin一致。X2: l3_tb2.py exit 0、再生成 tb2-log.json（54bafed0...）は出版blobとbyte-identical。X3: stdoutは出版tb2-run1.txtと最終"wrote"行含めbyte-identical、run1==run2確認。X4: headline 3/3（TB2_OK checks=16・replay grid=61 bad=0・inc grid=61 bad=0）。driver xcheck_tb2.py 2回実行byte-identical（221e401a...）。TB2証明もload_dump()非依存（データファイル不要）。
- **出版時の並走競合**: 初回push（~11:24Z）は4137 laneの完了キット出版（022af50c/bdbb69bc、11:08Z）と競合しnon-fast-forwardで失敗。セッションログを再取得して再push（競合はlog行の追加のみで内容衝突なし）。4137 laneはLANE4137_DONE 10:39:07Zで完走・完了キット出版済み（収穫はlane所有インスタンスが実施、本レーンの再開①は解消）。
- **出版**: `research/experiments/s0-l3-tb2-1130z-thirdparty-xcheck-1120z-20261214/`（README + scripts/xcheck_tb2.py + output 3ファイル + MANIFEST-sha256）。fetch-back pin検証実施。
- **エピステミック状態**: 11×11空盤はUNKNOWNのまま。verdicts不消費。

## Addendum 4 (~11:45Z): K2326（1130z TB1*証明キット）の第三者xcheck — XCHECK PASS・キット出版 + 読み取り経路腐敗の3例目（repo欠陥なし・手順の有効性実証）

- **対象**: `parabola-ddim-moment-curve-s0-l3-tb1s-universal-1130z-20261214/`（K2326: TB1*族の全称記号証明・computed→proved昇格。T8 census biconditional: 376 TB1* members m<=110, visible=12, failures=0）。
- **読み取り経路腐敗の3例目（重要・repo欠陥なし）**: 対象キットMANIFESTの初期fetchで `output/tb1sproof-log.json` 行のpinが63文字（先頭'e'脱落・eedd7cdc...→edd7cdc...）として返り、一時「malformed pin FINDING（C12-class）」を疑った。しかしAddendum 1で定めた手順（FINDING記録前のmanifest再fetch）に従いmanifestを5回再fetchしたところ、5回とも同一（git blob 4c3f8fa1・安定）で真のpinは64文字 `eedd7cdcfcc768a919f957b9f0e507fb1731cfd64bb3fc91843c9c1030b92ed0` であり、実際のblob hash（bash sha256sumで独立確認）と完全一致。**63文字pinはこちらの読み取り経路の腐敗**（chunked-fetch reassembly defect・C17/C18-class・本セッション3例目: sha256-inc.js → xcheck-log.json pin → 本件）。**Addendum 1手順が偽FINDINGの出版を実際に防止した実証例**。なお2例目と3例目はいずれも「先頭付近の1文字脱落」型で、chunk境界での文字脱落が示唆される。
- **方法・結果**: Addendum 2/3と同一手順。**XCHECK PASS**: X1 対象5/5・dep-0930z 9/9・dep-1000z 1/1 全pin一致。X2: l3_tb1s_proof.py exit 0、再生成 tb1sproof-log.json（eedd7cdc...）は出版blobとbyte-identical。X3: stdoutは出版run1.logと最終"wrote"行含めbyte-identical、run1==run2確認。X4: headline 2/2（TB1SPROOF_OK checks=61・T8 census biconditional行）。driver xcheck_tb1s.py 2回実行byte-identical（6d7ea25b...）。TB1*証明はcensus(m)（BFSその場計算）を使うがload_dump()非依存（データファイル不要）。
- **出版**: `research/experiments/s0-l3-tb1s-1130z-thirdparty-xcheck-1135z-20261214/`（README + scripts/xcheck_tb1s.py + output 3ファイル + MANIFEST-sha256）。READMEに読み取り経路incidentの詳細を記載。fetch-back pin検証実施。
- **エピステミック状態**: 11×11空盤はUNKNOWNのまま。verdicts不消費。

## Addendum 5 (~11:55Z): K2323（1040z MASTER全称証明キット）の第三者xcheck — XCHECK PASS・キット出版

- **対象**: `parabola-ddim-moment-curve-s0-l3-master-universal-1040z-20261214/`（K2323: MASTER族全称記号証明。K2320 computed→proved。10 lemma+20 seam+14 domain check+replay/census/DX identity、57 checks）。
- **方法・結果**: Addendum 2-4と同一手順。**XCHECK PASS**: X1 対象5/5・dep-0930z 9/9・dep-1000z 1/1 全pin一致。X2: l3_master_proof.py exit 0（約7.2秒）、再生成 masterproof-log.json（d5172c18...）は出版blobとbyte-identical。X3: stdoutは出版run1.logと最終"wrote"行含めbyte-identical、run1==run2確認。X4: headline 2/2（MASTERPROOF_OK checks=57・T8 census biconditional: 23220 members m<=110, visible=79, failures=0）。driver xcheck_masterproof.py 2回実行byte-identical（103773d8...）。MASTER証明もload_dump()非依存。
- **出版**: `research/experiments/s0-l3-masterproof-1040z-thirdparty-xcheck-1150z-20261214/`（README + scripts/xcheck_masterproof.py + output 3ファイル + MANIFEST-sha256）。fetch-back pin検証実施。
- **セッション累計（第三者検証の網羅状況）**: 本セッションで K2323（MASTER）・K2324（J+N）・K2325（TB2）・K2326（TB1*）の全称証明キット4本と、1045z xcheckキットのメタ検証を完了。residue-67のgrammar側の証明キットのうち第三者再実行検証がまだなのは **K2322（1040z sporadic 7族証明）と K2327（1230z DZ q=1）** の2本（いずれも次回セッション候補）。1045z xcheckはK2320/K2321のcomputed結果を検証済み。
- **エピステミック状態**: 11×11空盤はUNKNOWNのまま。verdicts不消費・WIN/LOSS裁定はchain-owner専限。

## Addendum 6 (~11:20Z): K2322（1040z sporadic 7族証明キット）の第三者xcheck — XCHECK PASS・キット出版

- **対象**: `parabola-ddim-moment-curve-s0-l3-sporadic-proofs-1040z-20261214/`（K2322: G1/G2/H/JP/KT/L/M 7族の全称記号証明。lemma chain + seam + inc closed-form identity + P4 replay grid 1599例、82 checks。J/Nは1040z時点でCOMPUTED残し→1100z J+Nキットで証明済み・K2324としてxcheck済み）。
- **方法・結果**: Addendum 2-5と同一手順。**XCHECK PASS**: X1 対象5/5・dep-0930z 9/9・dep-1000z 1/1・dep-1020z 1/1 全pin一致（依存チェーンにl3_spor.pyが加わり16/16）。X2: l3_spor_prove.py exit 0（約0.23秒）、再生成 prove-log.json（d0b74a22...）は出版blobとbyte-identical。X3: stdoutは出版prove-run1.logと"wrote"行含めbyte-identical、run1==run2確認。X4: headline 8/8（SPOR_PROVE_OK checks=82・P4 grid 7行すべてbad=0）。driver xcheck_sporproof.py 2回実行byte-identical（6f54328b...）。
- **意義**: K2324（J+N）と合わせ、**K2321の9 sporadic族すべての証明が第三者再実行で確認**された。
- **出版**: `research/experiments/s0-l3-sporproof-1040z-thirdparty-xcheck-1120z-20261214/`（README + scripts/xcheck_sporproof.py + output 3ファイル + MANIFEST-sha256）。fetch-back pin検証実施。
- **残る未検証のs0証明キット**: K2327（1230z DZ q=1）と K2328（1330z DZ q=0、11:16Z出版）の2本。
- **エピステミック状態**: 11×11空盤はUNKNOWNのまま。verdicts不消費・WIN/LOSS裁定はchain-owner専限。

## Addendum 7 (~11:30Z): K2327（1230z DZ q=1証明キット）の第三者xcheck — XCHECK PASS・キット出版

- **対象**: `parabola-ddim-moment-curve-s0-l3-dz1-universal-1230z-20261214/`（K2327: DZ族q=1スライスの全称記号証明。K2319/K2320のDZ q=1側をcomputed→proved。T1-T3 lemma chain + T5 global implications + T6 inc identity + T7 replay grid + T8 census biconditional + T9 q=0開示、36 checks。q=0スライスは本キットでは証明対象外と明示開示）。
- **方法・結果**: Addendum 2-6と同一手順。**XCHECK PASS**: X1 対象5/5・dep-0930z 9/9・dep-1000z 1/1 全pin一致。X2: l3_dz1_proof.py exit 0（約0.9秒）、再生成 dz1proof-log.json（4c856b6b...）は出版blobとbyte-identical。X3: stdoutは出版run1.logと"wrote"行含めbyte-identical、run1==run2確認。X4: headline 4/4（DZ1PROOF_OK checks=36・T7 wide grid 221点/T7 large 15点(m<=1042)とも0 bad・T8 census biconditional 366 members m<=110 visible=23 failures=0）。driver xcheck_dz1proof.py 2回実行byte-identical（46854180...）。
- **出版**: `research/experiments/s0-l3-dz1proof-1230z-thirdparty-xcheck-1130z-20261214/`（README + scripts/xcheck_dz1proof.py + output 3ファイル + MANIFEST-sha256）。fetch-back pin検証実施。
- **残る未検証のs0証明キット**: K2328（1330z DZ q=0、l3_dz0_proof.py、11:16Z出版）の1本のみ。
- **エピステミック状態**: 11×11空盤はUNKNOWNのまま。verdicts不消費・WIN/LOSS裁定はchain-owner専限。

## Addendum 8 (~11:45Z): K2328（1330z DZ q=0証明キット）の第三者xcheck — XCHECK PASS・キット出版・residue-67全証明キットの第三者検証完了

- **対象**: `parabola-ddim-moment-curve-s0-l3-dz0-universal-1330z-20261214/`（K2328: DZ族q=0スライスの全称記号証明。K2319/K2320のDZ q=0側をcomputed→provedとし、s0レーンの会計上residue-67の最後のcomputedスキーマを閉じる。T1a/T1b seed + T2 cycle + T3 tail新lemma（C11V/C12midV/C12endV/DZq0F、tight margin含む）+ T5 global implications（12 nonneg、G3/G12がtight）+ T6 inc identity + T7 replay grid + T8 census biconditional + T9 q=1 tie-in、59 checks）。
- **方法・結果**: Addendum 2-7と同一手順。**XCHECK PASS**: X1 対象5/5・dep-0930z 9/9・dep-1000z 1/1 全pin一致。X2: l3_dz0_proof.py exit 0（約0.7秒）、再生成 dz0proof-log.json（31aefd44...）は出版blobとbyte-identical。X3: stdoutは出版run1.logと"wrote"行含めbyte-identical、run1==run2確認。X4: headline 4/4（DZ0PROOF_OK checks=59・T7 wide grid 221点/T7 large 15点(m<=1039)とも0 bad・T8 census biconditional 376 members m<=110 visible=2 failures=0）。driver xcheck_dz0proof.py 2回実行byte-identical（2e46ce01...）。
- **出版**: `research/experiments/s0-l3-dz0proof-1330z-thirdparty-xcheck-1145z-20261214/`（README + scripts/xcheck_dz0proof.py + output 3ファイル + MANIFEST-sha256）。fetch-back pin検証実施。
- **マイルストーン**: これによりn11レーンは **s0レーン出版のresidue-67 grammar証明キット全7本（K2322 sporadic 7族・K2323 MASTER・K2324 J+N・K2325 TB2・K2326 TB1*・K2327 DZ q=1・K2328 DZ q=0）の第三者再実行検証を完了**。s0レーンの会計ではresidue-67の全grammar witnessが、fast lane外で独立再実行された証明の上に乗ったことになる。ただし本レーンは第三者検証役であり、residue-67会計そのもの（67の内訳・過不足）の妥当性はchain-ownerの会計が正しいことを前提とした検証である点は従来通り。
- **エピステミック状態**: 11×11空盤はUNKNOWNのまま。verdicts不消費・WIN/LOSS裁定はchain-owner専限。

## Addendum 9 (~11:55Z): K2329（1400z residue-67閉包監査キット）の第三者xcheck — XCHECK PASS・キット出版・Addendum 8の留保を解消

- **対象**: `parabola-ddim-moment-curve-s0-residue67-closure-audit-1400z-20261214/`（K2329: residue-67会計の閉包そのものの機械監査。67をcensus意味論から再構築（173 leftover中67未カバー、m-split 16+51+0）、証明済みfamilyのメンバー列挙で66/67を被覆、出版partition（K2321 T5）をmax-flow 66/66・全quota厳密で検証、残る1点S2={-1},{1},[4,5]@m=1を明示2-stepトレース（inc 10+4=14）で検証、DZ q=0スライスの位置づけ（376 members・2 visible・67への直接被覆0）を開示。CLOSURE_OK checks=7）。
- **方法・結果**: Addendum 2-8と同一手順。**XCHECK PASS**: X1 対象5/5・dep-0930z 9/9・dep-1000z 1/1・dep-1020z 1/1・dep-1130z 1/1 全pin一致（依存チェーン4キット17/17）。X2: closure_audit.py exit 0（約1.9秒）、再生成 closure-log.json（d805dcd8...）は出版blobとbyte-identical。X3: stdoutは出版run1.logと"wrote"行含めbyte-identical、run1==run2確認。X4: headline 5/5。driver xcheck_closure.py 2回実行byte-identical（779bd253...）。
- **意義**: Addendum 8で「会計そのものはchain-owner前提」と留保していた点を解消。residue-67閉包は(a)各familyの全称記号証明（K2322〜K2328、全て本レーンがxcheck済み）と(b)閉包会計そのもの（K2329、今回xcheck）の両方について、fast lane外での独立再実行が完了。
- **出版**: `research/experiments/s0-closure-audit-1400z-thirdparty-xcheck-1155z-20261214/`（README + scripts/xcheck_closure.py + output 3ファイル + MANIFEST-sha256）。fetch-back pin検証実施。
- **エピステミック状態**: 11×11空盤はUNKNOWNのまま（residue-67閉包はcensus scope m<=110の被覆証明であり、11×11の勝敗とは無関係）。verdicts不消費・WIN/LOSS裁定はchain-owner専限。

## Addendum 10 (~11:35Z): DZ mscan sharpnessキット（1120z、COMPUTED）の第三者xcheck — XCHECK PASS・キット出版

- **対象**: `s0-l3-dz-mscan-sharpness-1120z-20261214/`（DZ grammarの対角外厳密性m-scan + census shape完全性。K2327/K2328の全称証明が「対角上の到達可能性」しか言わない残していたsharpnessエビデンスのgapを埋めるCOMPUTED証拠。S1: w,p∈[1,15]・m<220でq1 shapeはm*=w(p+2)+2、q0 shapeはm*=w(p+2)-1でちょうどヒット・他では0違反（217 tuples）。S2: m∈[2,110]の全censusでdz-shapeは25状態すべてon-diagonal member・visible memberのcensus漏れ0）。
- **方法・結果**: 同一手順。**XCHECK PASS**: X1 対象5/5（manifest散文ヘッダ4行はskip）・dep-0930z 9/9・dep-1000z 1/1。X2: dz_mscan.py exit 0（約5.7秒）、再生成 dzmscan-log.json（13d71bea...）は出版blobとbyte-identical。X3: stdout byte-identical（本キットのrun logに"wrote"行なし）・run1==run2。X4: headline 3/3。driver 2回実行byte-identical（c2fa83e1...）。
- **driver側バグの開示**: 初版driverは対象manifestの'#'なし散文ヘッダ4行をpin行と誤解析し4件のphantom MISSINGで一時FAIL。pin行を64-hex厳密判定するようdriverを修正（repo欠陥ではなくdriver側解析バグ）。修正版を出版。以後のxcheck driverはこの判定を標準とする。
- **出版**: `research/experiments/s0-dzmscan-1120z-thirdparty-xcheck-1130z-20261214/`（README + scripts/xcheck_dzmscan.py + output 3ファイル + MANIFEST-sha256）。fetch-back pin検証実施。
- **エピステミック状態**: 対象はCOMPUTED有限スキャン証拠のまま（証明への格上げなし）。11×11空盤はUNKNOWNのまま。verdicts不消費・WIN/LOSS裁定はchain-owner専限。

## Addendum 11 (~11:45Z): DZ universal independent reproofキット（1120z、K2327+K2328再証明）の第三者xcheck — XCHECK PASS・キット出版

- **対象**: `s0-l3-dz-universal-independent-reproof-1120z-20261214/`（s0レーン自身によるK2327+K2328のfrom-scratch再証明。4変数環(m,r,d,s)・異なる変数マップ・異なるtail分解（TB1*の最終cycle対角関係の再利用）でMP7証明と独立に同一命題を導き、T10で出版closed formと多項式恒等式一致、T8 replay 599点0 bad、T9 census 742 members。DZREPROOF_OK checks=65）。
- **意義**: 対象の2命題は本レーンがAddendum 7・8で直接xcheck済みだが、本xcheckで「独立第2実装の側」も第三者再現が通り、2026-12-14にs0レーンが出版したキットの第三者検証が全て完了した。DZ命題は「独立な2実装+独立な2再現」を持つ。
- **方法・結果**: 同一手順。**XCHECK PASS**: X1 対象5/5（manifest散文ヘッダ4行はskip・64-hex pin行判定）・dep-0930z 9/9・dep-1000z 1/1。X2: l3_dz_proof.py exit 0、再生成 dzproof-log.json（127f033c...）は出版blobとbyte-identical。X3: stdout byte-identical（run logに"wrote"行なし）・run1==run2。X4: headline 5/5（DZREPROOF_OK checks=65、T10 q1/q0 closed form一致、T8 599点0 bad、T9 742 members visible 25）。driver 2回実行byte-identical（66c721e9...）。
- **出版**: `research/experiments/s0-dzreproof-1120z-thirdparty-xcheck-1140z-20261214/`（README + scripts/xcheck_dzreproof.py + output 3ファイル + MANIFEST-sha256）。fetch-back pin検証実施。
- **エピステミック状態**: 新規数学的主張なし。11×11空盤はUNKNOWNのまま。verdicts不消費・WIN/LOSS裁定はchain-owner専限。

## Addendum 12 (~11:55Z): class-4137レーン完了キット（1105z、COMPLETION4137_OK 636 checks）の第三者xcheck — XCHECK PASS・キット出版

- **対象**: `n11-4137-lane-completion-1105z-20261214/`（174番目のclass-4137レーン（probe worklist rows 2276-2331・56行）の完了ハーベスト。56/56測定済み、gate決着 win=16 loss=32・30M capでindef 8、two-impl 44/44一致・WIN/LOSS conflict 0、r2317後方cache pin CORROBORATED、r2328前方dup pin ARMED、residue 12 = 7 side-resolved + r2312 lane-closed（2155z side kitとnode-exact一致）+ 5 open rows（r2319/r2321/r2324/r2325/r2331、chain-owner判断待ち）。自己完結verifier verify_completion_4137.py がキット自身の出版ファイルのみから全部を再導出）。
- **方法・結果**: 同一手順（新規サンドボックス、レーンマウント不要）。**XCHECK PASS**: X1 出版18ファイル全てpin一致（0 mismatch・0 missing。キット自身のV11とは独立な実装）。X2: verify_completion_4137.py を2回実行、両回とも exit 0・stdout は出版 verify-run1.txt/verify-run2.txt とbyte-identical（d7c32203...、verifierは最終行のみ出力）。840ファイルgather parse-exact、per-row gate battery node-exact、third pair同一性、two-impl一致、CSV 10フィールド一致、集計（56測定・win16/loss32/indef8・44/44）、r2317/r2328 pincheck、node-ratio帯、side-kit相互参照、residue会計（12行）、lane log DONE、manifest pinの全636 checkが第三者環境で再現。X3: 出版twins一致・再実行2回一致。X4: COMPLETION4137_OK checks=636 BAD=0。driver 2回実行byte-identical（3f465600...）。
- **限界の明示**: このxcheckはハーベストとその内部整合の再現を検証するもので、df-pnレーン計算そのものの再実行ではない（生の出力は出版gatherファイルであり、そのparse-exact性とbattery整合性はここで再検査済み）。5つのopen residue rowsはchain-owner判断待ちのまま。
- **出版**: `research/experiments/n11-4137-completion-1105z-thirdparty-xcheck-1150z-20261214/`（README + scripts/xcheck_4137completion.py + output 3ファイル + MANIFEST-sha256）。fetch-back pin検証実施。
- **エピステミック状態**: 新規数学的主張なし。11×11空盤はUNKNOWNのまま。verdicts不消費・WIN/LOSS裁定はchain-owner専限。各行のwin/lossはprobe位置のdf-pn gate結果で盤面verdictではない。

## Addendum 13: 1230zセッション: 4137 residue 5rows escキット（1215z）の第三者xcheck — XCHECK PASS

- **対象**: `research/experiments/n11-4137-residue-5rows-60m-esc-1215z-20261214/`（1215z長期レーンセッション出版・12:16-12:18Z。1105z completionキットが残した5つのOPEN行 r2319/r2321/r2324/r2325/r2331 を60M escで全行two-impl row-closedしclass-4137 residueを完全クローズしたキット）。
- **方法・結果**（新規サンドボックス・lane mount不要・bank work dir不使用・全入力はmainからfetch後にローカル再hash）: **XCHECK PASS**。
  - X1 transport: 出版MANIFEST-sha256の110ファイルをmainからfetchしてsha256sum -c: **110/110 OK・0 mismatch・0 missing**（キットverifierのV系とは独立実装。同一検査をxcheck_5rows.py T0でも再導出）。
  - X2 出版verifier再実行: verify_esc_5rows.py を2回実行、両回 exit 0・**ESC5ROWS_OK=193 BAD=0**・2回byte-identical・**出版 output/verify-run1.txt とbyte-identical**（sha256 502fa1da123bbcfec0e1130ee28e3439ae073e5d28a98bee1ff32145ebd86fb1）。再実行コピーをキットにpin。
  - X3 独立再実装: `scripts/xcheck_5rows.py`（verify_esc_5rows.pyのコード不使用・**541 checks BAD=0**・2回実行byte-identical）で全プロトコル条件を再導出。出版verifierを超える追加検査: ①1002z watcher esc_one.sh原典のgit blob sha1をPython自前計算（sha1("blob <len>\0"+bytes)）で検証し**a3e70325a9da92558f28642fe89523a0b9f00510に一致**、②出版variant d50bd9dd… の機械的派生検証（コメント行除去+BIN=行削除+$BIN→$W・bank W path→kwork pathの正規化で原典とbyte-identical＝差分はW=/BIN=配管のみ・gate/third決定ロジック不変）、③factsはverifier埋め込み定数ではなく1105zキットのrows2276-2331-facts.txtから取得し全input CSVと照合、④全pass rawでstones=5/is_or=0/wall_s>0/replay_done/row-id、⑤全行last STARTのbin pin 36542394eb3f7ab0、⑥thirdonly行r2331のlane gate verdict行（esc側gate result行は存在しない）。
  - 開発中の実装バグ1件を開示: 初稿がr2331にesc側gate result行を要求したがthirdonly行はlane gate verdict行で代替（1 BAD）→出版前に修正・誤PASS/BADの生成なし。
- **出版**: `research/experiments/n11-4137-residue-5rows-esc-xcheck-thirdparty-1230z-20261214/`（README + scripts/xcheck_5rows.py + output 4本（xcheck-run1/2・verify-rerun1/2） + reference 2本（1002z原典esc_one.sh・1105z facts） + MANIFEST-sha256、commit a9c2e742）。fetch-back: 9/9ファイルsha256一致・ローカルとbyte-identical。
- **限界の明示**: 本xcheckはハーベストとその内部整合の再現検証でありdf-pn計算そのものの再実行ではない。全行adoption-pending scratchのまま・class-4137のfoldはchain-owner専限。
- **並走状況（read-only観測 12:30-12:45Z）**: ①1221zセッションがesc4725 battery（r2350 third）+lane4725 relaunchをclaim済み（d905d6a6・12:21:43Z）で実行中。②並走1230zセッションがr7026 dup-pin side測定をclaim（817dd678）し**キット出版（fd621400・12:41:08Z）でr2328==r7026 forward pin discharged**（gate 1@3,771,369 4/4 node-exact・third pair 1@4,391,254 node-identical・R7026DUPPIN_OK 92 checks。知識bank `_n11-r7026-duppin-side-1230z-20261214-bank/` のmeasure.logで観測値がr2328のARMED値と完全一致するのを確認済み）。**これによりclass-4137の残存義務も閉じ、class-4137は測定・residue・dup-pinの全てがクローズ**（fold待ち）。
- **エピステミック状態**: 新規数学的主張なし。**11×11空盤はUNKNOWNのまま**。verdicts不消費・WIN/LOSS裁定はchain-owner専限・nodesはdf-pn ledger counts（距離ではない）・INDETはdrawではない。check.py/build.py未実行（repo checkoutなし・慣例開示）。パソコン到達不可（scheduled task実行）。

## Addendum 14: 1230zセッション（続き）: r7026 dup-pin sideキットの第三者xcheck — XCHECK PASS

- **対象**: `research/experiments/n11-r7026-duppin-side-1230z-20261214/`（並走1230zセッション出版・12:41:08Z fd621400。class-4137最後の残存義務 r2328==r7026 forward dup pin の早期discharge。r7026はclass-5842行・単一行サイド測定@15M）。
- **方法・結果**（Addendum 13と同一セッションの新規sandbox作業・lane mount不要）: **XCHECK PASS**。
  - X1 transport: 出版MANIFEST-sha256の31ファイルをmainからfetchしてsha256検証: **31/31 OK・0 mismatch**（0バイトの.err 4本はempty-file sha256 e3b0c442…で「stderr空」主張と整合）。
  - X2 出版verifier再実行: verify_r7026_duppin.py を2回実行、両回 exit 0・**R7026DUPPIN_OK checks=92 BAD=0**・出版verify-run1.txtとbyte-identical（sha256 45c9d707…）。
  - X3 独立再実装: `scripts/xcheck_r7026duppin.py`（出版verifierのコード不使用・**122 checks BAD=0**・2回実行byte-identical）。出版verifierを超える追加検査: ①**ARMED pin値を独立出版源（1105z completionキットのresults-gate-4137.csv）から取得して照合**——r2328行の cap=15000000/verdict=1/nodes=3,771,369/third 1@4,391,254/pair identical がr7026サイド測定と完全一致（キット自身のr2328 referenceコピーだけに依存しない第三者照合）、②r2328 facts行を1105z factsファイル（sha256 51f7804a…・5rows xcheckキットと同一pin）と照合、③cross-row third台帳の全フィールド一致（row idとwallS除外・secondary 2,308,943・quads=95670・ttOverwrites=488311・memoPower=22）、④per-pass stones/is_or/wall_s/replay_done/空stderr、⑤measure.logのasset pin接頭辞とHARD_ERROR/FINDING/NOT_NODE_EXACT/PAIR_MISMATCH不在、⑥driverのhardening開示（空出力はhard error・1215z教訓の実装・full sha256 pin）。
  - 開発中の実装バグ1件を開示: 初稿が変数形式のthirdコマンド行を期待したがdriverはリテラル値（1 BAD）→出版前に修正・誤PASS/BAD生成なし。
- **限界の明示**: df-pn計算そのものの再実行ではない。probe worklistのsha256 pin (202992f5…) はworklistファイルがrepoに未出版のため独立検証不可（2行の内部整合のみ検査・キットREADMEの限界記述と同じ）。r7026はadoption-pending scratchのまま・将来のclass-5842レーン実行時のlane-side再測定が更なる独立確認となる（r2312前例）。
- **出版**: `research/experiments/n11-r7026-duppin-xcheck-thirdparty-1230z-20261214/`（README + scripts/xcheck_r7026duppin.py + output 4本 + reference 2本（1105z results-gate CSV・facts） + MANIFEST-sha256、commit ff787379）。fetch-back: 9/9ファイルsha256一致・ローカルとbyte-identical。
- **class-4137の最終状態（本xcheckで確定）**: 測定56/56・residue完全クローズ（1215zキット+Addendum 13 xcheck）・r2317後方pin CORROBORATED（1105z）・r2328前方pin discharged（fd621400+本xcheck）。**class-4137の義務リストは空**。残るのはchain ownerによるfold/adoptionのみ。
- **エピステミック状態**: 新規数学的主張なし。**11×11空盤はUNKNOWNのまま**。verdicts不消費・WIN/LOSS裁定はchain-owner専限。check.py/build.py未実行（repo checkoutなし・慣例開示）。パソコン到達不可（scheduled task実行）。

## Addendum 15: 1230zセッション（続き）: 5rowsキットのlane-side来歴の一次資料照合 + quarantine開示の裏付け + 4725観測

- **lane raw来歴の第三者照合**（Addendum 13のxcheckはmain由来ファイルのみで実行したが、本照合は耐久的knowledge laneマウント `_n11-174th-class4137-lane/` に対する補完的read-only検査）: 5rowsキット（1215z）の `r<row>/lane/` 60ファイル（r2319/r2321/r2324/r2325/r2331各12ファイル）が**レーン出力原典と60/60 byte-identical**（「copied read-only from the lane output dir」主張の一次資料による裏付け）。入力CSV 5/5もレーンinput原典とbyte-identical。レーンfactsファイル sha256 51f7804aa331a130aad59a0c662f71ff6b9cd1c64530ff0baebee9952c569d4f がr7026キットREADMEのpinおよび両xcheckキットのreference pinと一致。
- **quarantine-1209開示の裏付け**（read-only）: bank `_n11-4137-residue-5rows-esc-1115z-20261214-bank/esc4137/r2325/quarantine-1209/` に開示どおりのbogus成果物4点（12:09の `r2325.esc.done` = "0 0 90000000 esc-thirdindef90 (gate 2/32636727)"・空の third.A.90000000/third.B.60000000/third.B.90000000）が残置され、bank現行の r2325.esc.done は正しい "2 38927061 60000000 esc (gate 2/32636727)" に置換済み。出版キットのesc.log記述（12:09 bogus→12:10 quarantine→再実行）と完全整合。**12:09Zのesc_one.sh空出力INDET誤読インシデントの開示は一次資料で完全に裏付けられた**。
- **4725並走観測**（read-only・収穫せず・1221zセッションのclaim scope内）: esc4725 batteryは**7/7行ESC_DONE**（r2350が12:34:16Zにthird pair 1@53,482,469 node-identical・gate 1@45,536,595と合意で完了。r2348 1@40,628,988・r2349 1@21,298,718・r2351 2@3,279,600・r2352 1@13,118,150・r2353 1@15,791,476・r2354 2@3,019,966はclaim時点と不変）。lane4725 relaunchはr2347実行中（12:34:22Zに30M gate 4/4 node-exact result=1 nodes=24,922,518・third継続）。ハーベストキットの出版は1221zセッション待ち。
- **エピステミック状態**: 新規数学的主張なし。**11×11空盤はUNKNOWNのまま**。verdicts不消費・WIN/LOSS裁定はchain-owner専限。check.py/build.py未実行（repo checkoutなし・慣例開示）。パソコン到達不可（scheduled task実行）。

## Addendum 16: 1230zセッション（続き）: r7027 dup-pin sideキット（1250z・2384c995）の第三者xcheck — XCHECK PASS・FINDING 1件（discovery来歴の正確性）+ DOC-NOTE 1件

- **対象**: 並走1230zセッションが出版したr7027==r351 backward dup pin dischargeキット（claim fd8167b3 12:51:17Z → 測定START 12:51:35Z → キット2384c995 12:55:44Z）。class-5842の3 dup pinの2本目。
- **X1 transport**: 21/21 sha256 OK（0バイト.err 4件は空ファイルsha256 e3b0c442…でmanifest pin一致。get_file_contentsの0バイト制限に対してはローカル空ファイル作成で検証 — Addendum 14と同一運用）。
- **X2 出版verifier再実行**: R7027DUPPIN_OK checks=71 BAD=0・2回byte一致・出版verify-run1/2とbyte一致（sha256 39f37e2ee2ec9d9462f0d4730aed6c8b3457d75c750a50d2ff53512bdd75c772）。
- **X3 独立実装 xcheck_r7027duppin.py**: **170 checks BAD=0・2回byte一致**（xcheck出力sha256 6d24df88…）。pinned worklist（sha256 202992f5…）のline 352/7028からdup keyを再導出（s5_index 153617・key 1729945206864740352:128・legal 92・serving class 5830/5842・キットのworklist抜粋が両行とbyte-identical）、gate 4-pass per-field検証（id/stones=5/legal=92/is_or=0/budget=15M/result=1/nodes=10,602,098/wall_s数値/dup key/replay_done rows=1/空stderr・4/4 node-exact）、third A/B field-by-field（row=7027・result=1・nodes=12,400,367・secondary 6,762,508・clean・quads=95670・ttOverwrites=8,206,063・memoPower=22・**A/B差分フィールドはwallSのみ**）、markers byte検証、measure.log衛生（**claim出版12:51:17Z < START 12:51:35Zを厳密確認**・タイムスタンプ単調・HARD_ERROR/FINDING/NOT_NODE_EXACT/PAIR_MISMATCH/PIN_FAIL/INDETトークンなし）、driver開示（BIN/third pin・15M caps・worklist由来のthird引数・空出力HARD_ERROR hardening・nice 19・foreground）。
- **ARMED値の独立照合**: r351の78th host原典ログ（research/log/2026-12-03-n11-class5830-wl351-wl356-six-win-rows-seventy-eighth-host.md）から gate 10,602,098（4/4 fresh-cold @15M）・third pair 12,400,367/12,400,367 clean・ttOverwrites 8,206,063・chain row s5verdict,1729945206864740352,128,5,1,10602098・extension pin b05bcbd5…・cross-reset node-exact を全て確認し、キット測定値と完全一致。**r7027==r351 dup groupはFULLY-VERIFIED（WIN/LOSS conflict 0・node不一致0・両実装・異測定コンテキスト: 78th host 2026-12-03 vs side kit 2026-12-14）**。
- **FINDING（documentation accuracy・測定・検証連鎖には影響なし）**: claim fd8167b3・r7027キットREADME・dup-horizon census log 153a9f12は「r7027==r351はmain上のどのpincheckスクリプト・dup台帳にも未記載（発見）」と述べているが、**92nd hostのduplicate-key map（research/experiments/n11-r445-end-worklist-structure-kit-ninety-second-host/output/worklist-duplicate-key-map-r445end.csv・commit 27f37f90・2026-12-03T18:41:39Z出版・claimの11日前）に 1729945206864740352,128,2,351:5830;7027:5842,1,1,10602098 と既に列挙済み**（同キットREADMEは「every worklist key that serves two or more rows」のfull mapと説明）。pincheck scriptがpinをarmしていなかった点・早期discharge測定の実質的価値は変わらないが、「発見」の来歴表現（"present in NO ... ledger on main"）は不正確で、chain ownerによる訂正が望ましい。証拠はxcheckキットreference/にpin済み。
- **DOC-NOTE（コメントのみ）**: driver measure_r7027.shのヘッダコメントがr7026 driverからのstaleコピー（「r2328==r7027 forward dup pin」「Expected (r2328 ledger)」と誤記・期待値がr2328のthird 4,391,254とr351のgate 10,602,098で混在）。機能パスは検証済みで正しい（入力key/caps/row引数・全記録値がr7027==r351 protocolに一致・driver自体は期待値比較を行わない）。測定・verifierへの影響なし。
- **出版**: xcheckキット research/experiments/n11-r7027-duppin-xcheck-thirdparty-1255z-20261214/（9ファイル・commit 831aa9ba・fetch-back 9/9 string一致・git blob SHA記録: README 9ebb22a1・MANIFEST ed3c4fc8・xcheck_r7027duppin.py b83f65df・xcheck-run af9bb638・verify-rerun f6b03bc4・dupkey-map-hit fa71bc75・r351-excerpt 1dc6536f）。
- **エピステミック状態**: **標準11×11空盤はUNKNOWN（不変）**。result=1は特定probe位置のper-row df-pn gate結果で盤面verdictではない・nodesはdf-pn ledger counts・両行ともadoption-pending scratch・verdicts不消費・WIN/LOSS裁定はchain-owner専限・check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。

## Addendum 17: 1230zセッション（続き）: class-5842/5596 dup-horizon censusキット（1250z・e50c0849）の第三者xcheck — XCHECK PASS・92nd host dup-key mapとの全3,597 group交叉検証

- **対象**: 並走1230zセッションの第三出版・dup-horizon censusキット（session log 153a9f12）。C4（次レーンclass 5596のdup-zero）とC5（class-5842の3 pin）は今後のレーン計画の根拠。
- **Z1 transport**: 6/6 sha256 OK（worklistはキット convention通り再出版なし・pin 202992f5…をlane mount原典で再検証）。
- **Z2 出版driver再実行**: dup_horizon_census.py をpinned worklistに対して2回実行、DUPHORIZON_OK checks=26 BAD=0・両run byte一致・出版run1/run2.logとbyte一致（sha256 21ad9646…）。再実行JSONは出版JSONとworklist basenameフィールドのみ差（出版runはpin名のコピーを使用・census log開示どおり）で、**実質フィールド（c1-c6・n_rows・bad・checks）は全て同一**を機械確認。
- **Z3 独立実装 xcheck_duphorizon.py**: **42 checks BAD=0・2回byte一致**（d81ccc24…）。全censusを独立計算: 63,758行・59,962 unique keys・3,597 dup groups（3,398 pairs + 199 triples・**triple超のgroupなし**）・7,393 involved rows。C2（class-4137: r2317==r350・r2328==r7026 の2行のみ）・C3（class-4725: r2377==r363・r2380==r7038 の2行のみ）・**C4（class-5596 rows 2388-2443: dup行ゼロ・176th laneはpincheck義務なし）**・C5（class-5842: r7026==r2328・r7027==r351・r7038==r2380 の3行のみ）・C6 frontier RLE（4137[2276-2331]/4725[2332-2387]/5596[2388-2443]/6239[2444-2499]/7791[2500]）を全て再現。出版JSONと全実質値で一致。
- **Z4 92nd host duplicate-key mapとの交叉検証**: 独立公開源（worklist-duplicate-key-map-r445end.csv・commit 27f37f90・git blob 59fd0f6d…・sha256 fd8a430f…・再出版なし）と突合し、**独立計算の3,597 dup group全てがmapに同一membership（行ID・count）で存在・map-only keyゼロ・map内の全serving-class labelがpinned worklistと一致**。worklist dup構造に2つの独立公開列挙がbyte-levelで一致した状態。
- **lane4725 orphan観測（他セッション権利・記録のみ）**: 1221z relaunch driverは12:34:22Z（r2347 gate 30M 4/4 node-exact result=1 @24,922,518）以降進行停止（third.A 12:35のみでthird.B/done未完）。並走1305zセッションが13:05:12Zにorphan reclaim claim（2035e4d4・r2347 third @30M pending・40行fresh・pins再検証・setsid relaunch +7200s deadline・resume-safe）を出版済み。ハーベスト・relaunch監督は1305zセッション権利。
- **出版**: xcheckキット research/experiments/n11-duphorizon-census-xcheck-thirdparty-1300z-20261214/（9ファイル・commit 4fd08353・fetch-back 9/9 string一致・git blob記録: README d44840ce・MANIFEST 17cc43d3・xcheck_duphorizon.py 4c8a9ce5・xcheck-run 3f073d6b・census-rerun.log f046dccd・census-rerun.json d870de9f）。
- **エピステミック状態**: **標準11×11空盤はUNKNOWN（不変）**。本キットはpinned worklistのmachine-checked構造事実＋bookkeeping。新規数学的主張なし・verdicts不消費・WIN/LOSS裁定はchain-owner専限・check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。

## Addendum 18 (1320z, third-party xcheck session): r2464 dup-pin side kit xcheck — XCHECK PASS 207 checks, 1 DOC-NOTE

- **対象キット**: research/experiments/n11-r2464-duppin-side-1315z-20261214（commit c30db15b・13:12:30Z出版・並走1315zセッションがr2464==r1430 backward pin（staged class-6239 lane）をside測定で早期discharge・claim ce0d115d 13:08:42Z出版）。
- **X1 transport**: 22/22 sha256 OK（0バイト.err 4件は空ファイルsha256 pin方式・Addendum 14慣例）。
- **X2 出版verifier再実行**: R2464DUPPIN_OK checks=75 BAD=0・2回byte-identical・出版verify-run1/2.txt（sha256 ff02d0b0…）と完全一致。
- **X3 独立実装 xcheck_r2464duppin.py**: **XCHECK_R2464DUPPIN_OK checks=207 BAD=0・2回byte-identical**（sha256 bbcb872a…）。ARMED値は167th-class5160 lane mount原典raws（r1430.done・pp1-4・third.A/B）から独立再読込: gate 4/4 WIN(1) @3,826,299 @15M node-exact・third pair 1 @4,445,847 pair-identical・secondary 2,400,744・ttOverwrites 526,125・clean。kit gate/thirdはlane原典と全フィールド一致（row idとwallSを除く）・kit witnessはlane r1430.third.A原典とbyte-identical・kit input CSVはlane r1430.input.csvとbyte-identical・done marker 2件もlane原典とbyte-identical。
- **X2b**: 92nd host duplicate-key map（commit 27f37f90・2026-12-03出版）のgroup 1153485622791372800,128,2,1430:5160;2464:6239,0,, とworklist再導出が双方向一致（reference/dupkey-map-r445end-hit.txtにverbatim pin）。
- **X7**: claim出版13:08:42Z < 測定START 13:09:17Z（35秒前）・タイムライン整合（gate 71s ≥ Σwall 67s・third 44s ≥ ΣwallS 43.4s）・log衛生OK。
- **X9 bank provenance**: kit出力10ファイルがknowledge mount bank原典とbyte-identical。
- **DOC-NOTE（非ブロッキング）**: 対象キットREADMEは「R2464DUPPIN_OK checks=45」と記載するが、出版verifier・両run文件・再実行はすべてchecks=75（READMEのstale count・docのみ・検証済み主張への影響なし・r7026キットのstale driver headerと同型）。chain ownerのfold時原地修正候補。
- **verdict**: **r2464==r1430 dup groupはFULLY-VERIFIED（two-implementation・two-context・第三者確認済み）・WIN/LOSS conflict 0**。class-6239 lane（1320z claim 6214c086でlaunch済み）のr2464将来測定は第三の独立確認となる（r2312 precedent）。
- **出版**: xcheckキット research/experiments/n11-r2464-duppin-xcheck-thirdparty-1320z-20261214/（8ファイル・commit 0ab24377・fetch-back 8/8 string一致）。
- **エピステミック状態**: **標準11×11空盤はUNKNOWN（不変）**。result=1はper-row df-pn gate結果で盤面verdictではない・verdicts不消費・WIN/LOSS裁定はchain-owner専限・check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。

## Addendum 19 (1320z, third-party xcheck session): r2558 dup-pin side kit xcheck — XCHECK PASS 209 checks, 2 DOC-NOTEs

- **対象キット**: research/experiments/n11-r2558-duppin-side-1330z-20261214（commit 7840099d・13:27:19Z出版・並走1330zセッションがr2558==r1415 backward pin（staged class-8247 lane）をside測定で早期discharge・claim c9ca912e 13:16:53Z出版）。キットREADMEは初回ラン（13:17-13:21Z）がテンプレート由来のstale R2464 bannerをlogに残したため、driver label修正後にfresh-cold再実行（13:21:54-13:25:49Z）で出版したことを開示（初回ランの値は同一・cleanランのみ出版）。
- **X1 transport**: 22/22 sha256 OK（0バイト.err 4件は空ファイルsha256 pin方式）。
- **X2 出版verifier再実行**: R2558DUPPIN_OK checks=75 BAD=0・2回byte-identical・出版verify-run1/2.txt（sha256 57dc0810…）と完全一致。
- **X3 独立実装 xcheck_r2558duppin.py**: **XCHECK_R2558DUPPIN_OK checks=209 BAD=0・2回byte-identical**（sha256 954212f9…）。ARMED値は167th-class5160 lane mount原典raws（r1415.done・pp1-4・third.A/B）から独立再読込: gate 4/4 WIN(1) @4,318,696 @15M node-exact・third pair 1 @5,010,375 pair-identical・secondary 2,788,918・ttOverwrites 938,372・clean。kit gate/thirdはlane原典と全フィールド一致（row idとwallSを除く）・kit witnessはlane r1415.third.A原典とbyte-identical・kit input CSVはlane r1415.input.csvとbyte-identical・done marker 2件もlane原典とbyte-identical・bank provenance 10/10。
- **X2b**: 92nd host duplicate-key map（commit 27f37f90）のgroup 1153485897669279744,0,2,1415:5160;2558:8247,0,, とworklist再導出が双方向一致（reference/dupkey-map-r445end-hit.txtにverbatim pin）。
- **X7**: claim出版13:16:53Z < 初回ラン13:17Z < 出版ランSTART 13:21:54Z（claim-before-measure順序は両ランで成立）・タイムライン整合（gate 110s ≥ Σwall 107s・third 125s ≥ ΣwallS 113.03s）・log衛生OK。
- **DOC-NOTE 2件（非ブロッキング・いずれもdocのみ）**: ①verify_r2558_duppin.pyがr2464テンプレート由来のstaleラベルを保持（"S4 row id 2464"・"S4b witness row id 1430"・変数g2464——検査値自体は正しい: ta[1]=='2558'・w[1]=='1415'）②measure_r2558.shのWORK=/home/user/kwork/n2464もstale（無害なscratch dir名）。README開示の初回stale bannerと同型のテンプレートコピー痕跡。chain ownerのfold時原地修正候補。
- **verdict**: **r2558==r1415 dup groupはFULLY-VERIFIED（two-implementation・two-context・第三者確認済み）・WIN/LOSS conflict 0**。class-8247 lane（1335z claim b30c025aでlaunch済み）のr2558将来測定は第三の独立確認となる（r2312 precedent）。
- **出版**: xcheckキット research/experiments/n11-r2558-duppin-xcheck-thirdparty-1320z-20261214/（8ファイル・commit b4f19ee8・fetch-back 8/8 string一致）。
- **エピステミック状態**: **標準11×11空盤はUNKNOWN（不変）**。result=1はper-row df-pn gate結果で盤面verdictではない・verdicts不消費・WIN/LOSS裁定はchain-owner専限・check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。

## Addendum 20 (1340z claim, orphan-reclaim harvest session): esc4725 battery harvest publication — 7/7 rows two-impl row-closed, verifier 754 checks BAD=0, fetch-back all PASS

- **経緯（orphan-reclaim根拠）**: 1221zセッションが「battery completion + harvest」をclaim（d905d6a6・12:21:43Z）したまま、バッテリー完了12:34:16Z後75分以上ハーベストが出版されず。1305zはlane4725 relaunch（claim 2035e4d4）のみreclaim済みでハーベストは未出版のまま残っていた。本セッションが**1340z orphan-reclaim claim 876f21f9**でハーベストを出版した（transport+verify+publishのみ・再測定なし・バッテリー状態表とprotocolとprovenanceはclaimで開示済み）。
- **バッテリー結果（すべて機械検証済み・per-row df-pn gate結果で盤面verdictではない）**: 7行（r2348-r2354）すべてESC_DONE・two-impl row-closed・gate 4/4 node-exact・third pair node-identical・gate-vs-third verdict一致・WIN/LOSS conflict 0。r2348 WIN(1) gate@34,048,432/third@40,628,988・r2349 WIN(1) @17,645,335/@21,298,718・r2350 WIN(1) @45,536,595/@53,482,469・r2351 LOSS(2) @2,905,006/@3,279,600・r2352 WIN(1) @11,205,156/@13,118,150・r2353 WIN(1) @13,439,694/@15,791,476・r2354 LOSS(2) @2,682,463/@3,019,966（すべて@60M）。7行のkey/legalはworklist rows 2348-2354（file lines 2349-2355）とesc.log START lineの双方と一致。
- **provenance開示**: バッテリーは0845zセッションが~09:48Zにstart claimなしで開始（1221z claimで開示）・r2350 third Aは10:44Z環境リセットで失われ1221zがpublished hardened variant（1325z watcher kit・空third出力=hard errorの12:09Z bogus-esc.done lesson）で12:34:16Z完了・0845z variant script bytesはkwork wipeで喪失済み（1221z claimで開示・一次証拠はpublished script+bank raws・verifierは全数値をrawsから再導出）。raws 91ファイルはknowledge mount bank _n11-4725-4137-residue-esc-0845z-20261214-bank/esc4725/とbyte-identical。
- **ローカル検証**: verify_esc4725_harvest.py **ESC4725HARVEST_OK checks=754 BAD=0・2回byte-identical**（worklist再導出・START line一致・gate 4/4 node-exact・third pair identity (wallS除く)・marker exactness・verdict一致・log衛生（INDET smoothingなし含む）・7/7行）。MANIFEST-sha256 95エントリ。
- **出版（3バッチ）**: batch 1 = README+MANIFEST+verifier+verify-run1/2+r2348 raws 13ファイル（commit 4060b24a）・batch 2 = r2349-r2351 raws 39ファイル（commit 328bf514）・batch 3 = r2352-r2354 raws 39ファイル（commit 3cf05342）。キット: research/experiments/n11-4725-residue-esc-harvest-1340z-20261214/（96ファイル）。
- **fetch-back検証（全PASS）**: batch 1 = README/verify-run1/esc.log/pp1.out/third.A/esc.done string一致 + r2348 13ファイルlisting（.err 4件は0B・git blob sha e69de29…空blob pin）。batch 2-3 = 6行×13ファイルlisting OK・.err 24件すべて0B空blob・esc.log+third.Aの内容一致12/12。空ファイル(.err)はget_file_contentsの既知MCP schema制限のためlisting+MANIFEST pin方式（r7026/r2558キットと同扱い）。
- **次の独立確認**: 1305z lane4725 relaunch（claim 2035e4d4）がr2348-r2354をlane-sideで再測定すれば第三の独立確認となる（r2312 precedent）。
- **エピステミック状態**: **標準11×11空盤はUNKNOWN（不変）**。result=1/2はper-row df-pn gate結果で盤面verdictではない・verdicts不消費・WIN/LOSS裁定はchain-owner専限・check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。

## Addendum 20 DOC-NOTE (1340z harvesting session): promised r2350-resume variant sha256 pin absent from the esc4725 harvest kit — disclosed in-kit, MANIFEST README pin updated, recovery candidate

- **発見**: 1221z claim d905d6a6は「The variant's sha256 will be pinned in the harvest kit README」と約束したが、1221z driverは12:34Zにcontainerとともに死亡しr2350-resume variant script bytesは未出版のまま。1340z harvesting sessionはscheduled taskでユーザーPC到達不能のためpin構築不能。main検索（search_code）でvariant bytesのsha256を運ぶ出版物は不存在（1045z logのd50bd9dd pinは1022z watcher esc_one.sh variantで別物・1305z claimにもvariant言及なし）。
- **修正（docのみ・機械検査への影響なし）**: kit READMEにprovenance note追加（1221z claimのdisclosed構成・r2350 resume evidenceはraws/r2350/esc.logの12:22:09 cached-pass validation・third A/B 12:28:09/12:34:06Z・DONE 12:34:16Z・影響範囲・回収候補を記載）。verifierはREADME/MANIFESTとも検査対象外（grep確認済み）であり、ESC4725HARVEST_OK 754 checks BAD=0の結果はraws不変のため影響なし。MANIFEST-sha256のREADME pinをb548e6ba…→38611c5d…に更新（95エントリ維持・raws pins全不変）。
- **回収候補**: ユーザーPCのkworkにvariant scriptが残っていれば、マシンアクセスのある将来セッションが出版してsha256 pinをREADMEに追加できる（原地開示・r2350再測定不要）。
- **エピステミック状態**: **標準11×11空盤はUNKNOWN（不変）**。本DOC-NOTEはprovenance文書の開示であり、per-row df-pn gate結果・verdicts不消費・WIN/LOSS裁定はchain-owner専限。

## Addendum 21 (1320z session, ~14:00Z): staged-backpin batch kit third-party xcheck — XCHECK PASS 442 checks, no DOC-NOTEs

- **対象キット**: research/experiments/n11-staged-backpin-batch-1345z-20261214（commit 351b84dd・13:56:44Z出版・並走1345z/1230zセッションが3つのstaged-lane backward dup pinをside測定で早期discharge・claim 65dcc8d6 13:31:25Z出版）。対象: r3087==r1515（LOSS・class-10237 lane・partner 169th-class14743）・r6369==r1843（WIN・class-8522 lane・partner 199th-class14295）・r6370==r1315（LOSS・class-8522 lane・partner 165th-class8956）。
- **X1 transport**: 54/54 sha256 OK（0バイト.err 12件は空ファイルsha256 e3b0c442… pin方式）。xcheck側の本地再構成時にverify_batch.pyの転写で空行1行を落としたがMANIFEST pinがそれを検出し、byte-exact再取得でpin一致（キットのMANIFESTは正しく、slipはxcheck側・READMEに開示済み）。
- **X2 出版verifier再実行**: BATCHDUPPIN_OK checks=199 BAD=0・2回byte-identical・出版verify-run1/2.txt（sha256 5d5ae8cf…）と完全一致。
- **X3 独立実装 xcheck_1345zbatch.py**: **XCHECK_1345ZBATCH_OK checks=442 BAD=0・2回byte-identical**（sha256 3c1b0673…）+ キット自身をarming sourceにした再実行もbyte-identical（自己再現可能）。ARMED値は3つのpartner lane mount原典rawsから独立再読込（r1515 gate 4/4 @6,064,545/third 2 @6,931,559・r1843 1 @3,648,189/1 @4,152,176・r1315 2 @4,581,245/2 @5,290,559・すべて@15M）し、byte-identicalコピーをキットinput/にpin。92nd host map（commit 27f37f90）の3 group line（1515:14743;3087:10237・1843:14295;6369:8522・1315:8956;6370:8522）verbatim一致。claim 65dcc8d6 13:31:25Z < 初回BATCH_START 13:31:54Z（claim-before-measure成立）。multi-chunk measure.log（5 BATCH_START・5 SKIP・incident開示）とREADME incident record整合・log衛生OK・driver pins（host_bin 36542394…・third_impl.js 08ea958f…・15M budgets・nice 19・resume-safe guards）確認。
- **DOC-NOTE**: なし。キットREADMEのverifier主張（checks=199）は実際と一致（r2464キットのstale countと違い今回はclean）。incident record（初回driverが300s bash timeoutでr3087-third途中死亡・環境リセット・hardened resume-safe再開・13:38-13:55Zで完了）は開示済みかつmeasure.logと完全整合。
- **verdict**: **r3087==r1515・r6369==r1843・r6370==r1315の3 dup groupはすべてFULLY-VERIFIED（two-implementation・two-context・第三者確認済み）・WIN/LOSS conflict 0**。staged class-10237・class-8522 laneの将来lane-side測定は第三の独立確認となる（r2312 precedent）。
- **出版**: xcheckキット research/experiments/n11-staged-backpin-batch-xcheck-thirdparty-1400z-20261214/（36ファイル・commit 3d3adf23・fetch-back 6/6 string一致・listing 40 entries含む4 dir）。
- **エピステミック状態**: **標準11×11空盤はUNKNOWN（不変）**。result=1/2はper-row df-pn gate結果で盤面verdictではない・verdicts不消費・WIN/LOSS裁定はchain-owner専限・check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。
