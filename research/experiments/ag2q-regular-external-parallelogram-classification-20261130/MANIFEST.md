# MANIFEST — K1442 kit

sha256 (本 commit 時点):

```
a5852f48525ba594cbc4a29163755069d0b3755edca807ad7abdad0320095159  probe_k1442.js
ae4ec554161cdca070308d7292423d87c2f98dd8c89db481d6d072e1249c84fb  verify_k1442.py
92efdea406d060562af921c15d4a70049487763858db2e8ec7526f841953810a  out/probe_k1442.json
dd3ddff472ff26e7b6c238bdc2a1f4b415a75450189aea35fcde8b1cb7f362ac  PROOF.md
50707d5aa9fc17d0d237a5c2457d8b5cf5deef54872cb39696c6b051b681fd1a  README.md
4af867bf2317e34cd0ad22a29f4fffa6e6cedda0955eee9a4b773075c7fb11d5  fresh_run.sh
```

検証済み事項:
- probe 2 走 byte 同一（JSON sha256 上記）
- verify_k1442.py 2 走出力 byte 同一（sha256 360bd49a2e5573d62481dcd2c3ea43ea745c647cffd6a9d15a23bc64c5e859b7、56 OK / 0 FAIL）
- fresh_run.sh（probe 再実行 + 検証器）exit 0、JSON 再生成同一
