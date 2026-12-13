// Branch and bound v3: same propagation bound as ../solver/bnb2.go but with
// 128-bit (two-word) masks, supporting boards up to 128 points (rhombus
// n=9 has 81, n=10 has 100).  Search order, greedy seed and bound are
// identical to v2, so node counts on boards with <=64 points must reproduce
// v2 exactly (control: rhombus n=8 = 466,956,216 nodes, size 16).
//
// Usage: bnb3 <instance.json> <node_limit>
// Instance: {"points": [[..],..], "quads": [[a,b,c,d],...]} with indices < 128.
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

type mask128 struct{ lo, hi uint64 }

func bit(i int) mask128 {
	if i < 64 {
		return mask128{uint64(1) << uint(i), 0}
	}
	return mask128{0, uint64(1) << uint(i-64)}
}
func (a mask128) or(b mask128) mask128  { return mask128{a.lo | b.lo, a.hi | b.hi} }
func (a mask128) and(b mask128) mask128 { return mask128{a.lo & b.lo, a.hi & b.hi} }
func (a mask128) andNot(b mask128) mask128 {
	return mask128{a.lo &^ b.lo, a.hi &^ b.hi}
}
func (a mask128) has(i int) bool {
	if i < 64 {
		return a.lo&(uint64(1)<<uint(i)) != 0
	}
	return a.hi&(uint64(1)<<uint(i-64)) != 0
}
func (a mask128) popcount() int { return bits.OnesCount64(a.lo) + bits.OnesCount64(a.hi) }

var (
	m         int
	quadsAt   [][]mask128
	orderList []int
	suffix    []mask128
	best      int
	bestMask  mask128
	nodes     uint64
	limit     uint64
	exceeded  bool
)

func newlyBlocked(mask mask128, x int) mask128 {
	var out mask128
	nm := mask.or(bit(x))
	for _, qm := range quadsAt[x] {
		rem := qm.andNot(nm)
		if rem.popcount() == 1 {
			out = out.or(rem)
		}
	}
	return out
}

func rec(mask mask128, blocked mask128, pos int) {
	if exceeded {
		return
	}
	nodes++
	if nodes > limit {
		exceeded = true
		return
	}
	cur := mask.popcount()
	avail := suffix[pos].andNot(blocked).andNot(mask).popcount()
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
	if !blocked.has(p) {
		nb := blocked.or(newlyBlocked(mask, p))
		rec(mask.or(bit(p)), nb, pos+1)
		if exceeded {
			return
		}
	}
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
	if m > 128 {
		panic("m>128 unsupported")
	}
	quadsAt = make([][]mask128, m)
	deg := make([]int, m)
	for _, q := range inst.Quads {
		var qm mask128
		for _, p := range q {
			qm = qm.or(bit(p))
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
	suffix = make([]mask128, m+1)
	for i := m - 1; i >= 0; i-- {
		suffix[i] = suffix[i+1].or(bit(orderList[i]))
	}
	{
		var mask, blocked mask128
		for _, p := range orderList {
			if !blocked.has(p) {
				blocked = blocked.or(newlyBlocked(mask, p))
				mask = mask.or(bit(p))
			}
		}
		best = mask.popcount()
		bestMask = mask
	}
	rec(mask128{0, 0}, mask128{0, 0}, 0)
	var witness []int
	for p := 0; p < m; p++ {
		if bestMask.has(p) {
			witness = append(witness, p)
		}
	}
	out, _ := json.Marshal(map[string]any{
		"size": best, "exhausted": !exceeded, "nodes": nodes, "witness_idx": witness,
	})
	fmt.Println(string(out))
}
