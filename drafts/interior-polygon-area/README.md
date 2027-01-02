# How far apart can the areas of two interior lattice hulls be?

**Open review draft** · AI generated · Unconfirmed and unscored · Priority unresolved

[PDF](paper.pdf) · [LaTeX](paper.tex) · [Certificate](certificate.json) · [Verifier](verify_theorem.py) · [All drafts](../README.md)

A second AI model family checked the main argument on 2 January 2027 and found that it holds. Finite checks do not establish the general claims. Priority and human review remain open.

Two lattice polygons can have the same number of lattice points at every positive integer scale. How different can the areas be after taking the convex hull of just the strictly interior lattice points?

## Candidate and assumptions

Start with convex polygons of positive area whose vertices have integer coordinates. Match their Ehrhart polynomials, lattice widths and cyclic sequences of lattice edge lengths. The width is the smallest range of a nonzero integer linear form. An edge's lattice length is the greatest common divisor of its coordinate changes in absolute value.

Let $I$ be the common number of interior lattice points and $w\ge4$ the fixed width. The comparison uses the coefficient

$$
C_w=\frac{1}{w-1}-\frac{1}{\lfloor w^2/4\rfloor}.
$$

The upper estimate for the area gap is $C_w I+O_w(1)$. The proposed examples attain $C_w I$ exactly for infinitely many counts. They use a common triangular base from $(0,0)$ to $(w,0)$ and move an equally high apex from horizontal position 1 to $\lfloor w/2\rfloor$. Choosing the height by divisibility keeps both sloping edges primitive. Adding a unit vertical segment to each triangle produces matched pentagons with gap $C_w(I-w+1)$.

At width four these pentagons realize every positive integer gap. A separate pair has interior areas 2 and $5/2$. The best additive error remains open here.

## Prior work and finite evidence

**The coefficient follows easily from earlier work.** One of its two terms is Castryck's published bound on boundary points at fixed lattice width (*Moving Out the Edges of a Lattice Polygon*, Theorem 8), applied to the interior hull. The other is a short concavity estimate, and the triangles are equality cases. What the draft adds is that the two extremes can share all the outer data.

The manuscript uses established area and slice estimates, including the Koelman identity in Bohnert's area form. The estimates of Leitz and coauthors and Castryck and Cools already imply the width-four upper coefficient $1/12$. The focus here is simultaneous attainment with matched outer data. No priority is claimed for the inequalities.

The verifier constructs the interior hulls of 36 triangles and 36 pentagons for widths four through nine, plus the two small examples. The certificate records the pentagon data and small examples. The triangle checks compare enumerated hulls directly with the formulas.

## Quick check

Run from this folder with Python 3.10 or newer and assertions enabled. Only the standard library is required.

~~~sh
python -I -B -S verify_theorem.py
~~~
