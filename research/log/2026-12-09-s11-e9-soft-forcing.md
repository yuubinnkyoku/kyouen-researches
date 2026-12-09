# 2026-12-09 s11高速レーン: 補題K（2進パリティロック）・系L/M/N とe9センサス（soft 4,864類の決定・上界 44,254→39,390）

第24セッション。K2012/K2013（e8・補題J・系F″）の直後。e8ログの次候補
(a)「F″-soft 4,864類の決定」と (c)「cap-open PURE類のboth性の理論化」を
1本の補題で同時に閉じた。

## 成果

1. **補題K（2進パリティロック）＝本セッションの核心**: j=v₂(g)=t−1 の
   z類では v₂(M)=3・z奇数（aL奇数・v₂(cL)=1+2t・D奇数から z偶数は
   4|D を強制し矛盾）。類合同 X₁≡z·r₁ (mod M) を mod 2 で落とすと
   X₁≡r₁、min(v₂(X₁),v₂(r₁))=0 と合わせて両奇数、すなわち
   **全実現点で v₂(w)=v₂(r)=t−1 ちょうど**。ゆえに
   s±=2^{t−1}(r̄±3w̄)（r̄,w̄奇）から **v₂(s±)≥t: soft 2単位は両側を
   常に割り切り、決してブロックしない**。K2012§1の「blocked側=t
   ちょうど」観測の未証明の下界側を証明し、t=1の「自動」も同じ機構に
   帰着（正確には parity lock が本質）。
2. **系L（soft MIXED強制）**: soft側=σ=+1側のMIXED類の全実現点は
   **ちょうどmain**（2単位は両側被覆・σ=−1単位はs⁺被覆で C|s⁺、
   σ=−1側は全奇cap-hardで s⁻ をブロック）。σ=−1側softなら
   **ちょうどflip**。neither・both・逆側は決して実現しない。
3. **系M（三分律）**: scooped分岐のMIXED類は hard-neither 39,390 /
   main強制 2,432 / flip強制 2,432 の完全排他分類。neither点は
   hard-neither類にのみ実現し、**#neither軌道 ≤ #hardF″類**
   （大域 44,254→39,390、55分岐で上界精密化）。
   **pos(89,17) は 2 ≤ #neither軌道 ≤ 24**（36→24、soft 12類は
   main強制6+flip強制6でneither不可）。hardF″=0分岐なら大域neither自由
   が無条件になるが、95分岐中0個（最小6）。
4. **系N（cap-open PURE強制）**: 唯一の決定単位がsoft 2単位のPURE±1類
   の全実現点は **ちょうどboth**（2単位は補題Kで両側被覆、他はneutral
   で両側被覆）。K2012系I(iii)の有限観測（292点both）を定理に昇格し、
   系Iの全ケースが定理で閉じた。
5. **機械検証（e9キット）**: 類レベル24,216類（z奇数・v₂(M)=3・決定・
   soft、違反0）、点レベル704点（v₂(w)=v₂(r)=t−1・v₂(s±)≥t、違反0）、
   補題J 2単位hard点検査632点（blocked側<t、違反0）、三分律点クロス表
   （hard→neither 56・softMain→main 164・softFlip→flip 164・他0、
   違反0、e8.logのMIXED行と完全一致）、cap-open 292点ちょうどboth
   （違反0）、上界精密化55分岐。run1/run2 byte-identical・TOTAL_BAD=0。

## K番号

- **K2022**（proposition/proved）: 補題K・系L・系M・系N。
- **K2023**（computation/computed）: e9キット台帳。

## キット

`research/experiments/e9-soft-forcing-20261209/`:
e9_soft_forcing.js（e8のS0-S10をverbatim再利用+e8.logピン・パース照合、
S8c/S9b/S9c/S10bが新規）、run1/run2 各 e9.log（TOTAL_BAD=0・
byte-identical・log sha256 4c7c6722…）、README.md、MANIFEST-sha256.txt。
実行約9秒・決定論的。入力はe3/e4/e7/e8キットのピン済みファイル。

## 実装メモ（再現性）

- ゼロ転写ステージングの確立: get_file_contents の結果テキストには
  「successfully downloaded text file (SHA: …)」の通知行が**改行なしで
  先頭連結**される（今回の新発見。sha256不一致の原因）。正規表現
  /^successfully downloaded text file \(SHA: [0-9a-f]{40}\)/ を剥がして
 から tools.file_system.write_file で書くと、11ファイルすべて
  sha256ピンと一致した。open_url (raw.githubusercontent.com) は一部ファ
  イルで内容が変わる（ロシー）ため使わない。
- push経路: tools.file_system.read_file → tools.github_app.push_files を
  同一プログラム内で結ぶと内容がコンテキストを通らずゼロ転写になる。
  push後はfetch-backしてsha256全件照合。
- e8.logパースはS8行の接頭一致（行末に [CAP ALL-HARD: …] が付き得る）、
  精密クロス表の行は「PURE+1/capopen」等の修飾付き行名で識別
  （修飾なし「PURE+1:」の旧クロス表行は誤照合しない）。

## 決定・方針

- K2012系I(iii)の「cap-open は flip|both（観測ではboth）」は系Nで
  「ちょうどboth」に確定し、cap-open類のmain可能性は消えた。
- 上界 #neither軌道 ≤ hardF″類 は今後の基準値（K1998系Hから更新）。
  長期レーンの実現判定は hard-neither類 39,390（分岐ごとには
  hardFpp表）だけを見ればよい。
- 次候補:
  (a) pos(89,17) の neither軌道の完全決定（上界24・実現2。hardF″=24類
      のうち残り22類の実現判定。e3窓では4点のみ）。
  (b) 55分岐の精密化された上界で最も小さい分岐（neg(377,197) 10・
      pos(41,5) 12・pos(53,17) 12・pos(65,29) 12・pos(85,13) 24・
      pos(181,73) 24 など）の実現判定。
  (c) 2単位族の一般論: j₂ヒストグラム（0:24216 1:23334 2:15708
      3:11800 4:3932 5:368）の構造規則の導出。

## エピステミック状態

- 補題K・系L/M/N は紙証明つき全称（K2022が正本）。
- 95分岐への適用・計数は有限計算（K2023）。
- 上界精密化は #neither軌道 の上界であり大域neither自由の証明では
  ない。実現判定は長期レーン。
- 11×11空盤はUNKNOWN（消費しない）。verdicts不消費。
  check.py/build.py 未実行（repo checkoutなし・パソコン到達不可・
  scheduled task実行）。
