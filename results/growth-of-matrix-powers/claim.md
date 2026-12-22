**Claim.** Let A and B be complex n×n matrices with the same eigenvalues and the same singular values (with multiplicity), and spectral radius ρ<1. Let P(M)=sup over k≥0 of ‖M^k‖ (spectral norm), the peak growth of powers.

- n=2: P(A)=P(B) (known: A and B are unitarily similar).
- n=3: P(B) ≤ min{267/(1−ρ), 11/(1−ρ)²}·P(A). The order 1/(1−ρ) cannot be improved: explicit pairs with a single eigenvalue r≥1/2 have ratio at least 1/(42(1−r)).
- n≥4: no bound in terms of n and ρ exists. For every r in (0,1), explicit real pairs with only eigenvalue r have unbounded P(B)/P(A).

**Scope.** The n=3 bound concerns the peak only; at a fixed power, such as ‖B²‖/‖A²‖, the ratio is unbounded even for n=3. The constants 267 and 42 are not optimised.

**Evidence.** Complete proof. Exact rational arithmetic confirms the example pairs. Numerical searches over 3×3 pairs found no violation; the largest value of (1−ρ)P(B)/P(A) was 1.35 in 1,500 random pairs and 2.85 when repeated eigenvalues were targeted, so 267 is far from tight. A supplied 4×4 pair with eigenvalue 3/4 and identical singular values peaks at 14.84 versus 80.61.

**Closest prior work.** Ransford (2007) showed that equal resolvent norms do not control the norms of individual powers (the peak is still controlled up to a factor e·n, by the Kreiss matrix theorem). If all singular values of A−zI and B−zI agree for every z, then ‖p(A)‖ and ‖p(B)‖ agree within √n for every polynomial p (Ransford 2007, Theorem 1.3), exactly for n≤3, and within √(n−2) for n≥4 (Ransford–Walsh 2022). Here agreement is required only at z=0, plus equal eigenvalues; the result locates where peak control is lost, between dimensions 3 and 4. No earlier statement of this was found in a limited search.
