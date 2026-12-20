# Opposite stability with matching cyclic histories in a scalar delay equation

## Abstract

For every prescribed order, two primitive periodic schedules using delays one and two can have identical cyclic factor counts through that order while producing opposite strict stability at the same gain. We give an explicit family whose matching order approaches half the period and locate its first unequal count. A two-dimensional trace identity and an endpoint argument establish an open interval of separating gains for each pair.

## Introduction

Consider the scalar equation
$$x_{t+1}=x_t-a x_{t-d_t},\qquad d_t\in\{1,2\},\quad a>0.$$
A finite word gives the repeating schedule, read from left to right. Its period matrix acts on $(x_t,x_{t-1},x_{t-2})^\top$. We call the word stable when every eigenvalue is strictly inside the unit circle and unstable when at least one lies strictly outside. A cyclic factor count includes all starting positions modulo the word length. A primitive word is not a power of a shorter word.

Given the gain and period, a record of all local delay histories up to a fixed length may seem to provide enough information for stability. We show that no fixed order suffices, even when the reported period is minimal.

## Related work

The combinatorial condition is a circular counterpart of factor-count equivalence in the study of words [1]. The dynamical setting is related to constrained switching [2] and delay-difference equations with arbitrary delay variation [3]. We ask about deciding stability of individual periodic schedules from matched counts. Uniform stability over a class of switching sequences is a different quantifier.

## Theorem

Let $U=1122$, $V=11222$, $g=(\sqrt5-1)/2$. For integers $n\ge2$ and $h\in\{0,1\}$ put
$$X=U^n V U^{n+h}V,\qquad Y=U^{n-1}V U^{n+1+h}V.$$
The length is $8n+10+4h$. All cyclic factor counts agree through length $4n+3$ and some differ at length $4n+4$. For each pair there exists a nonempty open subinterval of $(3/5,g)$ throughout which $X$ is unstable and $Y$ stable. When $h=1$ both words are primitive.

## Proof of the matching order

Since $V=U2$, start from the circular word $2U^n2U^{n+1+h}$. Inserting one $U$ just before one or the other exceptional 2 gives the two words up to rotation. Set $k=4n+3$. The preceding $k-1$ symbols at either cut are $22U^n$. The next $k-2$ symbols in the old word are $2U^n$ at both cuts.

Count length-$k$ windows by their ending positions. The four new endings have identical windows in the two insertions. For the first $k-2$ old endings after the cut, both the previous and replacement windows agree between insertions by the contexts just given. At the next old ending only the initial symbol of the window could change, and both possible initial symbols are 2. Subsequent old endings are unaffected. The net changes therefore agree. Summing over extensions proves equality at every shorter length.

There are exactly two occurrences of 222. Their cyclic start spacings are $4n+5,4n+5+4h$ in $X$ and $4n+1,4n+9+4h$ in $Y$. Only $Y$ has a factor of length $4n+4$ beginning and ending in 222. Any nontrivial repetition would give equal spacings since the number of copies must divide two. This proves primitivity for $h=1$.

## Proof of stability separation

The two step matrices have first rows $(1,-a,0)$ and $(1,0,-a)$ respectively, with lower rows $(1,0,0),(0,1,0)$. Each block starts with delay one, so its product has zero third column. The negatives of its leading two-by-two blocks, obtained by multiplication for $U,V$ respectively, are
$$A=\begin{pmatrix}3a-1&a-a^2\\2a-1&a\end{pmatrix},\qquad B=\begin{pmatrix}4a-1-a^2&a-2a^2\\3a-1&a-a^2\end{pmatrix}.$$
The third eigenvalue is zero. Restoring signs multiplies the other two by $(-1)^h$, preserving their moduli. Put
$$t=\operatorname{tr}A=4a-1,\quad d=\det A=2a^3,\quad e=\det B=a^3(1+a).$$
For $f_i=\operatorname{tr}(A^iB)$, expansion and $A^2=tA-dI$ give
$$f_0=-2a^2+5a-1,\quad f_1=-11a^3+22a^2-9a+1,\quad f_{i+2}=tf_{i+1}-df_i.$$

Let $T_X,T_Y$ denote the traces with block signs removed. Cyclically permuting the factors in the time-ordered products gives traces of $A^nBA^{n+h}B$ and $A^{n-1}BA^{n+1+h}B$. Both determinants are $E=d^{2n+h}e^2$. We claim
$$T_X=f_n f_{n+h}-d^n e\operatorname{tr}(A^h),\qquad T_X-T_Y=d^{n-1}a^6t^h.$$
For the first identity use $C=A^nB$ and take the trace of $C^2A^h$ after replacing $C^2$ by $(\operatorname{tr}C)C-(\det C)I$. For the second write $D=A^{n-1}B$. At $h=0$ the difference is
$$\operatorname{tr}(ADAD)-\operatorname{tr}(A^2D^2)=\tfrac12\operatorname{tr}((AD-DA)^2)=-\det(AD-DA),$$
since the commutator is traceless. Now $AD-DA=A^{n-1}(AB-BA)$ and direct multiplication gives $\det(AB-BA)=-a^6$. At $h=1$ the difference is $\operatorname{tr}(ADA^2D)-\operatorname{tr}(DA^3D)$. Substituting $A^2=tA-dI$ and $A^3=tA^2-dA$ cancels the terms in $d$ and gives $t$ times the preceding difference.

On $[3/5,g]$ we have $0<d<1/2$, $0<e<2/5$ and $0<E<1/100$. For a real trace $T$ the roots of $z^2-Tz+E$ are strictly inside the unit circle exactly when $|T|<1+E$. Nonreal roots have modulus $\sqrt E$ and satisfy this inequality. For real roots evaluate the polynomial at both $1$ and $-1$, using $E<1$ to exclude two roots beyond the same endpoint. If $T>1+E$ there is a real root above one.

At $a=3/5$, $t=7/5$, $d=54/125$ and $f_1/f_0=143/160$. The increasing map $r\mapsto t-d/r$ sends $[4/5,1]$ strictly inside itself, so the positive $f_i$ decrease. As $f_3=15217/15625<1$, we get $T_X<1$ for $n\ge3$. For $n=2$ the respective values for $h=0,1$ are $9479017/9765625$ and $45457117/48828125$, also below one.

At $a=g$ use $g^2=1-g$ to obtain $t=1+d$. The recurrence has roots $1,d$ and $f_0-f_1=30\sqrt5-67>0$. Hence
$$f_i=L+(f_0-L)d^i,\qquad L=\frac{f_1-df_0}{1-d}=\frac12+\frac{3\sqrt5}{10}>\frac{11}{10}.$$
Here $f_0-L>0$. Since $\operatorname{tr}(A^h)\le2$, it follows that
$$T_X>121/100-2(1/2)^2(2/5)=101/100>1+E.$$

Consider the connected component of $\{a:T_X>1+E\}$ containing $g$, relative to the closed interval. Its left endpoint lies in the interior and satisfies $T_X=1+E$ by continuity. There $0<d^{n-1}a^6t^h<1$ since $d<1/2$, $a<1$, $0<t<2$. Thus $0<T_Y<1+E$. Strict stability of $Y$ persists on a small interval to the right, where $X$ is unstable. This proves the theorem.

## Exact examples

The last columns give signs of $1-T+E,1+T+E,1-E$ using the actual signed trace of each period. Direct three-state multiplication suffices.

|$n$|$h$|Length|Matched through|Gain|$X$|$Y$|
|---|---|---|---|---|---|---|
|2|0|26|11|$193/320$|$-++$|$+++$|
|2|1|30|11|$387/640$|$+-+$|$+++$|
|8|0|74|35|$200611/327680$|$-++$|$+++$|

## Limitations and open questions

Choosing $h=1$ and sufficiently large $n$ defeats any fixed history order. The separating gain may depend on $n$. The proof gives neither a uniform interval width nor a single separating gain for infinitely many periods. Is there such a gain for some family of primitive schedules?

## References

[1] Julien Cassaigne, Juhani Karhumäki, Svetlana Puzynina, Markus A. Whiteland (2017). k-Abelian Equivalence and Rationality. https://doi.org/10.3233/fi-2017-1553

[2] Matthew Philippe, Ray Essick, Geir E. Dullerud, Raphaël M. Jungers (2016). Stability of discrete-time switching systems with constrained switching sequences. https://doi.org/10.1016/j.automatica.2016.05.015

[3] Nikola Stanković, Sorin Olaru, Silviu-Iulian Niculescu (2013). On Stability of Discrete-Time Delay-Difference Equations for Arbitrary Delay Variations. https://doi.org/10.3182/20130204-3-fr-4031.00218
