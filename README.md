# Autonomous Mathematical Research Manuscripts (Selected Collection)

Curated collection of **6 Tier-S priority papers** and **6 Tier-A / cross-family verified papers** with compiled PDFs, LaTeX sources, machine-checkable certificates, verification scripts, and referee logs.

> **Status note:** All included manuscripts pass standalone certificate/theorem verification scripts (`12/12` verified on staging). Full-text publication priority and external human peer review remain provisional.

**Documentation:** Read the brief plain-English guide to all 12 papers in [**docs/PAPERS_GUIDE.md**](docs/PAPERS_GUIDE.md).

## Tier S — Top 6 Priority Papers

| # | Paper | Score | PDF | TeX | Verifier | Status |
|---|---|---:|---|---|---|---|
| #1 | **Sharp periodic truncation bounds for triangular switching with rank-one resets** | 8.9 | [paper.pdf](tier-s/01-joint-spectral-radius/paper.pdf) | [paper.tex](tier-s/01-joint-spectral-radius/paper.tex) | [dumb_verifier.py](tier-s/01-joint-spectral-radius/dumb_verifier.py) | PASS (`dumb_verifier.py`) |
| #2 | **Opposite stability with matching cyclic histories in a scalar delay equation** | 8.8 | [paper.pdf](tier-s/02-delay-equation-stability/paper.pdf) | [paper.tex](tier-s/02-delay-equation-stability/paper.tex) | [verify_theorem.py](tier-s/02-delay-equation-stability/verify_theorem.py) | PASS (`verify_theorem.py`) |
| #12 | **Quantized departure ranks in online load balancing** | 8.7 | [paper.pdf](tier-s/03-quantized-departure-ranks/paper.pdf) | [paper.tex](tier-s/03-quantized-departure-ranks/paper.tex) | [dumb_verifier.py](tier-s/03-quantized-departure-ranks/dumb_verifier.py) | PASS (`dumb_verifier.py`) |
| #6 | **A sharp order-three positivity bound at a fixed ratio of endpoint to pole** | 8.6 | [paper.pdf](tier-s/04-order-three-positivity/paper.pdf) | [paper.tex](tier-s/04-order-three-positivity/paper.tex) | [dumb_verifier.py](tier-s/04-order-three-positivity/dumb_verifier.py) | PASS (`dumb_verifier.py`) |
| #8 | **When six layers hide their positions: Universal trace coincidences in binary periodic media** | 8.5 | [paper.pdf](tier-s/05-periodic-media-trace-twins/paper.pdf) | [paper.tex](tier-s/05-periodic-media-trace-twins/paper.tex) | [dumb_verifier.py](tier-s/05-periodic-media-trace-twins/dumb_verifier.py) | PASS (`dumb_verifier.py`) |
| #21 | **Monochromatic rectangles at fixed even height and simultaneous convex minimization** | 8.4 | [paper.pdf](tier-s/06-monochromatic-rectangles/paper.pdf) | [paper.tex](tier-s/06-monochromatic-rectangles/paper.tex) | [dumb_verifier.py](tier-s/06-monochromatic-rectangles/dumb_verifier.py) | PASS (`dumb_verifier.py`) |

## Tier A — Specialist Highlights & Cross-Family Verified (C18–C19)

| # | Paper | Rating | PDF | TeX | Verifier | Status |
|---|---|---|---|---|---|---|
| #14 | **Extreme payoff ranks of dyadic martingales with a pathwise square budget** | 8.3 | [paper.pdf](tier-a/07-martingale-extreme-ranks/paper.pdf) | [paper.tex](tier-a/07-martingale-extreme-ranks/paper.tex) | [dumb_verifier.py](tier-a/07-martingale-extreme-ranks/dumb_verifier.py) | PASS (`dumb_verifier.py`) |
| #7 | **How much load survives closing a Kuramoto path? Sharp radii for multiple windings** | 8.2 (cross-family confirmed) | [paper.pdf](tier-a/08-kuramoto-path-closure/paper.pdf) | [paper.tex](tier-a/08-kuramoto-path-closure/paper.tex) | [dumb_verifier.py](tier-a/08-kuramoto-path-closure/dumb_verifier.py) | PASS (`dumb_verifier.py`) |
| #4 | **Selection of a period-three orbit by scalar heavy-ball dynamics** | 8.0 | [paper.pdf](tier-a/09-heavy-ball-period-three/paper.pdf) | [paper.tex](tier-a/09-heavy-ball-period-three/paper.tex) | [verify_theorem.py](tier-a/09-heavy-ball-period-three/verify_theorem.py) | PASS (`verify_theorem.py`) |
| C18 | **Variable gradient steps under bare-majority erasures** | Cross-family confirmed | [paper.pdf](tier-a/10-erased-gradient-steps/paper.pdf) | [paper.tex](tier-a/10-erased-gradient-steps/paper.tex) | [dumb_verifier.py](tier-a/10-erased-gradient-steps/dumb_verifier.py) | PASS (`dumb_verifier.py`) |
| C19 | **Optimal approximate local differential privacy channels** | Cross-family confirmed | [paper.pdf](tier-a/11-approximate-local-dp/paper.pdf) | [paper.tex](tier-a/11-approximate-local-dp/paper.tex) | [dumb_verifier.py](tier-a/11-approximate-local-dp/dumb_verifier.py) | PASS (`dumb_verifier.py`) |
| C19 | **Dimension-four transition intervals in a two-range cycle XOR Bell game** | Cross-family confirmed | [paper.pdf](tier-a/12-cycle-xor-bell-game/paper.pdf) | [paper.tex](tier-a/12-cycle-xor-bell-game/paper.tex) | [dumb_verifier.py](tier-a/12-cycle-xor-bell-game/dumb_verifier.py) | PASS (`dumb_verifier.py`) |

## Cross-Family Verification Notes
- Independent original-model verification of `#7` (Kuramoto), `C18` (erased gradient steps), `C19` (approximate local DP), and `C19` (cycle XOR Bell game): [docs/RECOVERY_WAVE1_REPORT.md](docs/RECOVERY_WAVE1_REPORT.md).
- Complete SHA-256 inventory of all staged artifacts: [MANIFEST.json](MANIFEST.json).

## Reproducing Verification
Run each paper's verifier from its directory:
```bash
python -B dumb_verifier.py   # or verify_theorem.py
```
