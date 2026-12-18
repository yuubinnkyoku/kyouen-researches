# probe-report.md — q0=180 s=810 sizing probes（0230z part1）

本ファイルは 2 本の sizing プローブと 1 件の OOM の記録。OOM の raw log は
ドライバ再起動で上書きされたため、以下に観測内容の要旨を再構成して記録する
（数値は当時の tool 出力から採録・要旨以外の行は未保存）。

## probe-lo（ux[1,30]・blocks=6）

node scripts/config_enum_chunk.js --q0 180 --s 810 --uxlo 1 --uxhi 30 --blocks 6
→ chunks/probe-lo.json（出版）

    {"q0":180,"s":810,"uxlo":1,"uxhi":30,"blocks":6,"pairs":1300507910,
     "survivors":33827540,"uniqueGLocalSum":15861475,"denomExactScans":131898,
     "circles":32,"uvFails":0,"secs":35.9}

- レート: 1.30e9 pairs / 35.9s = **3.62e7 pairs/s**（低 ux 側）
- unique g/行ペア ~32k（低 ux）

## probe-row810（ux[810,810]・blocks=1・--max-old-space-size=850）

node --max-old-space-size=850 scripts/config_enum_chunk.js --q0 180 --s 810 --uxlo 810 --uxhi 810 --blocks 1
→ chunks/probe-row810.json（出版）

    {"q0":180,"s":810,"uxlo":810,"uxhi":810,"blocks":1,"pairs":2130998382,
     "survivors":5821146,"uniqueGLocalSum":3763160,"denomExactScans":67720,
     "circles":65,"uvFails":0,"secs":31.8}

- レート: 2.13e9 pairs / 31.8s = **6.70e7 pairs/s**（最高 ux 行）
- **unique g は 3.76M/行**で単一行ブロックの gList は ~60-100MB 級
  （survivors 5.82M/行・unique/survivor ≈ 0.65）
- 高 ux では divisibility filter の通過率が低下し survivors/行ペア ~7.2k
  （低 ux の ~68k と対照的）→ メモリは高 ux でも 1 行/ブロックで安全

## OOM（chunk r29 ux[784,810]・blocks=6・V8 デフォルトヒープ）

    <--- Last few GCs --->
    [442:0x11ac4000] 67864 ms: Mark-Compact (reduce) 502.2 (520.0) -> 502.1 (513.0) MB
      ... last resort; GC in old space requested
    FATAL ERROR: CALL_AND_RETRY_LAST Allocation failed - JavaScript heap out of memory
    （native stack: OrderedHashMap Rehash / Runtime_MapGrow）

- blocks=6（4.5 行/内部ブロック）では 1 ブロックの gList/gMap が
  ~17M unique g（4.5 × ~3.8M/行）に達し、V8 デフォルトヒープ上限
  （この環境で ~512MB）で OOM。cgroup（1.04GB）到達前の V8 上限が先。
- 対処: **blocks=27（1 行/ブロック）+ --max-old-space-size=700**。
  出力（circles・minSpan5・全意味フィールド）は blocks に依存しない
  （gList/gMap はブロック内 dedup のみで、circleMap の chunk 内 g-dedup と
  boxPoints は行独立）。blocks は uniqueGLocalSum 等の診断値にのみ影響。

## 総 pairs 見積

Σ_{ux=1}^{810}(ux+1) = 329,265・nv = 2,627,640 → **8.653e11 pairs**。
実測レート 3.62e7（低 ux）〜6.70e7（高 ux）pairs/s から完走見積
**約 3.6〜6.6 時間/1 プロセス**（cgroup CPU 1.0 コア）。
