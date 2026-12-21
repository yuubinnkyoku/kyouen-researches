// Generic two-color Sim retrograde solver with symmetry-canonical states
// and explicit quotient-graph edges (multiplicity-preserving).
//
// Input instance JSON: {"points": [[..],..], "quads": [[a,b,c,d],...],
// "perms": [[[..],..], ...]} where perms are point-index permutations
// preserving the quad family.  States are canonicalized under the group;
// BFS records successor lists on the quotient graph (-1 = completing move
// to a dummy terminal), and retrograde propagation runs on the explicit
// graph (no predecessor regeneration, so multiplicities are exact).
// Unresolved states are draws under optimal play.
//
// Usage: simhex <instance.json> <node_limit>
// Prints one JSON line: outcome, canonical state count, edges, regions.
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
	Perms  [][]int  `json:"perms"`
}

var (
	m         int
	quadMasks []uint32
	triplesAt [][]uint32
	perms     [][]int
)

func completes(mask uint32, p int) bool {
	for _, t := range triplesAt[p] {
		if mask&t == t {
			return true
		}
	}
	return false
}

func applyPerm(mask uint32, perm []int) uint32 {
	var out uint32
	for mask != 0 {
		l := mask & (-mask)
		i := bits.TrailingZeros32(l)
		out |= uint32(1) << uint(perm[i])
		mask ^= l
	}
	return out
}

func pack(a, b uint32) uint64 { return uint64(a)<<32 | uint64(b) }

func canonical(a, b uint32) (uint32, uint32) {
	bestA, bestB := a, b
	bestKey := pack(a, b)
	for _, perm := range perms {
		pa := applyPerm(a, perm)
		pb := applyPerm(b, perm)
		k := pack(pa, pb)
		if k < bestKey {
			bestKey = k
			bestA, bestB = pa, pb
		}
	}
	return bestA, bestB
}

func main() {
	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		panic(err)
	}
	nodeLimit, _ := strconv.ParseUint(os.Args[2], 10, 64)
	var inst Instance
	if err := json.Unmarshal(data, &inst); err != nil {
		panic(err)
	}
	m = len(inst.Points)
	perms = inst.Perms
	triplesAt = make([][]uint32, m)
	for _, q := range inst.Quads {
		var qm uint32
		for _, p := range q {
			qm |= uint32(1) << uint(p)
		}
		quadMasks = append(quadMasks, qm)
		for _, p := range q {
			triplesAt[p] = append(triplesAt[p], qm&^(uint32(1)<<uint(p)))
		}
	}
	quadSet := map[uint32]bool{}
	for _, qm := range quadMasks {
		quadSet[qm] = true
	}
	for _, perm := range perms {
		for _, qm := range quadMasks {
			if !quadSet[applyPerm(qm, perm)] {
				panic("perm does not preserve quad family")
			}
		}
	}

	type key struct{ a, b uint32 }
	index := map[uint64]int{}
	var states []key
	var succ [][]int32 // per state: successor indices, -1 = completing move
	ca, cb := canonical(0, 0)
	index[pack(ca, cb)] = 0
	states = append(states, key{ca, cb})
	succ = append(succ, nil)
	edges := 0
	limited := false
	for head := 0; head < len(states); head++ {
		s := states[head]
		p1Turn := bits.OnesCount32(s.a) == bits.OnesCount32(s.b)
		occ := s.a | s.b
		var mySucc []int32
		for p := 0; p < m; p++ {
			if occ&(uint32(1)<<uint(p)) != 0 {
				continue
			}
			edges++
			var na, nb uint32
			var own uint32
			if p1Turn {
				own = s.a
				na, nb = s.a|(uint32(1)<<uint(p)), s.b
			} else {
				own = s.b
				na, nb = s.a, s.b|(uint32(1)<<uint(p))
			}
			if completes(own, p) {
				mySucc = append(mySucc, -1)
				continue
			}
			na, nb = canonical(na, nb)
			k := pack(na, nb)
			idx, ok := index[k]
			if !ok {
				if uint64(len(states)) >= nodeLimit {
					limited = true
					break
				}
				idx = len(states)
				index[k] = idx
				states = append(states, key{na, nb})
				succ = append(succ, nil)
			}
			mySucc = append(mySucc, int32(idx))
		}
		succ[head] = mySucc
		if limited {
			break
		}
	}
	if limited {
		out, _ := json.Marshal(map[string]any{
			"m": m, "outcome": "limit", "canonical_states": len(states), "edges": edges, "nquads": len(quadMasks),
		})
		fmt.Println(string(out))
		return
	}
	S := len(states)
	// reverse adjacency with multiplicity
	preds := make([][]int32, S)
	for i, ss := range succ {
		for _, t := range ss {
			if t >= 0 {
				preds[t] = append(preds[t], int32(i))
			}
		}
	}
	outcome := make([]uint8, S) // 1=P1, 2=P2, 0=unresolved(draw)
	rem := make([]int, S)
	q := []int{}
	for i, ss := range succ {
		s := states[i]
		p1Turn := bits.OnesCount32(s.a) == bits.OnesCount32(s.b)
		nonTerm := 0
		for _, t := range ss {
			if t >= 0 {
				nonTerm++
			}
		}
		rem[i] = nonTerm
		if len(ss) > 0 && nonTerm == 0 {
			if p1Turn {
				outcome[i] = 2
			} else {
				outcome[i] = 1
			}
			q = append(q, i)
		}
	}
	for head := 0; head < len(q); head++ {
		i := q[head]
		oc := outcome[i]
		for _, pi32 := range preds[i] {
			pi := int(pi32)
			if outcome[pi] != 0 {
				continue
			}
			ps := states[pi]
			p1Turn := bits.OnesCount32(ps.a) == bits.OnesCount32(ps.b)
			myWin := uint8(2)
			if p1Turn {
				myWin = 1
			}
			if oc == myWin {
				outcome[pi] = oc
				q = append(q, pi)
			} else {
				rem[pi]--
				if rem[pi] == 0 {
					outcome[pi] = 3 - myWin
					q = append(q, pi)
				}
			}
		}
	}

	res0 := outcome[0]
	resName := "draw"
	if res0 == 1 {
		resName = "first"
	} else if res0 == 2 {
		resName = "second"
	}
	n1, n2 := 0, 0
	for _, o := range outcome {
		if o == 1 {
			n1++
		} else if o == 2 {
			n2++
		}
	}
	var winFirst []int
	if res0 == 1 {
		for p := 0; p < m; p++ {
			if completes(0, p) {
				continue
			}
			ca, cb := canonical(uint32(1)<<uint(p), 0)
			if idx, ok := index[pack(ca, cb)]; ok && outcome[idx] == 1 {
				winFirst = append(winFirst, p)
			}
		}
	}
	sort.Ints(winFirst)
	out, _ := json.Marshal(map[string]any{
		"m": m, "outcome": resName, "canonical_states": S, "edges": edges,
		"nquads": len(quadMasks), "p1_win_states": n1, "p2_win_states": n2,
		"draw_states": S - n1 - n2, "winning_first_moves": winFirst,
		"group_order": len(perms),
	})
	fmt.Println(string(out))
}
