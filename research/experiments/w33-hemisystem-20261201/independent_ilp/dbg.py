def mul(a,b): return ((a[0]*b[0] + 2*a[1]*b[1])%3, (a[0]*b[1]+a[1]*b[0])%3)
F9=[(a,b) for a in range(3) for b in range(3)]
print("F9 size",len(F9))
for a in F9:
    for b in F9:
        if (a,b)==((0,0)): continue
        for s in F9:
            if s==((0,0)): continue
            x1=mul(s,a); x2=mul(s,b)
            if x1==(0,0) and x2==(0,0):
                print("ZERO at",a,b,s)
