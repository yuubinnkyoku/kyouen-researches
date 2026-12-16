X1: published verifier rerun 3x (node v22.23.5, ~5 s/run in this environment)

run1 rc=0  stdout md5 726b9ad1c03c4a63b9db254e0fcc6bd2
run2 rc=0  stdout md5 726b9ad1c03c4a63b9db254e0fcc6bd2
run3 rc=0  stdout md5 726b9ad1c03c4a63b9db254e0fcc6bd2

generated output/log.json (each run): md5 ee9c63e968720d42c0abc7085820d0e8
published output/log.json:            md5 ee9c63e968720d42c0abc7085820d0e8
cmp: byte-identical (3/3 runs)

stdout summary (identical across runs): allPass=true checks=41 n0P=118 n0S=184
n0Pm1=116 n0Sm1=182 marginP118float=2.3050622528509215 marginPm1float=2.0754044438661317
marginSm1float=1.928287149287089 marginS184float=1.7689918181863868 totalCircles=633708

note: script writes ../output/log.json relative to its own directory; an output/
directory must exist (first attempt without it: full computation allPass=true then
ENOENT on write, rc=1, no partial log). The published kit's own environment had
output/ present; not a kit defect.
