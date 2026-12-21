import Kyouen.CertificateSoundness
import Lean.Elab.Tactic.Omega

/-!
# Fixed-pairing strategies for block-avoidance games: an exact static criterion

Points are elements of a type `α` with decidable equality. A forbidden family `fam : List (List α)`
lists the point lists that must never be fully occupied (for Kyouen: the collinear or cocircular
4-subsets of a board). A position is safe when it contains no forbidden list, and a legal move adds
one unused board point while keeping the position safe.

The pairing player answers every opponent move `p` with the fixed reply `τ p`, where `τ` is an
involution. `Danger` is a finite family of local conditions, one per forbidden list `F` and reply
point `y ∈ F`: the forced closure `U τ s0 F y` (root stones plus both members of every pair meeting
`F` away from `y`, `τ y` and the root) must be unsafe, or its extension by `τ y` must be.

Main results, for a τ-closed root `s0`:

* `danger_iff`: a danger exists iff some τ-closed safe superset `S ⊇ s0` admits a legal move `x`
  whose prescribed reply `τ x` is illegal.
* `pairing_losing`: without danger, the root is a losing state for the player to move.
* `danger_pairing_fails`: with danger, the prescribed reply is illegal in a reachable τ-closed
  safe position.

A root of one opening stone `c` is covered by taking `τ c = c` (`pairing_losing` only needs
`τ x ≠ x` off the root).
-/

namespace Kyouen.Pairing

variable {α : Type} [DecidableEq α]

/-- A position is safe when it contains no forbidden list. -/
def SafeF (fam : List (List α)) (s : List α) : Prop :=
  ∀ F ∈ fam, ¬ F ⊆ s

instance (fam : List (List α)) (s : List α) : Decidable (SafeF fam s) := by
  unfold SafeF
  infer_instance

omit [DecidableEq α] in
/-- Safety passes to subsets. -/
theorem safeF_of_subset {fam : List (List α)} {s t : List α}
    (hs : SafeF fam s) (h : t ⊆ s) : SafeF fam t :=
  fun F hF hFt => hs F hF (fun _ ha => h (hFt ha))

/-- An unsafe position contains some forbidden list (constructive). -/
theorem exists_subset_of_not_safeF {fam : List (List α)} {s : List α} :
    ¬ SafeF fam s → ∃ F ∈ fam, F ⊆ s := by
  induction fam with
  | nil => intro h; exact absurd h (fun hn => hn (fun _ hF _ => List.not_mem_nil hF))
  | cons G fam ih =>
    intro h
    by_cases hG : G ⊆ s
    · exact ⟨G, List.mem_cons.mpr (Or.inl rfl), hG⟩
    · obtain ⟨F, hF, hFs⟩ :=
        ih (fun hsafe => h (fun F' hF' hF's => by
          rcases List.mem_cons.mp hF' with hF' | hF'
          · exact absurd (hF' ▸ hF's) hG
          · exact hsafe F' hF' hF's))
      exact ⟨F, List.mem_cons.mpr (Or.inr hF), hFs⟩

/-- Legal moves add one unused board point while staying safe. -/
def movesF (board : List α) (fam : List (List α)) (s : List α) : List (List α) :=
  board.filterMap fun p =>
    if p ∉ s ∧ SafeF fam (p :: s) then some (p :: s) else none

theorem mem_movesF {board : List α} {fam : List (List α)} {s t : List α} :
    t ∈ movesF board fam s ↔
      ∃ p, p ∈ board ∧ p ∉ s ∧ SafeF fam (p :: s) ∧ t = p :: s := by
  simp only [movesF, List.mem_filterMap]
  constructor
  · rintro ⟨p, hp, h⟩
    split at h
    next hlegal => exact ⟨p, hp, hlegal.1, hlegal.2, (Option.some.inj h).symm⟩
    next => contradiction
  · rintro ⟨p, hp, hnot, hsafe, rfl⟩
    exact ⟨p, hp, by simp [hnot, hsafe]⟩

/-- Both members of every pair `{r, τ r}` with `r` in `F`, away from `y`, `τ y` and the root. -/
def pairsOf (τ : α → α) (s0 F : List α) (y : α) : List α :=
  match F with
  | [] => []
  | r :: F' => (if r = y ∨ r = τ y ∨ r ∈ s0 then [] else [r, τ r]) ++ pairsOf τ s0 F' y

/-- The τ-closure of a forbidden list `F` with reply point `y`: root stones plus forced pairs. -/
def U (τ : α → α) (s0 F : List α) (y : α) : List α :=
  s0 ++ pairsOf τ s0 F y

theorem mem_pairsOf {τ : α → α} {s0 F : List α} {y z : α} :
    z ∈ pairsOf τ s0 F y ↔
      ∃ r ∈ F, r ≠ y ∧ r ≠ τ y ∧ r ∉ s0 ∧ (z = r ∨ z = τ r) := by
  induction F with
  | nil => simp [pairsOf]
  | cons r F' ih =>
    rw [pairsOf, List.mem_append, ih]
    split
    · next h =>
      simp only [List.not_mem_nil, false_or]
      constructor
      · intro hr
        obtain ⟨r', hr', hy, hty, hs0, hz⟩ := hr
        exact ⟨r', List.mem_cons.mpr (Or.inr hr'), hy, hty, hs0, hz⟩
      · intro hr
        obtain ⟨r', hr', hy, hty, hs0, hz⟩ := hr
        rcases List.mem_cons.mp hr' with rfl | hr'
        · rcases h with h | h | h
          · exact absurd h hy
          · exact absurd h hty
          · exact absurd h hs0
        · exact ⟨r', hr', hy, hty, hs0, hz⟩
    · next h =>
      have hney : r ≠ y := fun hh => h (Or.inl hh)
      have hneτ : r ≠ τ y := fun hh => h (Or.inr (Or.inl hh))
      have hns0 : r ∉ s0 := fun hh => h (Or.inr (Or.inr hh))
      constructor
      · intro hl
        rcases hl with hl | hl
        · refine ⟨r, List.mem_cons.mpr (Or.inl rfl), hney, hneτ, hns0, ?_⟩
          rcases List.mem_cons.mp hl with hz | hz
          · exact Or.inl hz
          · rcases List.mem_cons.mp hz with hz | hz
            · exact Or.inr hz
            · exact absurd hz List.not_mem_nil
        · obtain ⟨r', hr', hy', hty', hs0', hz⟩ := hl
          exact ⟨r', List.mem_cons.mpr (Or.inr hr'), hy', hty', hs0', hz⟩
      · intro hr
        obtain ⟨r', hr', hy', hty', hs0', hz⟩ := hr
        rcases List.mem_cons.mp hr' with hr' | hr'
        · refine Or.inl ?_
          rcases hz with hz | hz
          · exact List.mem_cons.mpr (Or.inl (hz.trans hr'))
          · exact List.mem_cons.mpr
              (Or.inr (List.mem_cons.mpr (Or.inl (hz.trans (congrArg τ hr')))))
        · exact Or.inr ⟨r', hr', hy', hty', hs0', hz⟩

theorem mem_U {τ : α → α} {s0 F : List α} {y z : α} :
    z ∈ U τ s0 F y ↔
      z ∈ s0 ∨ ∃ r ∈ F, r ≠ y ∧ r ≠ τ y ∧ r ∉ s0 ∧ (z = r ∨ z = τ r) := by
  simp [U, mem_pairsOf]

theorem subset_U {τ : α → α} {s0 F : List α} {y : α} : s0 ⊆ U τ s0 F y :=
  fun _ hz => mem_U.mpr (Or.inl hz)

/-- The closure of a τ-closed root is τ-closed. -/
theorem closed_U {τ : α → α} (hinv : ∀ x, τ (τ x) = x) {s0 F : List α} {y : α}
    (hs0 : ∀ r ∈ s0, τ r ∈ s0) : ∀ r, τ r ∈ U τ s0 F y ↔ r ∈ U τ s0 F y := by
  intro r
  rw [mem_U, mem_U]
  constructor
  · rintro (h | ⟨q, hqF, hqy, hqτy, hqs0, (h | h)⟩)
    · exact Or.inl (by rw [← hinv r]; exact hs0 (τ r) h)
    · exact Or.inr ⟨q, hqF, hqy, hqτy, hqs0, Or.inr (by rw [← hinv r]; exact congrArg τ h)⟩
    · exact Or.inr ⟨q, hqF, hqy, hqτy, hqs0, Or.inl (by rw [← hinv r, ← hinv q]; exact congrArg τ h)⟩
  · rintro (h | ⟨q, hqF, hqy, hqτy, hqs0, (h | h)⟩)
    · exact Or.inl (hs0 r h)
    · exact Or.inr ⟨q, hqF, hqy, hqτy, hqs0, Or.inr (by rw [h])⟩
    · exact Or.inr ⟨q, hqF, hqy, hqτy, hqs0, Or.inl (by rw [h, hinv q])⟩

/-- A danger: for some forbidden list `F` and reply point `y`, the forced closure `U` is safe and
even `U + {τ y}` is safe. -/
def Danger (τ : α → α) (s0 : List α) (fam : List (List α)) : Prop :=
  ∃ F ∈ fam, ∃ y ∈ F, y ∉ s0 ∧ SafeF fam (U τ s0 F y) ∧ SafeF fam (τ y :: U τ s0 F y)

/-- **Theorem A (exact static criterion).** A danger exists iff some τ-closed safe superset `S` of
the root has a legal move `x` whose prescribed reply `τ x` is illegal. -/
theorem danger_iff {τ : α → α} (hinv : ∀ x, τ (τ x) = x)
    {s0 : List α} {fam : List (List α)} (hs0 : ∀ r ∈ s0, τ r ∈ s0) :
    Danger τ s0 fam ↔
      ∃ S x, s0 ⊆ S ∧ SafeF fam S ∧ (∀ r, τ r ∈ S ↔ r ∈ S) ∧ x ∉ S ∧
        SafeF fam (x :: S) ∧ ¬ SafeF fam (τ x :: x :: S) := by
  constructor
  · rintro ⟨F, hFfam, y, hyF, hys0, hUsafe, hxyUsafe⟩
    refine ⟨U τ s0 F y, τ y, subset_U, hUsafe, closed_U hinv hs0, ?_, hxyUsafe, ?_⟩
    · intro h
      rcases mem_U.mp h with h | ⟨q, hqF, hqy, hqτy, hqs0, (h | h)⟩
      · have h2 := hs0 (τ y) h
        rw [hinv y] at h2
        exact hys0 h2
      · exact hqτy h.symm
      · have h2 := congrArg τ h
        rw [hinv y, hinv q] at h2
        exact hqy h2.symm
    · rw [hinv y]
      intro hsafe
      apply hsafe F hFfam
      intro r hr
      by_cases h1 : r = y
      · simp [h1]
      · by_cases h2 : r = τ y
        · simp [h2]
        · by_cases h3 : r ∈ s0
          · simp [mem_U.mpr (Or.inl h3)]
          · simp [mem_U.mpr (Or.inr ⟨r, hr, h1, h2, h3, Or.inl rfl⟩)]
  · rintro ⟨S, x, hs0S, hSsafe, hSclosed, hxS, hxsafe, hnotsafe⟩
    obtain ⟨F, hFfam, hFsub⟩ := exists_subset_of_not_safeF hnotsafe
    have hτxF : τ x ∈ F := by
      by_cases hmem : τ x ∈ F
      · exact hmem
      · exfalso
        apply hxsafe F hFfam
        intro r hr
        rcases List.mem_cons.mp (hFsub hr) with h1 | h1
        · exact absurd (h1 ▸ hr) hmem
        · exact h1
    have hUS : U τ s0 F (τ x) ⊆ S := by
      intro z hz
      rcases mem_U.mp hz with h | ⟨q, hqF, hqτx, hqx, hqs0, hzr⟩
      · exact hs0S h
      · have hqS : q ∈ S := by
          have h1 := hFsub hqF
          rcases List.mem_cons.mp h1 with h1 | h1
          · exact absurd h1 hqτx
          · rcases List.mem_cons.mp h1 with h1 | h1
            · exact absurd h1 (by rwa [hinv x] at hqx)
            · exact h1
        rcases hzr with hzr | hzr
        · subst hzr
          exact hqS
        · subst hzr
          exact (hSclosed q).mpr hqS
    have hτxS : τ x ∉ s0 := by
      intro h
      exact hxS ((hSclosed x).mp (hs0S h))
    refine ⟨F, hFfam, τ x, hτxF, hτxS, safeF_of_subset hSsafe hUS, ?_⟩
    have hsub : τ (τ x) :: U τ s0 F (τ x) ⊆ x :: S := by
      intro z hz
      rcases List.mem_cons.mp hz with rfl | hz
      · simp [hinv x]
      · exact List.mem_cons.mpr (Or.inr (hUS hz))
    exact safeF_of_subset hxsafe hsub

/-- **Theorem C (the fixed pairing fails exactly at a danger).** -/
theorem danger_pairing_fails {τ : α → α} (hinv : ∀ x, τ (τ x) = x)
    {s0 : List α} {fam : List (List α)} (hs0 : ∀ r ∈ s0, τ r ∈ s0)
    (hD : Danger τ s0 fam) :
    ∃ S x, s0 ⊆ S ∧ SafeF fam S ∧ (∀ r, τ r ∈ S ↔ r ∈ S) ∧ x ∉ S ∧
      SafeF fam (x :: S) ∧ ¬ SafeF fam (τ x :: x :: S) :=
  (danger_iff hinv hs0).mp hD

omit [DecidableEq α] in
/-- τ-closedness is preserved by adding the pair `p, τ p`. -/
theorem closed_pair {τ : α → α} (hinv : ∀ x, τ (τ x) = x)
    {u : List α} (hu : ∀ r, τ r ∈ u ↔ r ∈ u) (p : α) :
    ∀ r, τ r ∈ τ p :: p :: u ↔ r ∈ τ p :: p :: u := by
  intro x
  have hxp : τ x = p ↔ x = τ p :=
    ⟨fun h => by simpa only [hinv] using congrArg τ h,
      fun h => by simp [h, hinv]⟩
  have hxtp : τ x = τ p ↔ x = p :=
    ⟨fun h => by simpa only [hinv] using congrArg τ h,
      fun h => by simp [h]⟩
  simp only [List.mem_cons, hxp, hxtp, hu x]
  exact or_left_comm

/-- **Theorem B (the pairing strategy wins).** If `τ` is an involution without fixed points off the
root, preserves the board, the root `s0` is τ-closed, safe, duplicate-free and inside the board,
and there is no danger, then the root is losing for the player to move: the reply `τ p` to every
legal move `p` is legal and keeps the position τ-closed. -/
theorem pairing_losing {τ : α → α} (hinv : ∀ x, τ (τ x) = x)
    {board : List α} (hboard : ∀ x ∈ board, τ x ∈ board)
    {fam : List (List α)} {s0 : List α}
    (hfree : ∀ x, x ∉ s0 → τ x ≠ x)
    (hs0board : s0 ⊆ board) (hs0 : ∀ r ∈ s0, τ r ∈ s0)
    (hs0nodup : s0.Nodup) (hs0safe : SafeF fam s0)
    (hD : ¬ Danger τ s0 fam) :
    Kyouen.Losing (movesF board fam) s0 := by
  have hs0closed : ∀ r, τ r ∈ s0 ↔ r ∈ s0 := by
    intro r
    constructor
    · intro h
      have h2 := hs0 (τ r) h
      rwa [hinv r] at h2
    · exact hs0 r
  have aux : ∀ k (u : List α), board.length - u.length = k →
      s0 ⊆ u → u.Nodup → u ⊆ board → SafeF fam u →
      (∀ r, τ r ∈ u ↔ r ∈ u) → Kyouen.Losing (movesF board fam) u := by
    intro k
    induction k using Nat.strongRecOn with
    | ind k ih =>
      intro u hk hs0u hnu hsub husafe huclosed
      apply Kyouen.Losing.all
      intro t ht
      obtain ⟨p, hpboard, hpnot, hpsafe, rfl⟩ := mem_movesF.mp ht
      have hτpboard : τ p ∈ board := hboard p hpboard
      have hps0 : p ∉ s0 := fun h => hpnot (hs0u h)
      have hτpnot : τ p ∉ p :: u := by
        simp only [List.mem_cons, not_or]
        refine ⟨hfree p hps0, fun h => hpnot ((huclosed p).mp h)⟩
      have hreplySafe : SafeF fam (τ p :: p :: u) := by
        by_cases hns : SafeF fam (τ p :: p :: u)
        · exact hns
        · exact absurd ((danger_iff hinv hs0).mpr ⟨u, p, hs0u, husafe, huclosed, hpnot, hpsafe, hns⟩) hD
      have hrMem : τ p :: p :: u ∈ movesF board fam (p :: u) :=
        mem_movesF.mpr ⟨τ p, hτpboard, hτpnot, hreplySafe, rfl⟩
      apply Kyouen.Winning.move hrMem
      have hrn : (τ p :: p :: u).Nodup := by
        simp only [List.nodup_cons]
        exact ⟨hτpnot, hpnot, hnu⟩
      have hrsub : τ p :: p :: u ⊆ board := by
        intro x hx
        simp only [List.mem_cons] at hx
        rcases hx with rfl | rfl | hx
        · exact hτpboard
        · exact hpboard
        · exact hsub hx
      have hrbound := hrn.length_le_of_subset hrsub
      have hrlt : board.length - (τ p :: p :: u).length < k := by
        simp only [List.length_cons] at hrbound ⊢
        omega
      have hs0reply : s0 ⊆ τ p :: p :: u := fun x hx =>
        List.mem_cons.mpr (Or.inr (List.mem_cons.mpr (Or.inr (hs0u hx))))
      exact ih _ hrlt _ rfl hs0reply hrn hrsub hreplySafe (closed_pair hinv huclosed p)
  exact aux _ s0 rfl (fun _ h => h) hs0nodup hs0board hs0safe hs0closed

end Kyouen.Pairing
