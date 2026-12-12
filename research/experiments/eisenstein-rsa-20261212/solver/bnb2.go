// Branch and bound v2: propagation bound.
// bound(node) = |mask| + #{undecided, unblocked points}; a point is blocked
// when some forbidden triple (quad minus that point) is fully in mask.
// Blocked set is maintained as a uint64 bitmask passed down the recursion;
// suffix masks give the undecided set per position.  Stronger than the
// plain remaining-count bound of ../eisenstein-hexpatch-20261212/solver/bnb.go.
//
// Usage: bnb2 <instance.json> <node_limit>
// Instance: {"points": [[..],..], "quads": [[a,b,c,d],...]} with indices < 64.
// Prints one JSON line: size, exhausted, nodes, witness_idx.
package main

import (
	"encoding/json"
	"fmt"
	"math/bits"
	"os"
	"sort"
	"strconv"
)

type Instance struct {
	Points [][2]int `json:"points"`
	Quads  [][4]int `json:"quads"`
}

var (
	m         int
	quadsAt   [][]uint64 // per point: quad masks containing it
	orderList []int
	suffix    []uint64 // suffix[pos] = bitmask of orderList[pos:]
	best      int
	bestMask  uint64
	nodes     uint64
	limit     uint64
	exceeded  bool
)

// newlyBlocked returns points blocked by including x into mask
// (points p != x, p not in mask, with a quad {p} u T, T subset of mask u {x}).
func newlyBlocked(mask uint64, x int) uint64 {
	var out uint64
	nm := mask | (uint64(1) << uint(x))
	for _, qm := range quadsAt[x] {
		rem := qm &^ nm // points of quad not yet in mask (excluding x itself now in)
		if bits.OnesCount64(rem) == 1 {
			out |= rem // the single remaining point is blocked
		}
	}
	return out
}

func rec(mask uint64, blocked uint64, pos int) {
	if exceeded {
		return
	}
	nodes++
	if nodes > limit {
		exceeded = true
		return
	}
	cur := bits.OnesCount64(mask)
	avail := bits.OnesCount64(suffix[pos] &^ blocked &^ mask)
	if cur+avail <= best {
		return
	}
	if pos == m {
		if cur > best {
			best = cur
			bestMask = mask
		}
		return
	}
	p := orderList[pos]
	// include branch (only if p not blocked)
	if blocked&(uint64(1)<<uint(p)) == 0 {
		nb := blocked | newlyBlocked(mask, p)
		rec(mask|(uint64(1)<<uint(p)), nb, pos+1)
		if exceeded {
			return
		}
	}
	// exclude branch
	rec(mask, blocked, pos+1)
}

func main() {
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		panic(err)
	}
	limit, _ = strconv.ParseUint(os.Args[2], 10, 64)
	var inst Instance
	if err := json.Unmarshal(data, &inst); err != nil {
		panic(err)
	}
	m = len(inst.Points)
	if m > 64 {
		panic("m>64 unsupported")
	}
	quadsAt = make([][]uint64, m)
	deg := make([]int, m)
	for _, q := range inst.Quads {
		var qm uint64
		for _, p := range q {
			qm |= uint64(1) << uint(p)
			deg[p]++
		}
		for _, p := range q {
			quadsAt[p] = append(quadsAt[p], qm)
		}
	}
	orderList = make([]int, m)
	for i := range orderList {
		orderList[i] = i
	}
	sort.Slice(orderList, func(a, b int) bool { return deg[orderList[a]] > deg[orderList[b]] })
	suffix = make([]uint64, m+1)
	for i := m - 1; i >= 0; i-- {
		suffix[i] = suffix[i+1] | (uint64(1) << uint(orderList[i]))
	}
	// greedy seed in degree order (with blocking)
	{
		var mask, blocked uint64
		for _, p := range orderList {
			if blocked&(uint64(1)<<uint(p)) == 0 {
				blocked |= newlyBlocked(mask, p)
				mask |= uint64(1) << uint(p)
			}
		}
		best = bits.OnesCount64(mask)
		bestMask = mask
	}
	rec(0, 0, 0)
	var witness []int
	for p := 0; p < m; p++ {
		if bestMask&(uint64(1)<<uint(p)) != 0 {
			witness = append(witness, p)
		}
	}
	out, _ := json.Marshal(map[string]any{
		"size": best, "exhausted": !exceeded, "nodes": nodes, "witness_idx": witness,
	})
	fmt.Println(string(out))
}
