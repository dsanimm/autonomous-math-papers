# Relaxation, written 2026-12-22 before any new computation

**Least realistic assumption behind R_3=3.44, R_4=1.544, R_5=1.200.** Li-Liao Definition 1 charges an error in a stored value v^i
by its difference quotient, tau*|error|/tau_i. On a grid whose step has grown by a factor G the permitted amplification is about G
(arXiv 2402.06129, Remark 1, reports tau/tau_1 up to 1e6 in their own tests). Rounding and nonlinear-solver errors enter v^n directly
at every step, so the limits R_k do not protect against them.

**Relaxation.** Errors may enter any stored value directly and must be amplified by at most a constant independent of the grid. This is
classical zero-stability (Grigorieff 1983, inequality (13); equivalently (7_1),(7_2) of Calvo-Grande-Grigorieff 1990). Ratios still range over (0,R].

**What will be computed.**
1. The headline again: the largest R for which all grids with ratios in (0,R] are classically zero-stable. Known before computing: it cannot
   exceed Grigorieff's 1983 constant-ratio values S_3=1.618, S_4=1.280, S_5=1.127. The open part is sufficiency for k=4,5 (best proved
   bounds I have found: 1.101 and 1.01). Test: run the same interval checker on the unscaled matrices A*, using the previous author's
   unverified candidates search/fe_4d.pkl, fe_5d.pkl (and fe_3d.pkl as a known-answer control: Butcher-Heard give 1.618).
   Success = every box and the corner proved at S_k. Anything else = report "not proved" and keep the 1990 bounds.
2. Practical size: solve y'=0 on a geometric grid whose step grows by G=1e2 and G=1e6 in total, put a unit error in one stored value
   (all positions tried), record the largest resulting error. Ratios: 0.98 R_k (allowed by the original claim) and 0.98 S_k.
No threshold or ratio in this list will be changed after seeing results.
