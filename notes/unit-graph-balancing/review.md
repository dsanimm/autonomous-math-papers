# Outside check and corrections

This summarizes the earlier cross-family proof and priority audit by Claude Opus 5.5. The reviewer judged the mathematics sound with qualifications. The figures and scripts in this edition illustrate the reviewed claims.

The linear program expresses the same induction used in the proof. The abstract and certificate discussion now distinguish the finite inequalities from the graph reduction and attainability argument. The reviewer checked orientations of small graphs and used separate integer programs around the transition, including infeasibility at 13 machines and feasibility at 14 with girth at least three.

The growth rate for restricted assignment and the factorial-tree argument are classical. The revised discussion also credits semi-matching and local load-balancing work. The question here is the exact finite threshold for simple unit-job graphs under a girth restriction. No broader algorithmic or priority claim is made.

**Scope of the portable checks.** The script checks 2,052 integer primal and dual witnesses for the derived linear programs. It constructs the three example graphs, checks their equilibrium loads and assigns every job with peak load one. The independent referee’s wider tests are historical evidence. The included script does not rerun that entire audit. A finite check cannot establish the general theorem.

[Return to the note](README.md)
