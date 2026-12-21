id: K2323-RENUMBERED
title: "取り消し（番号衝突の解消）: この番号K2323は並走セッションのMASTER族全称証明（K2323-master-universal.md、commit 4a249cca）が先に使用した。本セッションのJ・N族証明アイテムは **K2324-sporadic-jn-proofs.md** に振り直した（内容は同一・idのみ変更）。衝突検出は本セッションのpush後（commit ec373bba）。"
kind: erratum
status: renumbered
date: 2026-12-14
topics: [k-number-collision, parallel-session, erratum]
aliases: [k2323-sporadic-jn-tombstone]
relations:
  - type: renumbered-to
    target: K2324
    note: "J・N族の記号証明（9族完結）はK2324として正本化。"
  - type: collides-with
    target: K2323
    note: "並走セッションのMASTER族全称証明がK2323を先に取得（4a249cca）。"
artifacts: []
