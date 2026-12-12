// Exact branch-and-bound for maximum safe set size on a hexagonal
// Eisenstein patch instance (points + forbidden quads as JSON).
// Usage: bnb <instance.json> <node_limit>
// Prints one JSON line with size, exhausted flag, nodes, witness indices.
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
	m        int
	blockers [][][3]int // per point: forbidden triples (as 3 point indices)
	order    []int
	best     int
	bestMask uint64
	nodes    uint64
	limit    uint64
	exceeded bool
)

func canAdd(mask uint64, p int) bool {
	for _, t := range blockers[p] {
		tm := uint64(1<<uint(t[0])) | uint64(1<<uint(t[1])) | uint64(1<<uint(t[2]))
		if mask&tm == tm {
			return false
		}
	}
	return true
}

func rec(mask uint64, pos int) {
	if exceeded {
		return
	}
	nodes++
	if nodes > limit {
		exceeded = true
		return
	}
	cur := bits.OnesCount64(mask)
	if cur+(m-pos) <= best {
		return
	}
	if pos == m {
		if cur > best {
			best = cur
			bestMask = mask
		}
		return
	}
	p := order[pos]
	if canAdd(mask, p) {
		rec(mask|(uint64(1)<<uint(p)), pos+1)
	}
	rec(mask, pos+1)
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
	blockers = make([][][3]int, m)
	deg := make([]int, m)
	for _, q := range inst.Quads {
		for _, p := range q {
			var t [3]int
			k := 0
			for _, r := range q {
				if r != p {
					t[k] = r
					k++
				}
			}
			blockers[p] = append(blockers[p], t)
			deg[p]++
		}
	}
	order = make([]int, m)
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(a, b int) bool { return deg[order[a]] > deg[order[b]] })
	// greedy seed in degree order
	var gmask uint64
	for _, p := range order {
		if canAdd(gmask, p) {
			gmask |= uint64(1) << uint(p)
		}
	}
	best = bits.OnesCount64(gmask)
	bestMask = gmask
	rec(0, 0)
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
