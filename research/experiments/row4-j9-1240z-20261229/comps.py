"""comps.py - descending compositions of s into exactly k parts."""
def comps_with_k(s, k):
    out = []
    def rec(rem, parts, mx, cur):
        if parts == 1:
            out.append(tuple(cur + [rem]))
            return
        # x from min(mx, rem-parts+1) down to ceil(rem/parts)
        hi = min(mx, rem - parts + 1)
        lo = -(-rem // parts)  # ceil
        for x in range(hi, lo - 1, -1):
            cur.append(x); rec(rem - x, parts - 1, x, cur); cur.pop()
    rec(s, k, s, [])
    return out
