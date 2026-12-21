// Command mb_solver solves the maker-breaker game on an n x n grid exactly.
//
// Game (see ../README.md): Maker claims 1 safe point per move, Breaker claims
// b points per round as pure blockers.  Maker's set must never contain a
// forbidden quadruple (4 points with det[[x^2+y^2,x,y,1]] == 0, i.e. 4 points
// cocircular or collinear).  Maker wins as soon as |maker| == k; Maker loses
// when at the start of his turn no safe unclaimed point remains.
//
// Method: BFS enumeration of the reachable game graph from the empty board,
// then standard retrograde queue propagation over the already-built graph.
// Predecessors are regenerated on the fly from the state key, so no edge list
// is stored (only the dense key array, the open-addressing index and two
// per-state byte arrays).
//
// State key (uint64, n <= 5 so 2*n^2+5 <= 55 bits):
//
//	bits [0,n^2)        makerMask
//	bits [n^2,2*n^2)    breakerMask
//	bit  2*n^2          sideToMove (0 = maker, 1 = breaker)
//	bits [2*n^2+1,+5)   breakerClaimsLeft (canonical 0 when side == maker)
//
// Output: one JSON line on stdout, exit 0 (maker|breaker), 2 (state limit).
package main

import (
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"flag"
	"fmt"
	"math/bits"
	"os"
	"sort"
	"time"
)

const (
	sideMaker   = 0
	sideBreaker = 1

	winNone    = 0
	winMaker   = 1
	winBreaker = 2
)

type solver struct {
	n, k, b int
	npts    int
	ptmask  uint64

	// triples[p] holds, for every forbidden quadruple containing p, the mask
	// of its other three points.  A Maker move to p is legal iff no such mask
	// is already inside the Maker set.
	triples [][]uint64

	keys []uint64 // dense, insertion order; index == state id
	tab  []uint64 // open addressing: stored key+1, 0 = empty slot
	tidx []uint32 // state id of the key stored in the slot
	cnt  []uint8  // out-degree while enumerating, pending counter while propagating
	label []uint8 // winNone / winMaker / winBreaker

	maxstates uint64
	edges     uint64
	predMiss  uint64
}

func newSolver(n, k, b int, maxstates uint64) *solver {
	s := &solver{n: n, k: k, b: b, npts: n * n, maxstates: maxstates}
	s.ptmask = (uint64(1) << uint(s.npts)) - 1
	s.triples = make([][]uint64, s.npts)
	s.tab = make([]uint64, 1<<12)
	s.tidx = make([]uint32, 1<<12)
	return s
}

func hash64(k uint64) uint64 {
	k ^= k >> 30
	k *= 0xbf58476d1ce4e5b9
	k ^= k >> 27
	k *= 0x94d049bb133111eb
	k ^= k >> 31
	return k
}

func (s *solver) grow() {
	nt := make([]uint64, len(s.tab)*2)
	ni := make([]uint32, len(s.tidx)*2)
	mask := uint64(len(nt) - 1)
	for i, stored := range s.tab {
		if stored == 0 {
			continue
		}
		h := hash64(stored-1) & mask
		for nt[h] != 0 {
			h = (h + 1) & mask
		}
		nt[h] = stored
		ni[h] = s.tidx[i]
	}
	s.tab, s.tidx = nt, ni
}

// intern returns the state id of key, inserting it on first sight.
func (s *solver) intern(key uint64) (uint32, bool) {
	if (len(s.keys)+1)*5 >= len(s.tab)*4 {
		s.grow()
	}
	mask := uint64(len(s.tab) - 1)
	h := hash64(key) & mask
	for {
		v := s.tab[h]
		if v == 0 {
			idx := uint32(len(s.keys))
			s.keys = append(s.keys, key)
			s.tab[h] = key + 1
			s.tidx[h] = idx
			s.cnt = append(s.cnt, 0)
			s.label = append(s.label, winNone)
			return idx, true
		}
		if v-1 == key {
			return s.tidx[h], false
		}
		h = (h + 1) & mask
	}
}

func (s *solver) find(key uint64) (uint32, bool) {
	mask := uint64(len(s.tab) - 1)
	h := hash64(key) & mask
	for {
		v := s.tab[h]
		if v == 0 {
			return 0, false
		}
		if v-1 == key {
			return s.tidx[h], true
		}
		h = (h + 1) & mask
	}
}

// det4 computes an exact 4x4 integer determinant by Bareiss fraction-free
// Gaussian elimination (with a row swap when a pivot vanishes).  Exact
// divisions only; no floating point anywhere.
func det4(a [4][4]int64) int64 {
	m := a
	sign := int64(1)
	prev := int64(1)
	for col := 0; col < 3; col++ {
		if m[col][col] == 0 {
			piv := -1
			for r := col + 1; r < 4; r++ {
				if m[r][col] != 0 {
					piv = r
					break
				}
			}
			if piv < 0 {
				return 0
			}
			m[col], m[piv] = m[piv], m[col]
			sign = -sign
		}
		pivot := m[col][col]
		for r := col + 1; r < 4; r++ {
			for c := col + 1; c < 4; c++ {
				v := m[r][c]*pivot - m[r][col]*m[col][c]
				if prev != 1 {
					if v%prev != 0 {
						// Cannot happen for an exact Bareiss step; treat the
						// matrix as non-singular-free and fall back to 0 only
						// if the whole column vanished (handled above).
						panic("bareiss: non-exact division")
					}
					v /= prev
				}
				m[r][c] = v
			}
			m[r][col] = 0
		}
		prev = pivot
	}
	return sign * m[3][3]
}

// computeQuads enumerates every 4-subset of the n*n points and keeps those
// with vanishing determinant (cocircular or collinear).
func (s *solver) computeQuads() []uint64 {
	var quads []uint64
	N := s.npts
	for a := 0; a < N; a++ {
		for b := a + 1; b < N; b++ {
			for c := b + 1; c < N; c++ {
				for d := c + 1; d < N; d++ {
					var mat [4][4]int64
					for i, p := range []int{a, b, c, d} {
						x := int64(p % s.n)
						y := int64(p / s.n)
						mat[i] = [4]int64{x*x + y*y, x, y, 1}
					}
					if det4(mat) == 0 {
						quads = append(quads,
							uint64(1)<<uint(a)|uint64(1)<<uint(b)|uint64(1)<<uint(c)|uint64(1)<<uint(d))
					}
				}
			}
		}
	}
	sort.Slice(quads, func(i, j int) bool { return quads[i] < quads[j] })
	for _, q := range quads {
		for p := 0; p < N; p++ {
			if q&(uint64(1)<<uint(p)) != 0 {
				s.triples[p] = append(s.triples[p], q&^(uint64(1)<<uint(p)))
			}
		}
	}
	return quads
}

func (s *solver) encode(m, bm, side, c uint64) uint64 {
	return m | bm<<uint(s.npts) | side<<uint(2*s.npts) | c<<uint(2*s.npts+1)
}

func (s *solver) side(key uint64) uint64 {
	return (key >> uint(2*s.npts)) & 1
}

func (s *solver) claims(key uint64) uint64 {
	return (key >> uint(2*s.npts+1)) & 15
}

func (s *solver) legal(m uint64, p uint) bool {
	for _, t := range s.triples[p] {
		if m&t == t {
			return false
		}
	}
	return true
}

// terminal reports whether the game is already over in key, and who won.
func (s *solver) terminal(key uint64) (bool, uint8) {
	m := key & s.ptmask
	bm := (key >> uint(s.npts)) & s.ptmask
	if bits.OnesCount64(m) >= s.k {
		return true, winMaker
	}
	unclaimed := s.ptmask &^ (m | bm)
	if s.side(key) == sideBreaker {
		if unclaimed == 0 {
			return true, winBreaker // Breaker passes, Maker is stuck
		}
		return false, 0
	}
	for p := uint(0); p < uint(s.npts); p++ {
		if unclaimed&(uint64(1)<<p) == 0 {
			continue
		}
		if s.legal(m, p) {
			return false, 0
		}
	}
	return true, winBreaker
}

func (s *solver) succ(key uint64, buf []uint64) []uint64 {
	buf = buf[:0]
	m := key & s.ptmask
	bm := (key >> uint(s.npts)) & s.ptmask
	if s.side(key) == sideMaker {
		for p := uint(0); p < uint(s.npts); p++ {
			bit := uint64(1) << p
			if m&bit != 0 || bm&bit != 0 {
				continue
			}
			if !s.legal(m, p) {
				continue
			}
			buf = append(buf, s.encode(m|bit, bm, sideBreaker, uint64(s.b)))
		}
		return buf
	}
	c := s.claims(key)
	for p := uint(0); p < uint(s.npts); p++ {
		bit := uint64(1) << p
		if m&bit != 0 || bm&bit != 0 {
			continue
		}
		if c == 1 {
			buf = append(buf, s.encode(m, bm|bit, sideMaker, 0))
		} else {
			buf = append(buf, s.encode(m, bm|bit, sideBreaker, c-1))
		}
	}
	return buf
}

// pred regenerates every predecessor of key.  A Maker-to-move state comes from
// Breaker's last claim of the round; a Breaker-to-move state with
// breakerClaimsLeft == b comes from a Maker move, otherwise from the previous
// claim of the same Breaker turn.
func (s *solver) pred(key uint64, buf []uint64) []uint64 {
	buf = buf[:0]
	m := key & s.ptmask
	bm := (key >> uint(s.npts)) & s.ptmask
	if s.side(key) == sideMaker {
		for p := uint(0); p < uint(s.npts); p++ {
			bit := uint64(1) << p
			if bm&bit == 0 {
				continue
			}
			buf = append(buf, s.encode(m, bm&^bit, sideBreaker, 1))
		}
		return buf
	}
	c := s.claims(key)
	if c == uint64(s.b) {
		for p := uint(0); p < uint(s.npts); p++ {
			bit := uint64(1) << p
			if m&bit == 0 {
				continue
			}
			buf = append(buf, s.encode(m&^bit, bm, sideMaker, 0))
		}
		return buf
	}
	for p := uint(0); p < uint(s.npts); p++ {
		bit := uint64(1) << p
		if bm&bit == 0 {
			continue
		}
		buf = append(buf, s.encode(m, bm&^bit, sideBreaker, c+1))
	}
	return buf
}

// enumerate walks the reachable graph breadth-first (dense array as work
// list), labels terminals and records out-degrees.
func (s *solver) enumerate() bool {
	s.intern(s.encode(0, 0, sideMaker, 0))
	buf := make([]uint64, 0, 32)
	for i := 0; i < len(s.keys); i++ {
		key := s.keys[i]
		if term, win := s.terminal(key); term {
			s.label[i] = win
			continue
		}
		var deg uint8
		for _, t := range s.succ(key, buf) {
			s.intern(t)
			deg++
		}
		s.cnt[i] = deg
		s.edges += uint64(deg)
		if uint64(len(s.keys)) > s.maxstates {
			return false
		}
	}
	return true
}

// propagate runs the standard win/loss queue over the finished graph.
func (s *solver) propagate() {
	queue := make([]uint32, 0, len(s.keys))
	for i := 0; i < len(s.keys); i++ {
		if s.label[i] != winNone {
			queue = append(queue, uint32(i))
		}
	}
	buf := make([]uint64, 0, 32)
	for head := 0; head < len(queue); head++ {
		t := queue[head]
		w := s.label[t]
		for _, pk := range s.pred(s.keys[t], buf) {
			pi, ok := s.find(pk)
			if !ok {
				s.predMiss++
				continue
			}
			if s.label[pi] != winNone {
				continue
			}
			player := uint8(winMaker)
			if s.side(pk) == sideBreaker {
				player = winBreaker
			}
			if w == player {
				s.label[pi] = w
				queue = append(queue, pi)
			} else {
				s.cnt[pi]--
				if s.cnt[pi] == 0 {
					s.label[pi] = w
					queue = append(queue, pi)
				}
			}
		}
	}
}

func (s *solver) firstMoves() []int {
	out := []int{}
	for p := 0; p < s.npts; p++ {
		t := s.encode(uint64(1)<<uint(p), 0, sideBreaker, uint64(s.b))
		if idx, ok := s.find(t); ok && s.label[idx] == winMaker {
			out = append(out, p)
		}
	}
	return out
}

type result struct {
	N                 int     `json:"n"`
	K                 int     `json:"k"`
	B                 int     `json:"b"`
	Outcome           string  `json:"outcome"`
	States            int     `json:"states"`
	Edges             uint64  `json:"edges"`
	Seconds           float64 `json:"seconds"`
	FirstMovesWinning []int   `json:"first_moves_winning"`
}

func emit(r result) {
	b, err := json.Marshal(r)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(3)
	}
	fmt.Println(string(b))
}

func quadDigest(quads []uint64) string {
	h := sha256.New()
	for _, q := range quads {
		fmt.Fprintf(h, "%08x", q)
	}
	return hex.EncodeToString(h.Sum(nil))
}

func main() {
	n := flag.Int("n", 0, "board side (1..5)")
	k := flag.Int("k", 0, "Maker target size")
	b := flag.Int("b", 1, "Breaker bias (points per round)")
	maxstates := flag.Uint64("maxstates", 40_000_000, "state budget")
	printQuads := flag.Bool("print-quads", false, "only print the forbidden-quadruple digest")
	flag.Parse()

	if *n < 1 || *n > 5 {
		fmt.Fprintln(os.Stderr, "n must be in 1..5 (state key must fit uint64)")
		os.Exit(3)
	}
	s := newSolver(*n, *k, *b, *maxstates)
	quads := s.computeQuads()

	if *printQuads {
		out := map[string]interface{}{
			"n":       *n,
			"nquads":  len(quads),
			"sha256":  quadDigest(quads),
			"quads":   quads,
			"index":   "point (x,y) <-> index x + n*y",
		}
		j, _ := json.Marshal(out)
		fmt.Println(string(j))
		return
	}

	if *k < 1 || *b < 1 || *b > 15 {
		fmt.Fprintln(os.Stderr, "need k >= 1 and 1 <= b <= 15")
		os.Exit(3)
	}

	start := time.Now()
	complete := s.enumerate()
	elapsed := time.Since(start).Seconds()

	if !complete {
		emit(result{N: *n, K: *k, B: *b, Outcome: "limit",
			States: len(s.keys), Edges: s.edges,
			Seconds:           float64(int64(elapsed*1000)) / 1000,
			FirstMovesWinning: []int{}})
		os.Exit(2)
	}

	s.propagate()
	elapsed = time.Since(start).Seconds()

	if s.predMiss > 0 {
		fmt.Fprintf(os.Stderr, "internal error: %d predecessors not reachable\n", s.predMiss)
		os.Exit(3)
	}
	if s.label[0] == winNone {
		fmt.Fprintln(os.Stderr, "internal error: initial state left undetermined")
		os.Exit(3)
	}

	outcome := "breaker"
	if s.label[0] == winMaker {
		outcome = "maker"
	}
	first := []int{}
	if outcome == "maker" {
		first = s.firstMoves()
	}
	emit(result{N: *n, K: *k, B: *b, Outcome: outcome,
		States: len(s.keys), Edges: s.edges,
		Seconds:           float64(int64(elapsed*1000)) / 1000,
		FirstMovesWinning: first})
}
