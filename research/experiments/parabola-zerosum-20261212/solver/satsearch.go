// Search for a safe saturated set of size exactly k on the parabola
// zero-sum board (instance JSON: points = t values, quads = index quadruples).
// Mirrors the Python find_saturated_of_size logic (lexicographic DFS with
// excluded-point saturation-feasibility pruning), in Go for speed.
//
// Usage: satsearch <instance.json> <k> <node_limit>
// Prints one JSON line: found (bool), exhausted (bool), nodes, witness indices.
package main

import (
	"encoding/json"
	"fmt"
	"math/bits"
	"os"
	"strconv"
)

type Instance struct {
	Points []int   `json:"points"`
	Quads  [][4]int `json:"quads"`
}

var (
	m        int
	triples  [][]uint64 // per point: forbidden triples as masks
	found    bool
	exceeded bool
	nodes    uint64
	limit    uint64
	targetK  int
	witness  uint64
)

func canAdd(mask uint64, p int) bool {
	for _, t := range triples[p] {
		if mask&t == t {
			return false
		}
	}
	return true
}

func saturated(mask uint64) bool {
	for p := 0; p < m; p++ {
		if mask&(uint64(1)<<uint(p)) != 0 {
			continue
		}
		if canAdd(mask, p) {
			return false
		}
	}
	return true
}

func rec(mask uint64, start int, size int) {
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
	var excluded uint64
	if start > 0 {
		excluded = ((uint64(1) << uint(start)) - 1) &^ mask
	}
	for x := 0; x < start; x++ {
		if mask&(uint64(1)<<uint(x)) != 0 {
			continue
		}
		ok := false
		for _, t := range triples[x] {
			if t&excluded == 0 {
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
			rec(mask|(uint64(1)<<uint(nxt)), nxt+1, size+1)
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
	triples = make([][]uint64, m)
	for _, q := range inst.Quads {
		for _, p := range q {
			var tm uint64
			for _, r := range q {
				if r != p {
					tm |= uint64(1) << uint(r)
				}
			}
			triples[p] = append(triples[p], tm)
		}
	}
	rec(0, 0, 0)
	var wit []int
	if found {
		for p := 0; p < m; p++ {
			if witness&(uint64(1)<<uint(p)) != 0 {
				wit = append(wit, p)
			}
		}
	}
	out, _ := json.Marshal(map[string]any{
		"k": targetK, "found": found, "exhausted": !exceeded,
		"nodes": nodes, "witness_idx": wit,
		"witness_popcount_check": bits.OnesCount64(witness),
	})
	fmt.Println(string(out))
}
