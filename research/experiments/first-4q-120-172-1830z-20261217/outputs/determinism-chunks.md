# Determinism (chunk re-runs, byte-identical)

- q124 s=135 ux[1..12] blocks=4: 3 runs (2 fresh + production c_1.json)
  sha256 a0257467be368e0ae41bf3cd6ff78c0fbf3c8d6ac07449d8799cc19dc73356d4
- q172 s=219 ux[121..132] blocks=4: 2 runs (1 fresh + production c_11.json)
  sha256 ef792537665e509f4fda9936dce5f5c103b594f336d3dd7772a99176dafa6713
- scan walk determinism: visitedF=29,390,799 identical to the published
  1530z scans (156/164 and 104/108/112) at B=4e8.
