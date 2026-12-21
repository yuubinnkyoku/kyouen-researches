# K1485 — 単項 hyperoval センサス member の完全 o-equivalence 帰属

- **kind**: computation
- **status**: computed
- **date**: 2026-11-30
- **aliases**: monomial hyperoval o-equivalence attribution; Theorem 2.13 six-fold closure; beyond-classical exponents are known-construction equivalents; Glynn Theorem 2.14 computational confirmation h=5..10
- **depends_on**: K1481, K1482, K1483, K1484
- **artifacts**: research/experiments/ag2q-mono-hyperoval-oequivalence-20261130/
- **scope**: q ∈ {32,64,128,256,512,1024}; census member 集合と既知構成 seed (translation 2^i, Segre 6, Glynn σ+γ・3σ+4, CN3 q−2) の六変換閉包 {n, 1/n, 1−n, 1/(1−n), n/(n−1), (n−1)/n} (mod q−1) の精確一致
- **relations**: resolves K1481–K1484 残務 (a) o-equivalence 判定・(b) beyond-classical の文献同定 (erratum: 同値表現)・(d) Glynn (1982) 整合確認 (Theorem 2.14 の h=5..10 計算的確認)

## 主張

q ∈ {32,...,1024} の各 census member 集合は、既知構成 seed の
Theorem 2.13 六変換閉包と**精確一致** (両方向 missing=[] extra=[])。

系 (**K1481–K1484 への erratum**): 「beyond-classical」と記述した追加指数は
すべて既知構成 (主に translation 2^3 軌道) の正規化同値表現であり、
新規 hyperoval 類型は存在しない。Glynn (1982) Theorem 2.14 (h ≤ 28 は
既知構成のみ) と完全整合。

## 軌道分割 (計算事実)

| q | h | 軌道 |
|---|---|---|
| 32 | 5 | T2^1{2,16,30} T2^2{4,8,10,22,24,28} Segre{6,26} (Glynn(24) は T2^2 と合流) |
| 64 | 6 | T2^1{2,32,62} (全 member regular 同値) |
| 128 | 7 | T2^1{2,64,126} T2^2{4,32,42,86,96,124} T2^3{8,16,18,110,112,120} Segre{6,22,52,76,106,122} Glynn{20,108} |
| 256 | 8 | T2^1{2,128,254} T2^3{8,32,74,182,224,248} |
| 512 | 9 | T2^1{2,256,510} T2^2{4,128,170,342,384,508} T2^4{16,32,34,478,480,496} Segre{6,86,102,410,426,506} Glynn{46,100,160,352,412,466} |
| 1024 | 10 | T2^1{2,512,1022} T2^3{8,128,146,878,896,1016} |

- q=256 の {74,224},{182,248}・q=1024 の {146,1016},{878,896} は
  translation 2^3 軌道の要素。「偶数 h で追加 2 対」の観察は
  偶数 h では translation 軌道のみが存在し 2^3 軌道が常に 6 要素を
  持つことの構造的帰結。
- q=128 の追加 5 対・q=512 の追加 7 対もすべて translation/Segre/Glynn
  軌道の要素。

## 出典と依存の区別

- 六変換の projective equivalence は外部定理 (Theorem 2.13; Brown 講義
  ノート https://cage.ugent.be/~fdc/intensivecourse2/brown_2.pdf §2.3.1 経由)
  として引用。本項が証明するのは **指数集合としての精確一致** (純計算) であり、
  「projectively equivalent」という帰属は外部定理依存。
- Theorem 2.14 との整合は計算的確認 (h=5..10)。一次資料の文言確認は別レーン。

## 検証

probe 6 checks (census == 閉包, missing=[] extra=[] 各 q)・verify 12 checks
(独立実装: brute-force 逆元で census ⊆ closure と closure ⊆ census を
直接照合) ALL_OK・両 2 走 byte 同一。開発バグ (orbit6 の (n−1)/n 誤実装)
は PROOF.md §6 に開示、成果物は修正済み版のみ保存。

## 限界・次課題

- 精確一致は有限 q ∈ {32,...,1024} の計算事実。全 q への一般化は
  Theorem 2.13/2.14 (外部) と軌道構造の一般命題化が必要。
- 次候補: (1) q=2048 (h=11) センサス (M 表 16MiB 上限の回避策)、
  (2) h の素因数分解から translation 軌道数・member 総数を予測する
  closed form の命題化と検証。
