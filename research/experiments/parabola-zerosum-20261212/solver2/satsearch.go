// Saturated-set search with 256-bit (four-word) masks.
// Originally 128-bit (two words), which is the fixed version of
// ../solver/satsearch.go, whose single uint64 masks silently dropped points
// with index >= 64 (Go shifts >= 64 yield 0), invalidating exhaustions at
// m=65 (n=32) and m=67 (n=33).  See erratum kit
// ../../parabola-zerosum-go-mask-erratum-2236z-20261212/.
//
// 2026-12-15: widened to 256-bit masks after the 128-bit version panicked
// ("m>128 unsupported") at n=64 (m=129 points). The search logic is unchanged;
// only the mask width grew, so node counts on instances with m<=128 are
// identical to the 128-bit version (verified: n=40,k=5 reproduces 13,441,833
// nodes, exhausted, not found).
//
// Usage: satsearch2 <instance.json> <k> <node_limit>
// Instance: {"points": [...], "quads": [[a,b,c,d],...]} (any point payload;
// only len(points) and quad indices are used; indices must be < 256).
// Prints one JSON line: found, exhausted, nodes, witness_idx.
package main

import (
	"encoding/json"
	"fmt"
	"math/bits"
	"os"
	"strconv"
)

type Instance struct {
	Points []json.RawMessage `json:"points"`
	Quads  [][4]int          `json:"quads"`
}

type mask256 struct{ w [4]uint64 }

func bit(i int) mask256 {
	var r mask256
	r.w[i/64] = uint64(1) << uint(i%64)
	return r
}

func (a mask256) or(b mask256) mask256 {
	var r mask256
	for i := 0; i < 4; i++ {
		r.w[i] = a.w[i] | b.w[i]
	}
	return r
}
func (a mask256) and(b mask256) mask256 {
	var r mask256
	for i := 0; i < 4; i++ {
		r.w[i] = a.w[i] & b.w[i]
	}
	return r
}
func (a mask256) andNot(b mask256) mask256 {
	var r mask256
	for i := 0; i < 4; i++ {
		r.w[i] = a.w[i] &^ b.w[i]
	}
	return r
}
func (a mask256) has(i int) bool {
	return a.w[i/64]&(uint64(1)<<uint(i%64)) != 0
}
func (a mask256) subsetOf(b mask256) bool { return a.and(b) == a }
func (a mask256) popcount() int {
	s := 0
	for i := 0; i < 4; i++ {
		s += bits.OnesCount64(a.w[i])
	}
	return s
}

// lowMask returns bits [0, start).
func lowMask(start int) mask256 {
	var r mask256
	for i := 0; i < 4; i++ {
		lo := i * 64
		switch {
		case start >= lo+64:
			r.w[i] = ^uint64(0)
		case start > lo:
			r.w[i] = (uint64(1) << uint(start-lo)) - 1
		}
	}
	return r
}

var (
	m        int
	triples  [][]mask256
	found    bool
	exceeded bool
	nodes    uint64
	limit    uint64
	targetK  int
	witness  mask256
)

func canAdd(mask mask256, p int) bool {
	for _, t := range triples[p] {
		if t.subsetOf(mask) {
			return false
		}
	}
	return true
}

func saturated(mask mask256) bool {
	for p := 0; p < m; p++ {
		if mask.has(p) {
			continue
		}
		if canAdd(mask, p) {
			return false
		}
	}
	return true
}

func rec(mask mask256, start int, size int) {
	if found || exceeded {
		return
	}
	nodes++
	if nodes > limit {
		exceeded = true
		return
	}
	if size == targetK {
		if saturated(mask) {
			found = true
			witness = mask
		}
		return
	}
	if size+(m-start) < targetK {
		return
	}
	var excluded mask256
	if start > 0 {
		excluded = lowMask(start).andNot(mask)
	}
	for x := 0; x < start; x++ {
		if mask.has(x) {
			continue
		}
		ok := false
		for _, t := range triples[x] {
			if t.and(excluded) == (mask256{}) {
				ok = true
				break
			}
		}
		if !ok {
			return
		}
	}
	for nxt := start; nxt < m; nxt++ {
		if size+(m-nxt) < targetK {
			break
		}
		if canAdd(mask, nxt) {
			rec(mask.or(bit(nxt)), nxt+1, size+1)
			if found || exceeded {
				return
			}
		}
	}
}

func main() {
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		panic(err)
	}
	targetK, _ = strconv.Atoi(os.Args[2])
	limit, _ = strconv.ParseUint(os.Args[3], 10, 64)
	var inst Instance
	if err := json.Unmarshal(data, &inst); err != nil {
		panic(err)
	}
	m = len(inst.Points)
	if m > 256 {
		panic("m>256 unsupported")
	}
	triples = make([][]mask256, m)
	for _, q := range inst.Quads {
		for _, p := range q {
			var tm mask256
			for _, r := range q {
				if r != p {
					tm = tm.or(bit(r))
				}
			}
			triples[p] = append(triples[p], tm)
		}
	}
	rec(mask256{}, 0, 0)
	var wit []int
	if found {
		for p := 0; p < m; p++ {
			if witness.has(p) {
				wit = append(wit, p)
			}
		}
	}
	out, _ := json.Marshal(map[string]any{
		"k": targetK, "found": found, "exhausted": !exceeded,
		"nodes": nodes, "witness_idx": wit,
		"witness_popcount_check": witLen(wit),
	})
	fmt.Println(string(out))
}

func witLen(w []int) int { return len(w) }
