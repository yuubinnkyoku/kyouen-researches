# Determinism rerun (q0=160, s=250, chunk r3)

Rerun of the main-run chunk r3 (ux 190..250) with the same script and args:

- raw/chunks/main-q160-s250-r3.json  sha256 b1de00c9a096c007e7ade43c65a85aee8c339348de7f9fde4bdc37f7a3ac6037
- raw/det/q160-s250-r3-rerun.json   sha256 b1de00c9a096c007e7ade43c65a85aee8c339348de7f9fde4bdc37f7a3ac6037

byte-identical (JSON output; the .log files differ only in the `secs` field).

Scan-level determinism: the corn cache [5,4e8] rebuild entry count (10,667,607)
and byte size (128,011,284) match the published 1945z corn-test-build.log values;
corn_build_seg.js [5,1e7] output is sha256-identical to the scan4q.js inline
build (a3b03c2141940209203f3b71f33611eb3559073298ccbfdfc6a1581c29c92040),
reproducing the 1945z compatibility check at a smaller bound.
