// Two-color geometric Sim: exact retrograde solver with three outcomes
// (first-player win / second-player win / draw).
//
// Rules: players alternately claim an empty point with their own colour
// (P1 first).  A player whose own colour set then contains a forbidden
// quadruple (4 points cocircular or collinear) loses immediately.  If the
// board fills with both colour sets safe, the game is a draw.
//
// State: (maskA, maskB) disjoint n*n-bit masks, both safe (quad-free).
// Turn is determined by popcounts: |A| == |B| -> P1 to move;
// |A| == |B|+1 -> P2 to move.  Completing moves are edges to two dummy
// terminal nodes (T1 = P1 wins, T2 = P2 wins).  Standard retrograde
// propagation; unresolved states are draws under optimal play.
//
// Usage: sim <n> <node_limit>
// Prints one JSON line: outcome for the empty board, state/edge counts,
// region sizes, and winning first moves when P1 wins.
package main

import (
	"encoding/json"
	"fmt"
	"math/bits"
	"os"
	"sort"
	"strconv"
)

var (
	n       int
	N       int
	quadMasks []uint32
	// per point: masks of triples completing a quad with that point
	triplesAt [][]uint32
)

func containsQuad(mask uint32) bool {
	for _, q := range quadMasks {
		if mask&q == q {
			return true
		}
	}
	return false
}

func completesQuad(mask uint32, p int) bool {
	for _, t := range triplesAt[p] {
		if mask&t == t {
			return true
		}
	}
	return false
}

func det(mat [4][4]int64) int64 {
	// Bareiss
	var m [4][4]int64
	m = mat
	prev := int64(1)
	sign := int64(1)
	for k := 0; k < 3; k++ {
		if m[k][k] == 0 {
			sw := -1
			for i := k + 1; i < 4; i++ {
				if m[i][k] != 0 {
					sw = i
					break
				}
			}
			if sw < 0 {
				return 0
			}
			m[k], m[sw] = m[sw], m[k]
			sign = -sign
		}
		for i := k + 1; i < 4; i++ {
			for j := k + 1; j < 4; j++ {
				m[i][j] = (m[i][j]*m[k][k] - m[i][k]*m[k][j]) / prev
			}
			m[i][k] = 0
		}
		prev = m[k][k]
		if prev == 0 {
			return 0
		}
	}
	return sign * m[3][3]
}

func buildQuads() {
	pts := make([][2]int, N)
	for y := 0; y < n; y++ {
		for x := 0; x < n; x++ {
			pts[x+n*y] = [2]int{x, y}
		}
	}
	triplesAt = make([][]uint32, N)
	for a := 0; a < N; a++ {
		for b := a + 1; b < N; b++ {
			for c := b + 1; c < N; c++ {
				for d := c + 1; d < N; d++ {
					var mat [4][4]int64
					for r, p := range [][2]int{pts[a], pts[b], pts[c], pts[d]} {
						x, y := int64(p[0]), int64(p[1])
						mat[r] = [4]int64{x*x + y*y, x, y, 1}
					}
					if det(mat) == 0 {
						qm := uint32(1<<uint(a) | 1<<uint(b) | 1<<uint(c) | 1<<uint(d))
						quadMasks = append(quadMasks, qm)
						for _, p := range []int{a, b, c, d} {
							triplesAt[p] = append(triplesAt[p], qm&^(uint32(1)<<uint(p)))
						}
					}
				}
			}
		}
	}
}

type key struct{ a, b uint32 }

func main() {
	n, _ = strconv.Atoi(os.Args[1])
	nodeLimit, _ := strconv.ParseUint(os.Args[2], 10, 64)
	N = n * n
	buildQuads()

	// BFS reachable states (including dummy terminals encoded separately).
	index := map[key]int{}
	var states []key
	var outdeg []int       // number of moves (including completing moves to dummies)
	var termEdge []int     // per state: -1 none-count handled via counts below
	_ = termEdge
	queue := []key{{0, 0}}
	index[key{0, 0}] = 0
	states = append(states, key{0, 0})
	edges := 0
	limited := false
	for head := 0; head < len(queue); head++ {
		s := queue[head]
		si := index[s]
		p1Turn := bits.OnesCount32(s.a) == bits.OnesCount32(s.b)
		occ := s.a | s.b
		deg := 0
		for p := 0; p < N; p++ {
			if occ&(uint32(1)<<uint(p)) != 0 {
				continue
			}
			deg++
			edges++
			var ns key
			var own uint32
			if p1Turn {
				own = s.a
				ns = key{s.a | (uint32(1) << uint(p)), s.b}
			} else {
				own = s.b
				ns = key{s.a, s.b | (uint32(1) << uint(p))}
			}
			if completesQuad(own, p) {
				continue // edge to dummy terminal; no state expansion
			}
			if _, ok := index[ns]; !ok {
				if uint64(len(states)) >= nodeLimit {
					limited = true
					break
				}
				index[ns] = len(states)
				states = append(states, ns)
				queue = append(queue, ns)
				_ = si
			}
		}
		// outdeg filled after BFS by recomputation (states appended during BFS)
		_ = deg
		if limited {
			break
		}
	}
	if limited {
		out, _ := json.Marshal(map[string]any{
			"n": n, "outcome": "limit", "states": len(states), "edges": edges, "nquads": len(quadMasks),
		})
		fmt.Println(string(out))
		return
	}

	S := len(states)
	outdeg = make([]int, S)
	// outcome: 0 unknown, 1 P1 wins, 2 P2 wins
	outcome := make([]uint8, S)
	// remaining moves not yet known to be opponent wins, per state
	rem := make([]int, S)
	for i, s := range states {
		p1Turn := bits.OnesCount32(s.a) == bits.OnesCount32(s.b)
		occ := s.a | s.b
		cnt := 0
		for p := 0; p < N; p++ {
			if occ&(uint32(1)<<uint(p)) != 0 {
				continue
			}
			cnt++
		}
		rem[i] = cnt
		outdeg[i] = cnt
		_ = p1Turn
	}

	// Retrograde with regenerated predecessors.
	// resolved queue holds state indices; dummy terminals handled by seeding:
	// a state whose every move completes a quad for the mover is opponent-win;
	// a state with a completing move... completing moves go to opponent-win
	// terminal, so they never help the mover win; they count in rem and are
	// decremented when the dummy resolves (immediately).
	q := []int{}
	// Seed: states where mover has NO moves (full board) -> draw (leave unresolved).
	// States where all moves complete: rem counts them; decrement by number of
	// completing moves at seed time.
	for i, s := range states {
		if rem[i] == 0 {
			continue // draw, stays unresolved
		}
		p1Turn := bits.OnesCount32(s.a) == bits.OnesCount32(s.b)
		occ := s.a | s.b
		comp := 0
		for p := 0; p < N; p++ {
			if occ&(uint32(1)<<uint(p)) != 0 {
				continue
			}
			own := s.b
			if p1Turn {
				own = s.a
			}
			if completesQuad(own, p) {
				comp++
			}
		}
		rem[i] -= comp
		if rem[i] == 0 {
			if p1Turn {
				outcome[i] = 2
			} else {
				outcome[i] = 1
			}
			q = append(q, i)
		}
	}

	// predecessors of (a,b): remove one point from the set of the player who
	// just moved. If |A|==|B| (P1 to move), last move was P2: remove from B.
	// If |A|==|B|+1 (P2 to move), last move was P1: remove from A.
	for head := 0; head < len(q); head++ {
		i := q[head]
		s := states[i]
		oc := outcome[i]
		pa := bits.OnesCount32(s.a)
		pb := bits.OnesCount32(s.b)
		var preds []key
		if pa == pb {
			// last mover P2 (unless empty): remove each point of B
			m := s.b
			for m != 0 {
				l := m & (-m)
				preds = append(preds, key{s.a, s.b &^ l})
				m ^= l
			}
		} else if pa == pb+1 {
			m := s.a
			for m != 0 {
				l := m & (-m)
				preds = append(preds, key{s.a &^ l, s.b})
				m ^= l
			}
		}
		for _, pk := range preds {
			pi, ok := index[pk]
			if !ok || outcome[pi] != 0 {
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
					outcome[pi] = myWin ^ 3 // other player wins (1<->2)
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
	// winning first moves for P1 (non-completing moves to P1-win states)
	var winFirst []int
	if res0 == 1 {
		for p := 0; p < N; p++ {
			ns := key{uint32(1) << uint(p), 0}
			if completesQuad(0, p) {
				continue
			}
			if idx, ok := index[ns]; ok && outcome[idx] == 1 {
				winFirst = append(winFirst, p)
			}
		}
	}
	sort.Ints(winFirst)
	out, _ := json.Marshal(map[string]any{
		"n": n, "outcome": resName, "states": S, "edges": edges,
		"nquads": len(quadMasks), "p1_win_states": n1, "p2_win_states": n2,
		"draw_states": S - n1 - n2, "winning_first_moves": winFirst,
	})
	fmt.Println(string(out))
}
