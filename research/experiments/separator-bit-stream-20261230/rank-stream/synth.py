import math
# Empty boundary and q disjoint safe cliques of h vertices: all exterior
# components identical, but this example measures unquotiented streaming.
for h in (2,4,8,16,32,64):
 a=[math.comb(h,k) for k in range(1,h+1)]+[0]
 z=max(x+y for x,y in zip(a,a[1:]))
 assert z==math.comb(h+1,(h+1)//2)
 print(h,2**h,1+z)
