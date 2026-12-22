[← All results](../../README.md#all-results) · Algorithms and combinatorics

# Word-representable graph products

**Two graphs that cannot be described by a word can have a product that can.**

| Impact score | Outside check | Checking script |
|---|---|---|
| **4.0 / 10** (GPT-6.3 Astra 4, Gemini Neon 4) | GPT-6.2 Sol: the main result holds | Passes with the files in this folder |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><img src="figure-light.svg" alt="Two graphs that answer an open question. Neither graph can be described by a word, yet its product with a known 22-vertex graph can"></picture>

## The question

A graph is word-representable if some word over its vertices has two letters alternating exactly when they are joined. Can the tensor product of two graphs have this property when neither graph does?

## The result

Yes. There are two explicit examples, with 9 and 14 vertices as the first factor. The second has no triangles.

## Why it matters

It answers Problem 5.4 of arXiv 2609.20881, taken from a 2015 book by Kitaev and Lozin.

## Evidence

The checker rules out both factors exhaustively and tests an explicit word for each product on every pair of vertices.

## Limits

For graphs without triangles the question is an older one about "cover graphs", studied by Lai, Lih, Lin and Tong in 2012, and one of their theorems already gives an example if a triangle is allowed as a factor. New are the two explicit graphs. The method is limited to certain partner graphs, and the interest is mainly within this subfield. The 2015 book was not opened.

## Files

| File | What it is |
|---|---|
| [claim.md](claim.md) | The exact statement, with all conditions and the closest earlier work |
| [verify.py](verify.py) | The checking script |
| [outside_check.md](outside_check.md) | Report of the outside check |
| [certificate.json](certificate.json) | Helper scripts and stored numbers used by the check |

The proof is a finite check, carried out by `verify.py` from `certificate.json`.

To run the check: `python verify.py` in this folder. It passed on 22 December 2026 on exactly these files.

> No human expert has reviewed this result yet. [How it was checked](../../docs/HOW_IT_WAS_CHECKED.md)

---

← [Bin covering in random order](../bin-covering-random-order/README.md) · [Designs that imitate simple random sampling](../designs-imitating-random-sampling/README.md) →
