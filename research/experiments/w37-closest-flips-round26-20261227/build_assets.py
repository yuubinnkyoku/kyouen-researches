import json,numpy as np
root='research/experiments/'
d=json.load(open(root+'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json'))
mh=d['mask_hex']; S=np.load(root+'w37-bminus-round24-20261227/out/S_known.npy')
assert len(mh)==10080
masks=np.array([int(h,16) for h in mh],dtype=object)
# pack uint64 7 words
out=np.zeros((10080,7),dtype='<u8')
for i,m in enumerate(masks):
    for w in range(7): out[i,w]=(int(m)>>(64*w))&((1<<64)-1)
out.tofile('scratch/closest-flips-round26/known10080.bin')
# verify S_known rows correspond
ok=0
for i in range(10080):
    row=np.zeros(400,dtype=np.int8)
    m=int(masks[i])
    for l in range(400): row[l]=(m>>l)&1
    ok += int(np.array_equal(row,S[i]))
print('S_known matches masks',ok)
# verify popcount and loads
print('sizes set',set(int(m).bit_count() for m in masks))
N=np.load(root+'w37-bminus-round24-20261227/out/N.npy')
print('loads unique',np.unique(S@N.T))
lp=np.load(root+'w37-bminus-round24-20261227/out/line_perm_B.npy')
print('B perm involution',np.array_equal(lp[lp],np.arange(400)),'fixed lines',np.where(lp==np.arange(400))[0].tolist())
print('all Bfixed',all(np.array_equal(S[:,lp],S)) if False else np.array_equal(S[:,lp],S))
H=np.load(root+'w37-bminus-round24-20261227/out/H.npy')
print('H check', np.array_equal(H,(N.T@N>0).astype(np.int8)-np.eye(400,dtype=np.int8)), 'degrees',set(H.sum(1).tolist()),'sym',np.array_equal(H,H.T))
# write incidence N row-major and Need line-point maybe not; write H as uint8
H.astype(np.uint8).tofile('scratch/closest-flips-round26/H400.bin')
lp.astype('<i4').tofile('scratch/closest-flips-round26/line_perm_B.bin')
N.astype(np.uint8).tofile('scratch/closest-flips-round26/N400.bin')
print('wrote bins')
