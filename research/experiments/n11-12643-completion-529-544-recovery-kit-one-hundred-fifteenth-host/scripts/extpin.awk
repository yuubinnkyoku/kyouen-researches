# inserts NEWROW at its sorted position; sort key = (len(lo) NUMERIC, lo STR, len(hi) NUMERIC, hi STR)
BEGIN { FS=","; split(NEWROW, n, ","); nlo = n[2]; nhi = n[3]; inserted = 0 }
function cmp_gt(lo, hi, nlo2, nhi2,  a) {
  if (length(lo) != length(nlo2)) return (length(lo) + 0) > (length(nlo2) + 0)
  if (lo != nlo2) return lo > nlo2
  if (length(hi) != length(nhi2)) return (length(hi) + 0) > (length(nhi2) + 0)
  return hi > nhi2
}
NR == 1 { print; next }
!inserted { if (cmp_gt($2, $3, nlo, nhi)) { print NEWROW; inserted = 1 } }
{ print }
END { if (!inserted) print NEWROW }
