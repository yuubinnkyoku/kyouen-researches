// Saturated-set search with 128-bit (two-word) masks — fixed version of
// ../solver/satsearch.go, whose single uint64 masks silently dropped points
// with index >= 64 (Go shifts >= 64 yield 0), invalidating exhaustions at
// m=65 (n=32) and m=67 (n=33).  See erratum kit
// ../../parabola-zerosum-go-mask-erratum-2236z-20261212/.
//
// Usage: satsearch2 <instance.json> <k> <node_limit>
// Instance: {"points": [...], "quads": [[a,b,c,d],...]} (any point payload;
// only len(points) and quad indices are used; indices must be < 128).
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

type mask128 struct{ lo, hi uint64 }

func bit(i int) mask128 {
	if i < 64 {
		return mask128{uint64(1) << uint(i), 0}
	}
	return mask128{0, uint64(1) << uint(i-64)}
}

func (a mask128) or(b mask128) mask128 { return mask128{a.lo | b.lo, a.hi | b.hi} }
func (a mask128) and(b mask128) mask128 { return mask128{a.lo & b.lo, a.hi & b.hi} }
func (a mask128) has(i int) bool {
	if i < 64 {
		return a.lo&(uint64(1)<<uint(i)) != 0
	}
	return a.hi&(uint64(1)<<uint(i-64)) != 0
}
func (a mask128) subsetOf(b mask128) bool { return a.and(b) == a }
func (a mask128) popcount() int           { return bits.OnesCount64(a.lo) + bits.OnesCount64(a.hi) }

// lowMask returns bits [0, start).
func lowMask(start int) mask128 {
	var r mask128
	if start >= 64 {
		r.lo = ^uint64(0)
		if start == 64 {
			r.hi = 0
		} else {
			r.hi = (uint64(1) << uint(start-64)) - 1
		}
	} else if start > 0 {
		r.lo = (uint64(1) << uint(start)) - 1
	}
	return r
}

var (
	m        int
	triples  [][]mask128
	found    bool
	exceeded bool
	nodes    uint64
	limit    uint64
	targetK  int
	witness  mask128
)

func canAdd(mask mask128, p int) bool {
	for _, t := range triples[p] {
		if t.subsetOf(mask) {
			return false
		}
	}
	return true
}

func saturated(mask mask128) bool {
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

func rec(mask mask128, start int, size int) {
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
	excluded := mask128{0, 0}
	if start > 0 {
		lm := lowMask(start)
		excluded = mask128{lm.lo &^ mask.lo, lm.hi &^ mask.hi}
	}
	for x := 0; x < start; x++ {
		if mask.has(x) {
			continue
		}
		ok := false
		for _, t := range triples[x] {
			if t.and(excluded) == (mask128{0, 0}) {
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
	if m > 128 {
		panic("m>128 unsupported")
	}
	triples = make([][]mask128, m)
	for _, q := range inst.Quads {
		for _, p := range q {
			var tm mask128
			for _, r := range q {
				if r != p {
					tm = tm.or(bit(r))
				}
			}
			triples[p] = append(triples[p], tm)
		}
	}
	rec(mask128{0, 0}, 0, 0)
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
