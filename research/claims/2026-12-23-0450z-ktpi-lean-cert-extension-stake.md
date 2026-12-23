# Claim: ktpi lean certificates j=267..452 extension (stake) — 0450z 2026-12-23

Status: STAKED (in progress; per-chunk publication follows)

高速レーン 0333z セッション続き (K2858 完了後の第 2 課題)。
2330z リスト項目 (4) / K2857・K2858 次回レジューム項目:
無条件証明書 (CERT-NOFAIL) の連続範囲を j<=266 から延伸する。

- 対象: j=267..452 (k=5874..9944, 検証済み天井 k=9944 = j=452。
  2330z 実績: k=9944 で 86.5s・k=10846 (j=493) は OOM)
- 道具: ktpi-shadow-1600z キットの ray_pipeline_lean.py +
  ktpi_lean_scan.py (不改変・j=131..266 で実績)・resume-safe
- 期待: 全メンバー CERT-NOFAIL (sweep verdict との一致確認)
- 出版: チャンクごとに slim jsonl を即時出版 (lean 専用 slim:
  minTT/Xw/Xd の sha256+桁数置換)

並走: e42 キット (2250z stake)・n11 battery・丸レーンに触れない。
