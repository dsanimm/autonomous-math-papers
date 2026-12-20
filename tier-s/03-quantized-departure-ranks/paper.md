# Quantized departure ranks in online load balancing

## Abstract

An online scheduler assigns a divisible unit to the surviving machines just before each deletion. It knows an interval containing each machine's deletion rank. How should one choose the interval boundaries? We derive an exact scalar recursion for the minimax makespan, including randomized policies against oblivious permutations, and optimize the boundaries by dynamic programming. For a constant $K(c)>0$ and fixed machine capacity $c>1$, the largest instance served by $k$ intervals is $K(c)e^{(c-1)k}+O_c(e^{(c-1)k/2})$. We give convergent recursions for this constant. Equal intervals serve only linearly many machines. The distinction comes from the amount of earlier work that a suffix of the instance can absorb.

## 1. The information available before play

There are $n\ge 1$ named machines. In each of $n$ rounds the scheduler irrevocably splits a unit job among all machines still present. A permutation fixed before play specifies which machine disappears immediately after the assignment. The scheduler observes each deletion. The objective is maximum cumulative load, including deleted machines. An offline scheduler attains one by assigning each job to the next departure. Thus capacity and strict competitive ratio coincide.

Before the permutation is chosen, the designer fixes a composition $B=(b_1,\ldots,b_k)$ of $n$. Before play the scheduler receives the sets of names occupying these successive blocks of ranks, with no order inside each set. The adversary can choose any permutation. Write $C(B)$ for the least worst-case expected maximum load, allowing private randomness, and $C_{n,k}$ for its minimum over designs with $1\le k\le n$ blocks. Refinement can only help. The budget counts rank intervals. It does not count bits in an arbitrary advice string. Even the number of possible messages at fixed sizes, $n!/\prod_i b_i!$, depends on the design.

A machine deleted in round $d$ is eligible for exactly $d$ jobs. Hence a block label is a quantized offline degree on a triangular bipartite graph. This connects the model to matching with degree information [1], where Aamand, Chen and Indyk study expected degrees in a stochastic model. Here the intervals are truthful and the order inside them is adversarial. The objective requires service of every job. A suggested matching in each round [2] conveys different information. Prediction-assisted restricted assignment [3] and divisible allocation with per-agent parameters [4] address broader prediction models. Other adjacent problems include fractional hierarchical scheduling [5] and online restricted assignment for unit jobs [6]. Our question concerns the exact price of the specified degree intervals and the choice of their endpoints. We make no priority claim for nested eligibility, degree information or fractional assignment.

For an illustration, take $n=24$ and $k=4$. The equal design needs $H_6=49/20$, where $H_b=\sum_{m=1}^b1/m$ and $H_0=0$. The design $(17,4,2,1)$ achieves the optimum $98638663/61261200$, about $1.6101$. The final singleton can absorb work from earlier blocks. The large first block can therefore avoid assigning its most expensive jobs to its last survivors.

## 2. An exact finite threshold

**Lemma 1 (load program).** Index a job by $(i,m)$ if it arrives with $m$ survivors in the current block $i$, where $m=b_i,\ldots,1$. Let $a_{imj}$ be the fraction sent to block $j\ge i$, with each row nonnegative and summing to one. Put $d_{im,i}=m$ and $d_{im,j}=b_j$ for $j>i$. Then
$$
 C(B)=\min_a\max_j \sum_{i\le j}\sum_{m=1}^{b_i} \frac{a_{imj}}{d_{im,j}}
 =\max_{y\ge0,\ \sum y_j=1}\sum_{i,m}\min_{j\ge i}\frac{y_j}{d_{im,j}} .
$$

**Proof.** Freeze the announced sets. Average a policy's allocations at each observed deletion history over its private tape, simulating its past decisions on that tape. On each fixed sequence the maximum of the mean loads is at most the mean maximum. Average again over relabelings inside the sets, undoing the relabeling on outputs. This preserves feasibility and cannot increase the worst-case cost. Histories at the same round form a single orbit, and the stabilizer acts transitively within each surviving set. Thus the averaged policy uses fixed row totals and splits each uniformly. The last survivor of each block realizes the displayed sum, and no earlier departure there gets more. Conversely any such rows implement a policy on every announcement. The second equality is finite linear programming duality, pricing the load constraints by $y$ and minimizing each row separately. $\square$

For $c\ge1$, define
$$
 F_b(x)=b\min_{1\le t\le b}\{c-H_b+H_t-1+x/t\},\qquad x\ge0.
$$
The dependence on $c$ is implicit. A minimizing integer is $t=\min(b,1+\lfloor x\rfloor)$, since the difference of consecutive terms inside the braces is $(t-x)/(t(t+1))$.

**Theorem 2 (exact design).** Starting at $x_{k+1}=0$, set $x_i=F_{b_i}(x_{i+1})$ backwards, stopping on a negative output. Then $C(B)\le c$ exactly when all outputs are nonnegative. Moreover $C(B)<c$ exactly when all are positive. To test $C_{n,k}\le c$, initialize $D_0(0)=0$ with other states absent and compute
$$
 D_\ell(s)=\max_{1\le b\le s} F_b(D_{\ell-1}(s-b)),
$$
omitting absent inputs and discarding negative outputs. The test succeeds if $D_k(n)$ exists. Discarding zero outputs as well tests strict inequality. Each test takes $O(kn^2)$ arithmetic operations with harmonic numbers precomputed.

**Proof.** Interpret $x$ as the maximum total extra work that a feasible suffix can accept before its own jobs. All its machines are then present. In Lemma 1 such work may be split arbitrarily among its blocks and uniformly inside each. All quantities between zero and the maximum are feasible by scaling the extra work alone.

Prepend a block of size $b$. Extra work placed on this block costs $1/b$ per unit in its load constraint. Its own jobs cost $1/m$ each if kept. A unit sent into the suffix instead saves most at the smallest $m$. More precisely, for any fixed incoming volume, exchanging an exported earlier unit of lower cost with a retained later unit of higher cost weakly reduces load. Export up to $x$ units, first from jobs in order $m=1,2,\ldots,b$, then from incoming work. Exports are interchangeable to the suffix because they all precede its first job.

If $x<b$, this leaves own load $H_b-H_t+1-x/t$, including a possible fractional job. Remaining capacity multiplied by $b$ gives $F_b(x)$. A negative answer means even zero incoming work fails. If $x\ge b$, all own jobs can be exported and the total incoming allowance is $bc+x-b=F_b(x)$. This proves the invariant and constructs an allocation by tracking the exported fractions. The empty suffix accepts zero. Strict positivity persists under a sufficiently small decrease of $c$ by continuity (at $c=1$ the last output cannot be positive). Conversely increasing capacity strictly increases every feasible output by monotonicity in $x$ and strict increase in $c$. For fixed suffix length and total size only its greatest feasible allowance is needed, again by monotonicity. This proves both tests. $\square$

The theorem gives an exact rational construction for every $n,k$. For a fixed composition expand the minima as affine branches, one choice of $t$ per block in each suffix. Every branch has positive slope in $c$. The largest zero of these finitely many lines, bounded below by one, is $C(B)$. One need only generate violated lines. Start at one, extend the minimum of the affine expressions to negative inputs during this calculation, and raise $c$ to the largest root among the currently negative active lines. Each increase removes at least one violation permanently and never passes the optimum. Minimizing over compositions is finite. Alternatively the design test can guide a search among rational breakpoints. The operation count above concerns a single capacity test.

## 3. How many machines can a fixed capacity serve?

Let $N_k(c)$ be the largest feasible size with at most $k$ blocks. All smaller positive sizes are feasible. Drop leading blocks and shorten the first remaining one as needed. Indeed for $b>x$ the retained own load is the integral of $1/\lceil u\rceil$ from $x$ to $b$, and for $b\le x$ it vanishes. Shortening preserves feasibility at the front. For equal sizes the last block forces $H_b\le c$, which also suffices by treating blocks separately. The largest size for $k$ equal blocks is therefore $k\max\{b:H_b\le c\}$.

**Theorem 3 (sharp growth law).** Fix $c>1$ and put $a=e^{c-1}$. Define
$$
 R_0=0,\qquad R_{j+1}=\max_{b\ge1,\ b\ {\rm integer}}F_b(R_j),
 \qquad V_1=e^c,\qquad V_{j+1}=a V_j e^{1/V_j}.
$$
Both $A=\lim_{j\to\infty}R_j/a^j$ and $L=\lim_{j\to\infty}V_j/a^j$ exist and lie strictly between zero and infinity. Then
$$
 N_k(c)= A L a^k + O_c(a^{k/2}).
$$
In particular the least block budget for $n$ machines is $(\log n)/(c-1)+O_c(1)$. At $c=1$ it is exactly $n$, by backward induction from $F_b(0)=b(1-H_b)$.

**Proof.** We compare one step with a continuous problem. For real $z>0$ put
$$
 f(x,z)=\begin{cases}
 x+(c-1)z & z\le x,\\
 z(c-\log(z/x)) & z>x>0.
 \end{cases}
$$
Use $f(0,z)=-\infty$. For positive integer $b$,
$$
 f(x,b)\le F_b(x)\le f(x+1,b).
$$
For $b>x$ integrate $1/(u+1)\le 1/\lceil u\rceil\le 1/u$ from $x$ to $b$. This gives the lower estimate and the upper estimate when $b>x+1$. In the intervening case use $F_b(x)\le bc\le x+1+(c-1)b$. For $b\le x$ the left inequality is equality. In particular feasible choices have $b\le e^c(x+1)$, so each discrete maximum is finite.

The largest continuous output for $x>0$ is $ax$ at $z=ax$. For $x\ge1$ rounding this optimizer down costs at most $c-1$ in output, since the derivative up to the maximum lies in $[0,c-1]$. Smaller $x$ can use size one, which always gives $F_1(x)=x+c-1$. Thus $R_j$ is the largest feasible allowance after $j$ steps, tends to infinity, and satisfies $R_{j+1}=aR_j+O_c(1)$. Summing the normalized errors gives $R_j=Aa^j+O_c(1)$. Unboundedness forces $A>0$.

The continuous maximum total size in $j$ steps from $x>0$, with nonnegative outputs, is $V_jx$. In the last step one can spend up to $e^cx$. With continuation coefficient $V=V_{j-1}>1$, maximize $z+Vf(x,z)$. It increases up to $z=x\exp(c-1+1/V)$ and decreases thereafter. The optimizer is feasible, with value $Vz$, giving the stated recursion. Zero state may be treated as termination with zero reward. Since $V_j\ge e^ca^{j-1}$, the product of the factors $e^{1/V_j}$ converges, with logarithmic tail $O_c(a^{-j})$. Consequently $V_j=La^j+O_c(1)$.

To control the integer error uniformly, let $W_j(x)$ be the maximum total size of $j$ further discrete steps from allowance $x\ge0$. We claim
$$
 |W_j(x)-V_jx|\le E_j,\qquad E_j=O_c(a^j).
$$
For one step the upper bound follows from $b\le e^c(x+1)$, and rounding $e^cx$ down works for the lower bound whenever it gives at least one. Otherwise use size one. For the induction upper bound use the previous error and compare $b+VF_b(x)$ to $b+Vf(x+1,b)$, obtaining error at most $E_{j-1}+V_j$. For the lower bound at $x\ge1$, round the continuous optimizer down. It remains feasible by the lower comparison and loses at most $1+V(c-1)$ in the continuous objective by its derivative bound up to the optimizer. Apply the induction lower bound at the resulting discrete state. At $x<1$ the entire continuous value is bounded by $V_j$. These estimates allow $E_j=E_{j-1}+O_c(V_j)$ and prove the claim.

Finally take $p=\lfloor k/2\rfloor$ backward steps and leave $q=k-p$. The total size collected in those first steps is $O_c(a^p)$, by summing $e^c(R_i+1)$ for $0\le i<p$. Their ending allowance is at most $R_p$ and can attain it. Since $W_q$ is nondecreasing, the optimum is between $W_q(R_p)$ and $W_q(R_p)+O_c(a^p)$. Here exactly $k$ steps suffice to maximize size because one may always prepend singletons. Substituting the estimates gives $V_qR_p+O_c(a^q+a^p)$, as required. $\square$

## 4. Finite witnesses and scope

The last missing boundary illustrates the sensitivity to placement. For $n\ge2$ and $k=n-1$, every design has one pair and otherwise singletons. Put $c=1+\epsilon$. With $r$ singletons after the pair, its input is $r\epsilon$. While that input is below one, its output is $2(r+1)\epsilon-1$. Thus the exact minimum is
$$
 C_{n,n-1}=1+\frac{1}{2(n-1)}.
$$
Indeed at or below this candidate every possible input to the pair is below one. At equality only the initial pair has nonnegative output. With the pair last the threshold would instead be $3/2$, regardless of $n$.

For a larger example, take $(17,4,2,1)$ at the capacity stated in Section 1. Reading backwards, the successive allowances are
$$
 \frac{37377463}{61261200},\qquad \frac{22062163}{15315300},\qquad
 \frac{5085121}{1701700},\qquad 0 .
$$
In particular the first block exports the jobs with one and two survivors and $1681721/1701700$ of the job with three survivors. The second block receives these fractions uniformly before any of its machines leave. It pays for this by exporting its last job and part of its penultimate job to the third block. The third block in turn exports part of its last job to the singleton.

The dual weights in Lemma 1 are $(3,4,4,4)/15$. For the first block the cheaper of $1/(5m)$ and $1/15$ determines each contribution. The subsequent block minima use the same rule with their respective weights and survivor counts. The accompanying certificate gives the fractional rows and prices for three designs at $n=24$, with $k=3,4,8$. It checks equality of the primal and dual values for the stated designs and excludes strict improvement over all compositions using the same recurrence as the constructor in a separate implementation of Theorem 2. For $k=3$ the rows use $(19,4,1)$ at capacity $1588929677/853572720$. For $k=8$ they use $(10,4,3,2,2,1,1,1)$ at $70241/56280$. These values are obtainable using only the recursions above.

The capacity law holds for fixed $c>1$. Its error estimate is not uniform as $c$ approaches one. It leaves open the best use of a fixed number of arbitrary advice bits, as well as the effect of erroneous interval labels.

## References

[1] A. Aamand, J. Y. Chen and P. Indyk. (Optimal) Online Bipartite Matching with Degree Information. 2021. DOI 10.48550/arxiv.2110.11439

[2] D. Choo, B. Jin and Y. Shin. Learning-Augmented Online Bipartite Fractional Matching. 2025. DOI 10.48550/arxiv.2505.19252

[3] T. Lavastida, B. Moseley, R. Ravi and C. Xu. Learnable and Instance-Robust Predictions for Online Matching, Flows and Load Balancing. 2021. DOI 10.4230/lipics.esa.2021.59

[4] I. R. Cohen and D. Panigrahi. A General Framework for Learning-Augmented Online Allocation. 2023. DOI 10.4230/lipics.icalp.2023.43

[5] Liu and Zhan. Online fractional hierarchical scheduling on uniformly related machines. 2020. DOI 10.1016/j.cor.2019.104778

[6] Liu, Liu and Wong. Greedy is Optimal for Online Restricted Assignment and Smart Grid Scheduling for Unit Size Jobs. 2021. DOI 10.1007/s00224-021-10037-w
