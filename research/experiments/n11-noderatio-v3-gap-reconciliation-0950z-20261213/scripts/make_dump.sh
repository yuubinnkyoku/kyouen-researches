#!/bin/bash
# make_dump.sh -- re-derive donedump.txt (all lane .done/.third.done contents)
# from the shared knowledge mount, for independent re-verification of the
# noderatio v3 analysis (kit: n11-noderatio-v3-gap-reconciliation-0950z-20261213).
# NOTE: in-flight lanes keep appending rows; a fresh run will differ from the
# pinned snapshot (sha256 below) by exactly the rows landed after 09:24:40Z.
# To reproduce the pinned snapshot byte-identically, the in-flight lanes
# (183rd/20423, 174th/4137) must be excluded or compared row-by-row.
K=/home/user/knowledge/kyouen-research
find $K -name "*.done" -o -name "*.third.done" | sort > /tmp/donelist.txt
while read -r f; do printf '%s\t' "$f"; cat "$f"; echo; done < /tmp/donelist.txt > donedump.txt
sha256sum donedump.txt
# pinned snapshot (2026-12-13 09:24:40Z): a29ca4da48746b989cc1e863a143ab34f2503110be80870bed198306d24816eb
