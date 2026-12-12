#!/usr/bin/env python3
# verify_xcheck_1020z.py -- third-party re-verification of the published
# n11-19299-laneside-xcheck-0810z-20261212 kit, from this kit's byte-copy
# (input/kit0810z/), against embedded sha256 + git-blob-SHA origin pins.
# Deterministic, stdlib only. Run twice; outputs must be byte-identical.
#
# Axes:
#  X1: all 41 kit0810z files re-hash == the 0810z MANIFEST-sha256 pins
#      (40 entries + the MANIFEST itself, embedded below).
#  X2: all 41 git blob SHA-1s == the origin pins observed on main at
#      52bafc2d-era main (kit published by commit bc091a00).
#  X3: the 0810z verifier re-run twice from input/kit0810z/input
#      (self-contained mode), run1==run2, byte-identical to the kit's
#      own published transcripts and to this kit's output/ transcripts.
#  X4: FINAL line == FINAL19299LANESIDE_OK=12 BAD=0 PENDING=0.
#
# Epistemic: no verdict consumed; WIN/LOSS adjudication chain-owner only;
# nodes are df-pn ledger counts; 11x11 UNKNOWN; check.py/build.py not run.

import hashlib
import os
import subprocess
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(KIT, "input", "kit0810z")

# (relative path, sha256, git blob sha1) -- 41 entries
PINS = [
    ("MANIFEST-sha256", "f5c7aa8ea64783dfd3f0f871347ca3e9b8a6be33e13e5b622a53470eb76796ab", "ed85436438d9e6ad21db876f6007f1dab105eca2"),
    ("README.md", "86836e5382b182bac906e6560d40410f768f598ed88b3d0244336730782e8b76", "e79e3ff6bc868be610c2a028b9a30a36d77a0791"),
    ("input/obligations-19299.csv", "2e8d54207a6621cec5d56b87d301202e9ce6b19d624980d4df9bd77ebd4c9e62", "cc0d847145de59612cad1184034898b5b6635653"),
    ("input/r6791.15000000.pp1.out", "4e74bd400d5ad39f92ed11c1907397d3259f0336368f6d6c947b672bf6da1be4", "b76c91c4b04901298800aa907939a397cfa01006"),
    ("input/r6791.15000000.pp2.out", "d065346b1addb8df492ee4970523605eca96b2a28ec342c9c141a322d1ea04b7", "6a43d8e70e3238d3776d723272252b00836ba5f6"),
    ("input/r6791.15000000.pp3.out", "d065346b1addb8df492ee4970523605eca96b2a28ec342c9c141a322d1ea04b7", "6a43d8e70e3238d3776d723272252b00836ba5f6"),
    ("input/r6791.15000000.pp4.out", "4e74bd400d5ad39f92ed11c1907397d3259f0336368f6d6c947b672bf6da1be4", "b76c91c4b04901298800aa907939a397cfa01006"),
    ("input/r6791.done", "4ad7d1ba4864642079b5ac11da803f54432041ec0f02b69c18dbc20aec8347bc", "6c1dfb1eb65946c7d1b2bbf7cdc9af0b1f22aaa0"),
    ("input/r6791.third.A.15000000", "51c7ce23d11cf158990924fb1fc84fef76fec90ba9771a8be7b3b931e1e227ee", "f7fe9c641aa5560539778ea0937a3a2a8f3be640"),
    ("input/r6791.third.B.15000000", "5a9d51b77eaf546337714fb42a317723884360042fba54b6ae22e19080155fd1", "9e28721a1bc821f673c80c965ca4405dbf7bb009"),
    ("input/r6791.third.done", "02f63de37e59731561e8e07eaaf72d04d6afb263acb716d46ba6dede9dcc85a1", "1bbbadf20567ef78792abc058a235af22caeb1db"),
    ("input/r6793.15000000.pp1.out", "a234613acd6c870e8ab564fb7b57f37cd09de949a0fc027f7c247429424d8f47", "9028cbb0ecfe64fd603a0971290040a88d7a2d47"),
    ("input/r6793.15000000.pp2.out", "c14ac50db5fc43b18ce66cd3191ec5dbc201017ca7502cd713b37a8915c59ddf", "6de819611c9f0d78111d2e44be732261e02bcc1a"),
    ("input/r6793.15000000.pp3.out", "1c2c14970e299ddc3eec95fcdfe9e855e8e27bd5d82017dad138eebc8f6d543f", "bd516a6da671e0deafacc62c6198fce35a5c3653"),
    ("input/r6793.15000000.pp4.out", "1c2c14970e299ddc3eec95fcdfe9e855e8e27bd5d82017dad138eebc8f6d543f", "bd516a6da671e0deafacc62c6198fce35a5c3653"),
    ("input/r6793.done", "203e8f37b56acdf800d3f39ec074174b57b22f5e9c8e958193a32e001c778825", "c2d40e539f1cc77af679b77d661d2850629ef588"),
    ("input/r6793.third.A.15000000", "4678c6e47a497d14793ebad08951090b919eab721ff3739fc91c8ea02e53c907", "60f8313e8bdbe5095f2d6d93aec77f2e36772028"),
    ("input/r6793.third.B.15000000", "c2bc6efe5f9080d71d3318b67cb618e1241cd1bf7e0273a306cf3a8b1486570e", "e694df8a938409f023733a948b0d96bea7eb7823"),
    ("input/r6793.third.done", "fb389b6bcd0a0cc1f0a9ec9012452989efd2a262bec93788104e182234b06f00", "eaa23e6cbfd75527abf7a6f5bdca28a97b11e952"),
    ("input/r6810.15000000.pp1.out", "f7121e45af53815cca4a15d051b0d4fcc5aabf8744fc0fd91f257ec424753262", "ca80c388288d62f168757fe5597ae1e6d62e5709"),
    ("input/r6810.15000000.pp2.out", "f7121e45af53815cca4a15d051b0d4fcc5aabf8744fc0fd91f257ec424753262", "ca80c388288d62f168757fe5597ae1e6d62e5709"),
    ("input/r6810.15000000.pp3.out", "f7121e45af53815cca4a15d051b0d4fcc5aabf8744fc0fd91f257ec424753262", "ca80c388288d62f168757fe5597ae1e6d62e5709"),
    ("input/r6810.15000000.pp4.out", "f7121e45af53815cca4a15d051b0d4fcc5aabf8744fc0fd91f257ec424753262", "ca80c388288d62f168757fe5597ae1e6d62e5709"),
    ("input/r6810.done", "5148bf5fc2793e727e63f4d5b07c715ebe2b20fdd10531778853acc78bf90b89", "d7e9e835633b4cc49d1e5e29efc20c660d5ebfb5"),
    ("input/r6810.third.A.15000000", "c2a02e21faa0fa6b7aba6a923d9f66369a839b7dac6019e8e40531fd0532c685", "03770f9014e739e91adc2f6f3632f98f3dab5c25"),
    ("input/r6810.third.B.15000000", "8e47ec4e4e98fb98c85d3e396c22f59c8c4c851051e6a3d1a62cfbfe2a5a8d5d", "3f7b60815ec4360b133fd213c3eb4deb1896c228"),
    ("input/r6810.third.done", "26c9cef45b47b8ff33fc50a6b7982a0a6b11c7a16b1c2af2f2d5ea7eccb38a8d", "711aeb559beb780c4186b7c7c7345f43a5ae99ff"),
    ("input/r6822.15000000.pp1.out", "80c2196ed9b22c40ba253f47449e06d2665cd1b80ff1a386e13dd7e5b142ffdb", "c8c4fd37b1c5c8673c685742b1ac72e52bcbfb9e"),
    ("input/r6822.15000000.pp2.out", "80c2196ed9b22c40ba253f47449e06d2665cd1b80ff1a386e13dd7e5b142ffdb", "c8c4fd37b1c5c8673c685742b1ac72e52bcbfb9e"),
    ("input/r6822.15000000.pp3.out", "80c2196ed9b22c40ba253f47449e06d2665cd1b80ff1a386e13dd7e5b142ffdb", "c8c4fd37b1c5c8673c685742b1ac72e52bcbfb9e"),
    ("input/r6822.15000000.pp4.out", "80c2196ed9b22c40ba253f47449e06d2665cd1b80ff1a386e13dd7e5b142ffdb", "c8c4fd37b1c5c8673c685742b1ac72e52bcbfb9e"),
    ("input/r6822.done", "4a31aa0cc273b28247b2232b78b931aefe9507c3312658f3b2884383b06d3d56", "ae4a94a091777f151567775d03565b31ffcd589f"),
    ("input/r6822.third.A.15000000", "46f7a13fa957072af3fd253c44b7e07dd9b3f4ac86303551470c7775f87523d5", "967bbc2ecb4ec2aa23a6609edd4294a69c6f574f"),
    ("input/r6822.third.B.15000000", "9bf5ad1f9f3dabe98282ab90a9d9a854cff4c009b8c0a1a464fdc41fab63df35", "4c4632bded9edd9ffb995fb7ede9151f41a7b152"),
    ("input/r6822.third.done", "a732e19a1700bf951adc3962ce61ee953f78f359233f0047c82c3dcd5c9f5137", "26b68d25a4285aa18f49c4738fdcf652fc8a2edf"),
    ("output/determinism.txt", "c4260c030d71cbd47a689b693df706cd73f9bc0e2a80e0d11fa3c595085fe2b9", "4601866357ddeef71ce015ae081d3bdfd898f2ca"),
    ("output/run-sc1.log", "bdcaeb1850d6d46c0bb9cff3168664b3c75b6baa5576973b0f661029a77fdaf8", "f0d94e77cf793372535175bd5d29e0ec6aae925d"),
    ("output/run-sc2.log", "bdcaeb1850d6d46c0bb9cff3168664b3c75b6baa5576973b0f661029a77fdaf8", "f0d94e77cf793372535175bd5d29e0ec6aae925d"),
    ("output/run1.log", "b83621604d32b3676c854ab6916b845d951964946d7ed7f8f192f2653b2ba48a", "2042e00a7da824269d4079ad0858599b9aa0167d"),
    ("output/run2.log", "b83621604d32b3676c854ab6916b845d951964946d7ed7f8f192f2653b2ba48a", "2042e00a7da824269d4079ad0858599b9aa0167d"),
    ("scripts/verify_19299_laneside.py", "21be3e1a64da7aa8f91d4dfcfce1b5374ef0f7c849020582faca2c08477c24e2", "815587efec6b582cb397d5953e9009f2d57dbbcd"),
]

OK = 0
BAD = 0


def ok(msg):
    global OK
    OK += 1
    print("OK   %s" % msg)


def bad(msg):
    global BAD
    BAD += 1
    print("BAD  %s" % msg)


def main():
    print("# verify_xcheck_1020z.py -- third-party rerun of the 0810z kit")
    # X1 + X2: hash and origin pins
    for rel, s256, bsha in PINS:
        p = os.path.join(SRC, rel)
        try:
            data = open(p, "rb").read()
        except OSError:
            bad("missing %s" % rel)
            continue
        h = hashlib.sha256(data).hexdigest()
        g = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        if h != s256:
            bad("sha256 %s: %s != %s" % (rel, h, s256))
        elif g != bsha:
            bad("blob %s: %s != %s" % (rel, g, bsha))
        else:
            ok("%s sha256+blob origin exact" % rel)
    # X3: re-run the 0810z verifier twice, self-contained
    env = dict(os.environ)
    env["LANE_OUTPUT_DIR"] = os.path.join(SRC, "input")
    script = os.path.join(SRC, "scripts", "verify_19299_laneside.py")
    runs = []
    for i in (1, 2):
        r = subprocess.run([sys.executable, script], env=env,
                           capture_output=True, text=True)
        if r.returncode != 0:
            bad("verifier run %d exit %d" % (i, r.returncode))
        runs.append(r.stdout)
    def nomode(s):
        # byte-identity modulo the "# mode:" line (path-bearing, by design;
        # same convention as the 0810z kit README)
        return "\n".join(l for l in s.splitlines() if not l.startswith("# mode:"))
    if runs[0] != runs[1]:
        bad("verifier run1 != run2 (not deterministic)")
    else:
        ok("verifier rerun x2 byte-identical")
    for name, p in (("run-sc1.log", os.path.join(SRC, "output", "run-sc1.log")),
                    ("run-sc2.log", os.path.join(SRC, "output", "run-sc2.log")),
                    ("xcheck-run1.log", os.path.join(KIT, "output", "xcheck-run1.log")),
                    ("xcheck-run2.log", os.path.join(KIT, "output", "xcheck-run2.log"))):
        try:
            t = open(p).read()
        except OSError:
            bad("transcript absent: %s" % name)
            continue
        if nomode(t) == nomode(runs[0]):
            ok("fresh rerun byte-identical to published %s (modulo # mode: line)" % name)
        else:
            bad("fresh rerun != published %s" % name)
    # X4: FINAL line
    final = runs[0].strip().splitlines()[-1]
    if final == "FINAL19299LANESIDE_OK=12 BAD=0 PENDING=0":
        ok("FINAL line exact: %s" % final)
    else:
        bad("FINAL line: %s" % final)
    print("XCHECK1020Z_OK=%d BAD=%d" % (OK, BAD))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
