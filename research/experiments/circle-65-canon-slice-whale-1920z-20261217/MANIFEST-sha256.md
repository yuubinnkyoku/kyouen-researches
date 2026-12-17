# MANIFEST-sha256 — circle-65-canon-slice-whale-1920z-20261217 (final)

# whale 96599 COMPLETE (first of 46 whale-band orbits). 11x11 empty board UNKNOWN; verdicts not consumed.

# seed = research/experiments/circle-65-canon-slice-whale-1430z-20261217/output/whale-96599.jsonl (957,251B, published WITHOUT trailing LF; append LF before use as --out seed)

# rebuild (no large-file fetch needed): cat seed+LF increment increment2 > record.jsonl; phase A (canon65par.js canon-slice65 --thresh 1e9 --only empty, seconds); progress65 must reproduce doneC==e, cyclic 0, proof values
# full record = 4 line-boundary parts (each <1MB, fetchable via get_file_contents):
#   cat whale-96599-complete.part1of4.jsonl part2of4 part3of4 part4of4 > whale-96599-complete.jsonl  (REASSEMBLE-IDENTICAL verified)

5a939da17f49211a0f302eb0d62d4f11a8ecbe080ccba771caa799d43b815293  3772027  whale-96599-complete.jsonl (= concat of the 4 parts below; not published as a single file — a 63,935B truncated single-file attempt was deleted same-session)
41764ee60d2f87e1d57c24f41e50fb121c635d103c49a0424a2190e703e112b1   943184  output/whale-96599-complete.part1of4.jsonl  # git blob 959af7d79e33038cb36fa3c6dec998bdffb4531d
bae94eaa3628f988bf996a959b89186fb07167b43e1b278763f902a49378aee3   942863  output/whale-96599-complete.part2of4.jsonl  # git blob 595d97945b7117eda59e5a135203acdc79a5538a
28acc40596ee04016512cee5f98f0e343ebc033d0db166216118c70acfb28cd5   943004  output/whale-96599-complete.part3of4.jsonl  # git blob f80d5d6f5ff5dd71c2509a5b021b79b71fb5257f
6025e087d64a6c161cb80b409018a4d6907c8713ebc1a1049ab172bfbaa345bc   942976  output/whale-96599-complete.part4of4.jsonl  # git blob c327ae5ff579e3b5637490964647fc4a020673cf
e2059a1a802da37191cca073a3c4283acefe037ceb48c516018089965a31398b   741125  output/whale-96599-increment.jsonl        # progress push 2 increment: 1,405 dones (34.65%->51.46%)
adf33cab4cd95bb4b0131cdfbcf135d054163b2ce430faf95780d796374be899   782452  output/whale-96599-increment2.jsonl      # completion increment: 1,472 dones (51.46%->100%) — git blob 64968f8aaf4410a0dde9237341649262f22a06b2 (republished: first attempt was a 63,526B truncated blob, own-bug #3 in session log)
d09c0efe60fd6bd96be2f9eae209580fe2380c1e33bb94a9eed98a9d91f8add6     5091  output/completion-verification.json  # verification battery: progress65 + independent sum + 16/16 byte xcheck + rebuild procedure
0bea982185cf543fce9e82809dcbfba6edb74017d9b30a6b2a359918240243fe      305  output/progress-96599.json              # final progress65 snapshot (supersedes 51.46% snapshot of push 2)
