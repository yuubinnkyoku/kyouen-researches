import json
old=json.load(open('output/audit.json'))
for n in (18,20):
 mask=(1<<n)-1;best=[-1]*n;counts=[0]*n;at=[None]*n
 def rot(m,j):return ((m<<j)|(m>>(n-j)))&mask
 def dfs(j,a,used,s1,s2,s3,s4):
  if j==n:
   miss=mask^s4
   while miss:
    b=miss&-miss;c=b.bit_length()-1;miss-=b
    if a>best[c]:best[c]=a;counts[c]=1;at[c]=[used]
    elif a==best[c]:
     counts[c]+=1
     if counts[c]<=2:at[c].append(used)
   return
  dfs(j+1,a,used,s1,s2,s3,s4)
  dfs(j+1,a+1,used|1<<j,s1|(1<<j),s2|rot(s1,j),s3|rot(s2,j),s4|rot(s3,j))
 dfs(0,0,0,0,0,0,0)
 assert [(b,c) for b,c in zip(best,counts)]==[tuple(x) for x in next(s['by_target'] for s in old['cyclic'] if s['order']==n)]
 for c in range(1,n,2):assert set(at[c])=={mask//3,2*(mask//3)}
 print(n,best,counts)
