// Command mb_solver3 solves the maker-breaker game on an n x n grid by
// depth-first minimax with a **D4-canonical** transposition table.
//
// It is the solver2 algorithm (see ../solver2/main.go) plus symmetry
// reduction; rules, terminal test, legality test, Bareiss determinant and
// move-ordering options are unchanged in semantics.
//
// D4 canonicalization
//
// The 8 dihedral permutations of the grid (index = x + n*y) are generated
// by closing {rot90, flip} under composition; the builder asserts that the
// closure has exactly 8 distinct permutations (n >= 2; 1 for n = 1) and
// that every permutation maps the forbidden-quad family onto itself (a
// quad's image must again be a quad).  Because the quad family is
// invariant, so are the legality test, the terminal tests (|maker| >= k is
// popcount-based; "no legal claim" / "board full" follow from quad
// invariance), and the whole game graph: the game is D4-symmetric.
//
// Canonical key: the pair (makerMask, breakerMask) is packed as
// (maker << n^2 | breaker) and minimized over the 8 group images; the
// winning image's masks are re-encoded in the usual layout (maker in the
// low bits) together with the unchanged sideToMove/claimsLeft fields
// (both invariant under the group).  The minimum over the packed pair is
// the lexicographic minimum on (maker, breaker).  TT lookup and store use
// only this canonical key; moves are expanded from the canonical
// representative, and successors are canonicalized by their own eval
// call.  The result is exact: a state and all its D4 images share one
// value and one TT slot.
//
// first_moves_winning is reported in ORIGINAL coordinates: each opening
// point p in 0..n^2-1 is evaluated through its canonical successor, so
// symmetric first moves share a TT entry but the list names the original
// points.
//
// Limits: --maxnodes, --maxtt (canonical TT entries), --maxsec; hitting
// any limit stops immediately and reports outcome "limit"; nothing
// partial is ever cached.
//
// State key layout (unchanged from ../solver and ../solver2):
//
//	bits [0,n^2)        makerMask
//	bits [n^2,2*n^2)    breakerMask
//	bit  2*n^2          sideToMove (0 = maker, 1 = breaker)
//	bits [2*n^2+1,+5)   breakerClaimsLeft (canonical 0 when side == maker)
//
// Output: one JSON line on stdout, exit 0 (maker|breaker), 2 (limit).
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

type move struct {
	p     uint8
	score int
}

type solver struct {
	n, k, b int
	npts    int
	ptmask  uint64

	// triples[p]: for every forbidden quadruple containing p, the mask of
	// its other three points.  A Maker move to p is legal iff no such mask
	// is already inside the Maker set.
	triples [][]uint64
	// static quad-degree of each point (ordering heuristic)
	quaddeg []int

	// D4 permutations, old index -> new index, sorted lexicographically
	// (the canonical minimum does not depend on the order; sorting just
	// makes every auxiliary computation deterministic).
	perms [][]uint8

	orderMaker   string
	orderBreaker string

	// transposition table over CANONICAL keys: open addressing, slot empty
	// iff vals[i] == 0, keys[i] stores the raw canonical state key.
	ttKeys   []uint64
	ttVals   []uint8
	ttMask   uint64
	ttEnts   int
	ttEntCap int

	maxnodes int64
	deadline time.Time

	nodes   int64
	tthits  int64
	limited bool
}

func newSolver(n, k, b int, maxnodes int64, maxtt int, maxsec float64,
	orderMaker, orderBreaker string) *solver {
	s := &solver{n: n, k: k, b: b, npts: n * n, maxnodes: maxnodes,
		ttEntCap: maxtt, orderMaker: orderMaker, orderBreaker: orderBreaker}
	s.ptmask = (uint64(1) << uint(s.npts)) - 1
	s.triples = make([][]uint64, s.npts)
	s.quaddeg = make([]int, s.npts)
	s.ttKeys = make([]uint64, 1<<12)
	s.ttVals = make([]uint8, 1<<12)
	s.ttMask = uint64(len(s.ttKeys) - 1)
	s.deadline = time.Now().Add(time.Duration(maxsec * float64(time.Second)))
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

// ------------------------------------------------------------------- D4

// compose returns the permutation q[i] = g[p[i]] (apply p, then g).
func compose(g, p []uint8) []uint8 {
	q := make([]uint8, len(p))
	for i, v := range p {
		q[i] = g[v]
	}
	return q
}

// applyMask maps a point mask through a permutation (bit i -> bit perm[i]).
func applyMask(perm []uint8, mask uint64) uint64 {
	var out uint64
	for mask != 0 {
		bit := mask & -mask
		out |= 1 << uint(perm[bits.TrailingZeros64(bit)])
		mask ^= bit
	}
	return out
}

// buildD4 closes {rot90, flip} under composition, asserts the group has
// exactly 8 distinct elements (1 when n == 1) and that every element
// preserves the forbidden-quad family.
func (s *solver) buildD4(quads []uint64) {
	n := s.npts
	rot := make([]uint8, n)
	flip := make([]uint8, n)
	for i := 0; i < n; i++ {
		x, y := i%s.n, i/s.n
		rot[i] = uint8((s.n - 1 - y) + s.n*x) // (x,y) -> (n-1-y, x)
		flip[i] = uint8(x + s.n*(s.n-1-y))    // (x,y) -> (x, n-1-y)
	}

	type permKey [25]byte
	keyOf := func(p []uint8) permKey {
		var k permKey
		copy(k[:], p)
		return k
	}
	seen := map[permKey][]uint8{}
	id := make([]uint8, n)
	for i := range id {
		id[i] = uint8(i)
	}
	seen[keyOf(id)] = id
	for changed := true; changed; {
		changed = false
		current := make([][]uint8, 0, len(seen))
		for _, p := range seen {
			current = append(current, p)
		}
		for _, p := range current {
			for _, g := range [][]uint8{rot, flip} {
				q := compose(g, p)
				k := keyOf(q)
				if _, ok := seen[k]; !ok {
					seen[k] = q
					changed = true
				}
			}
		}
	}

	want := 8
	if s.n == 1 {
		want = 1
	}
	if len(seen) != want {
		panic(fmt.Sprintf("D4 closure: got %d permutations, want %d",
			len(seen), want))
	}
	for _, p := range seen {
		var seenImg [25]bool
		for _, v := range p {
			if seenImg[v] {
				panic("D4 permutation is not injective")
			}
			seenImg[v] = true
		}
	}
	s.perms = make([][]uint8, 0, len(seen))
	for _, p := range seen {
		s.perms = append(s.perms, p)
	}
	sort.Slice(s.perms, func(i, j int) bool {
		for t := range s.perms[i] {
			if s.perms[i][t] != s.perms[j][t] {
				return s.perms[i][t] < s.perms[j][t]
			}
		}
		return false
	})

	// every quad must map to a quad under every permutation
	quadSet := make(map[uint64]bool, len(quads))
	for _, q := range quads {
		quadSet[q] = true
	}
	for _, p := range s.perms {
		for _, q := range quads {
			if !quadSet[applyMask(p, q)] {
				panic("D4 permutation does not preserve the quad family")
			}
		}
	}
}

// canonicalKey returns the D4 image of key with the minimum packed pair
// (makerMask<<n^2 | breakerMask), i.e. the lexicographic minimum on
// (maker, breaker) over the group orbit.  sideToMove and claimsLeft are
// group-invariant and pass through unchanged.
func (s *solver) canonicalKey(key uint64) uint64 {
	m := key & s.ptmask
	bm := (key >> uint(s.npts)) & s.ptmask
	side := (key >> uint(2 * s.npts)) & 1
	c := (key >> uint(2*s.npts + 1)) & 15

	best := ^uint64(0)
	var bestM, bestB uint64
	for _, p := range s.perms {
		pm := applyMask(p, m)
		pb := applyMask(p, bm)
		v := pm<<uint(s.npts) | pb
		if v < best {
			best = v
			bestM, bestB = pm, pb
		}
	}
	return bestM | bestB<<uint(s.npts) | side<<uint(2*s.npts) |
		c<<uint(2*s.npts+1)
}

// ------------------------------------------------------------------- TT

func (s *solver) ttGrow() {
	nk := make([]uint64, len(s.ttKeys)*2)
	nv := make([]uint8, len(s.ttVals)*2)
	mask := uint64(len(nk) - 1)
	for i, v := range s.ttVals {
		if v == 0 {
			continue
		}
		k := s.ttKeys[i]
		h := hash64(k) & mask
		for nv[h] != 0 {
			h = (h + 1) & mask
		}
		nk[h], nv[h] = k, v
	}
	s.ttKeys, s.ttVals, s.ttMask = nk, nv, mask
}

func (s *solver) ttLookup(key uint64) (uint8, bool) {
	h := hash64(key) & s.ttMask
	for {
		v := s.ttVals[h]
		if v == 0 {
			return 0, false
		}
		if s.ttKeys[h] == key {
			return v, true
		}
		h = (h + 1) & s.ttMask
	}
}

// ttStore inserts key -> val.  Returns false when the entry budget is
// exhausted; the caller must then stop and report a limit.
func (s *solver) ttStore(key uint64, val uint8) bool {
	if s.ttEnts >= s.ttEntCap {
		return false
	}
	if (s.ttEnts+1)*10 >= len(s.ttKeys)*7 {
		s.ttGrow()
	}
	h := hash64(key) & s.ttMask
	for {
		v := s.ttVals[h]
		if v == 0 {
			s.ttKeys[h], s.ttVals[h] = key, val
			s.ttEnts++
			return true
		}
		if s.ttKeys[h] == key {
			return true
		}
		h = (h + 1) & s.ttMask
	}
}

// ------------------------------------------------------- rules (as solver)

// det4 computes an exact 4x4 integer determinant by Bareiss fraction-free
// Gaussian elimination (with a row swap when a pivot vanishes).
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
				s.quaddeg[p]++
			}
		}
	}
	return quads
}

func (s *solver) encode(m, bm, side, c uint64) uint64 {
	return m | bm<<uint(s.npts) | side<<uint(2*s.npts) | c<<uint(2*s.npts+1)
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
// key must be canonical; the test is group-invariant (see package doc).
func (s *solver) terminal(key uint64) (bool, uint8) {
	m := key & s.ptmask
	bm := (key >> uint(s.npts)) & s.ptmask
	if bits.OnesCount64(m) >= s.k {
		return true, winMaker
	}
	unclaimed := s.ptmask &^ (m | bm)
	if (key>>uint(2*s.npts))&1 == sideBreaker {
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

// ------------------------------------------------------------- heuristics

// makerFlex counts the legal Maker claims still available with Maker set mm.
func (s *solver) makerFlex(mm, bm uint64) int {
	unclaimed := s.ptmask &^ (mm | bm)
	cnt := 0
	for p := uint(0); p < uint(s.npts); p++ {
		bit := uint64(1) << p
		if unclaimed&bit == 0 {
			continue
		}
		if s.legal(mm, p) {
			cnt++
		}
	}
	return cnt
}

func (s *solver) centerScore(p uint8) int {
	x := int(p) % s.n
	y := int(p) / s.n
	return -(abs(2*x-(s.n-1)) + abs(2*y-(s.n-1)))
}

func abs(v int) int {
	if v < 0 {
		return -v
	}
	return v
}

// makerScore ranks a legal Maker claim p of the current Maker set m.
func (s *solver) makerScore(m, bm uint64, p uint8) int {
	switch s.orderMaker {
	case "flex":
		return s.makerFlex(m|uint64(1)<<p, bm)
	case "center":
		return s.centerScore(p)
	default: // "quaddeg"
		return s.quaddeg[p]
	}
}

// breakerScore ranks a Breaker claim p against the current Maker set m.
func (s *solver) breakerScore(m, bm uint64, p uint8) int {
	switch s.orderBreaker {
	case "flex":
		if !s.legal(m, uint(p)) {
			return -1
		}
		return s.makerFlex(m, bm|uint64(1)<<p) + s.quaddeg[p]
	case "center":
		return s.centerScore(p)
	default: // "quaddeg"
		if !s.legal(m, uint(p)) {
			return -1
		}
		return s.quaddeg[p]
	}
}

func sortMoves(cand []move) {
	// insertion sort, descending score; ties keep ascending point index
	// (moves are appended in ascending p), so the order is deterministic.
	for i := 1; i < len(cand); i++ {
		v := cand[i]
		j := i
		for j > 0 && cand[j-1].score < v.score {
			cand[j] = cand[j-1]
			j--
		}
		cand[j] = v
	}
}

// ------------------------------------------------------------------ search

// eval returns the winner from raw under optimal play.  raw is
// canonicalized first; the bool is false only when a search limit was hit
// before this node could be proven (nothing partial is cached).
func (s *solver) eval(raw uint64) (uint8, bool) {
	s.nodes++
	key := s.canonicalKey(raw)
	if v, ok := s.ttLookup(key); ok {
		s.tthits++
		return v, true
	}
	if s.nodes >= s.maxnodes || s.ttEnts >= s.ttEntCap {
		s.limited = true
		return winNone, false
	}
	if s.nodes&1023 == 0 && time.Now().After(s.deadline) {
		s.limited = true
		return winNone, false
	}

	if term, w := s.terminal(key); term {
		if !s.ttStore(key, w) {
			s.limited = true
			return winNone, false
		}
		return w, true
	}

	m := key & s.ptmask
	bm := (key >> uint(s.npts)) & s.ptmask

	var buf [25]move // npts <= 25; local so recursion cannot clobber it

	if (key>>uint(2*s.npts))&1 == sideMaker {
		// Maker to move: Maker wins iff some legal claim wins.  Moves are
		// expanded from the canonical representative; the child is
		// canonicalized by its own eval call.
		cand := buf[:0]
		for p := uint8(0); int(p) < s.npts; p++ {
			bit := uint64(1) << p
			if m&bit != 0 || bm&bit != 0 {
				continue
			}
			if !s.legal(m, uint(p)) {
				continue
			}
			cand = append(cand, move{p: p, score: s.makerScore(m, bm, p)})
		}
		sortMoves(cand)
		for _, mv := range cand {
			child := s.encode(m|uint64(1)<<mv.p, bm, sideBreaker, uint64(s.b))
			w, ok := s.eval(child)
			if !ok {
				return winNone, false
			}
			if w == winMaker {
				if !s.ttStore(key, winMaker) {
					s.limited = true
					return winNone, false
				}
				return winMaker, true
			}
		}
		if !s.ttStore(key, winBreaker) {
			s.limited = true
			return winNone, false
		}
		return winBreaker, true
	}

	// Breaker to move: Breaker wins iff some claim wins.
	c := (key >> uint(2*s.npts+1)) & 15
	cand := buf[:0]
	for p := uint8(0); int(p) < s.npts; p++ {
		bit := uint64(1) << p
		if m&bit != 0 || bm&bit != 0 {
			continue
		}
		cand = append(cand, move{p: p, score: s.breakerScore(m, bm, p)})
	}
	sortMoves(cand)
	for _, mv := range cand {
		var child uint64
		if c == 1 {
			child = s.encode(m, bm|uint64(1)<<mv.p, sideMaker, 0)
		} else {
			child = s.encode(m, bm|uint64(1)<<mv.p, sideBreaker, c-1)
		}
		w, ok := s.eval(child)
		if !ok {
			return winNone, false
		}
		if w == winBreaker {
			if !s.ttStore(key, winBreaker) {
				s.limited = true
				return winNone, false
			}
			return winBreaker, true
		}
	}
	if !s.ttStore(key, winMaker) {
		s.limited = true
		return winNone, false
	}
	return winMaker, true
}

// firstMoves evaluates every legal opening move in ORIGINAL coordinates
// (each successor is canonicalized inside eval); nil if incomplete.
func (s *solver) firstMoves() ([]int, bool) {
	out := []int{}
	for p := uint8(0); int(p) < s.npts; p++ {
		m := uint64(1) << p
		if !s.legal(m, uint(p)) {
			continue
		}
		w, ok := s.eval(s.encode(m, 0, sideBreaker, uint64(s.b)))
		if !ok {
			return nil, false
		}
		if w == winMaker {
			out = append(out, int(p))
		}
	}
	return out, true
}

// ------------------------------------------------------------------ output

type result struct {
	N                 int      `json:"n"`
	K                 int      `json:"k"`
	B                 int      `json:"b"`
	Outcome           string   `json:"outcome"`
	D4Perms           int      `json:"d4_perms"`
	Nodes             int64    `json:"nodes"`
	TTHits            int64    `json:"tt_hits"`
	TTEntries         int      `json:"tt_entries"`
	Seconds           float64  `json:"seconds"`
	FirstMovesWinning *[]int   `json:"first_moves_winning"`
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
	maxnodes := flag.Int64("maxnodes", 1_000_000_000, "node budget")
	maxtt := flag.Int("maxtt", 30_000_000, "canonical TT entry budget")
	maxsec := flag.Float64("maxsec", 1200, "wall-clock budget in seconds")
	orderMaker := flag.String("order-maker", "flex", "Maker move order: flex|quaddeg|center")
	orderBreaker := flag.String("order-breaker", "flex", "Breaker move order: flex|quaddeg|center")
	firstMoves := flag.Bool("first-moves", false, "also evaluate every legal opening move")
	printQuads := flag.Bool("print-quads", false, "only print the forbidden-quadruple digest")
	flag.Parse()

	if *n < 1 || *n > 5 {
		fmt.Fprintln(os.Stderr, "n must be in 1..5 (state key must fit uint64)")
		os.Exit(3)
	}
	s := newSolver(*n, *k, *b, *maxnodes, *maxtt, *maxsec,
		*orderMaker, *orderBreaker)
	quads := s.computeQuads()
	s.buildD4(quads)

	if *printQuads {
		out := map[string]interface{}{
			"n":        *n,
			"nquads":   len(quads),
			"sha256":   quadDigest(quads),
			"quads":    quads,
			"index":    "point (x,y) <-> index x + n*y",
			"d4_perms": len(s.perms),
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
	w, ok := s.eval(s.encode(0, 0, sideMaker, 0))
	elapsed := time.Since(start).Seconds()

	res := result{N: *n, K: *k, B: *b, D4Perms: len(s.perms),
		Nodes: s.nodes, TTHits: s.tthits, TTEntries: s.ttEnts,
		FirstMovesWinning: nil}

	if !ok {
		res.Outcome = "limit"
		res.Seconds = float64(int64(elapsed*1000)) / 1000
		emit(res)
		os.Exit(2)
	}

	if w == winMaker {
		res.Outcome = "maker"
	} else {
		res.Outcome = "breaker"
	}

	if *firstMoves {
		if res.Outcome == "maker" {
			fm, done := s.firstMoves()
			if done {
				res.FirstMovesWinning = &fm
			}
			// nil stays null in JSON: opening moves were not all decided
		} else {
			empty := []int{}
			res.FirstMovesWinning = &empty
		}
	}

	res.Seconds = float64(int64(elapsed*1000)) / 1000
	emit(res)
}
