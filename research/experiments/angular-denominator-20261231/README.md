# Multiplicity-sensitive angular bounds for ordinary rational center denominator

Let a true circle have rational center with ordinary least positive denominator q and reduced squared radius A/B>0, and let it have m≥3 distinct integer points under consideration. All bounds apply to any selected m points, not only to the complete circle. Write κ=2 if v₂(B) is odd and κ=1 otherwise. Put

    A_free = ∏_{p≡1 mod4, p∤q} p^{v_p(A)},
    Lnorm = q²/κ,
    Tnorm = 2 Lnorm if q is odd, Lnorm otherwise,
    q' = 2q if q odd, q otherwise,
    k = q'/2.

Then, with f(m)=4 sin²(π/m) sin(2π/m),

    k Tnorm ≤ f(m) A_free ≤ 8π³ A_free/m³.         (1)

Further, if m≥4 and q>2,

    3 k Tnorm ≤ 4 A_free.                          (2)

For integer squared radius q is odd, so (1) gives q³≤2 sin²(π/m) sin(2π/m) A_free. At m=3 this is q³≤3√3 A_free/4, half the old K8195 bound with A_free≤A. For m≥4 and q>2, (2) gives q³≤(2/3)A_free (integer radius or other odd q). For even q the corresponding inequalities are q³≤2κ f(m) A_free and q³≤(8κ/3)A_free. The leading constants in these bounds for q large or fixed m are not claimed optimal.

## Proof

1. Use K8252 (rational-radius shell classification): the points have numerator-shell representatives z_i∈Z[i], |z_i|²=A, all congruent to the same unit modulo Gaussian denominator d, with ordinary least denominator q of the center. Define L=lcm(d,conj(d)), up to units. Then |L|²=q²/κ. Each z_i is a unit modulo d. Every p≡3 mod4 dividing A appears to even exponent and the factor p^{v_p(A)/2} divides every z_i. The ramified factor (1+i)^{v₂(A)} also divides every z_i. For a split p|q with p|A, at least one Gaussian prime over p divides d. It cannot divide z_i, so all the p-power of |z_i|² arises from the conjugate prime, identically for every i. Both primes over p cannot divide d in this case. Multiply these forced factors to get a common G of norm A/A_free, coprime to d. (It need not be coprime to L; no such assumption is used.) Put w_i=z_i/G. Then |w_i|²=A_free odd, and division modulo d preserves the common invertible residue. As in K8252, equal norms imply w_i≡w_j modulo both d and conj(d), hence modulo L.

2. Since all w_i have odd norm, their real-plus-imaginary parity is odd. Their differences are also divisible by 1+i. Thus J=lcm(L,1+i) divides every difference and has norm Tnorm. In particular, if q is odd, L is associated to q and J to (1+i)q; if q is even already 1+i divides L. Define lattice points U_i=(w_i−w₀)/J, circumcenter c'=−w₀/J, squared radius R²=A_free/Tnorm. The tuple center denominator is exactly q': the numerator w₀ is coprime to J because gcd(A_free,q)=1 and A_free odd; hence the Gaussian denominator J stays reduced, and its ordinary least denominator is the integer q' above. (When L=q/(1+i), the even case, its ramified exponent is odd and the ordinary least denominator is q.) For any distinct i,j,l the nonzero signed determinant D of two displacement vectors is an integer. Solving the two circumcenter equations shows 2D c' has integer real and imaginary parts, so q' divides 2D. Therefore |D|≥k.

3. Sort the m points around the circle; successive positive angular gaps sum to 2π. Some consecutive two gaps α,β have total ≤4π/m. The three corresponding points have doubled triangle area
       |D| = 4 R² sin(α/2) sin(β/2) sin((α+β)/2).
   For fixed t=(α+β)/2, the product of the first two sine factors is at most sin²(t/2). The function 4 sin²(t/2) sin t = 2(1−cos t) sin t is increasing on 0≤t≤2π/3, since its derivative is 2(1−cos t)(2 cos t+1) there. Therefore |D|≤4R² sin²(π/m) sin(2π/m)=R² f(m). Combine with k≤|D| and sin x≤x to prove (1).

4. Independently select any cyclic quadrilateral of four distinct points among the m. Its four doubled triangle areas are positive multiples of k. If all equal k, translate the first vertex to 0 and take the two adjacent displacement vectors b,d as a basis. Equality of the signed determinants of the triangles along the two edges gives the remaining vertex b+d, so the quadrilateral is a parallelogram. Cyclic parallelograms are rectangles with center (b+d)/2 in translated coordinates, ordinary denominator at most 2. This contradicts q'>2. Thus at least one doubled triangle area is at least 2k; the complementary triangle across its diagonal has area at least k/2. The quadrilateral area is consequently at least 3k/2, while its area is at most 2R² (half the product of diagonal lengths times the sine of their angle; each diagonal length≤2R). Rearrangement proves (2).

These arguments are elementary beyond the Gaussian shell transform. They differ from the stronger high-m determinant exponent in the neighboring Phase60 item: this provides explicit angular m dependence and a four-point improvement without a high-order determinant. For general arc-concentration prior art, see Rudnick, [Points on circles](https://www.math.tau.ac.il/~rudnick/courses/open%20problems%202018/points%20on%20circles.pdf), section on short arcs and Heron's formula; the role of the center denominator and forced shell factors is the specific deduction here. No academic priority claim, whole-grid extremal solution, or game algorithm improvement is asserted.

## Independent audit

`python verify.py > audit.json` (standard library). Enumerate every noncollinear triple in four labeled rectangular windows (5×5, 6×7, 8×8, 10×10), compute exact rational center and radius by solving perpendicular-bisector equations, and collect every observed incidence at that center and radius. There are 210,442 noncollinear triples and 119,175 circle-window records, not translation-quotiented. Check the required divisibility of the transformed doubled area directly as an integer quotient of B times the original determinant by (A/A_free)Tnorm; no Gaussian point enumeration is used. Check the exact squared m=3 bound, the m≥4 and q>2 bound (8,824 records), the rational π<355/113 consequence, and the angular bound exactly for m=3,4 and via a rigorously lower-bounding rational alternating Taylor polynomial and π>333/106 for m≥5 (the stronger inequality implies the true one). All pass. Only points in each window are counted, so these are independent finite audits of the universal inequalities for selected point sets; not a complete all-circle count.
