# Outside check and corrections

Separate cross-family AI reviews (Gemini Neon) examined the general algorithm and the repaired planar argument. This is a summary of those earlier checks. The proofs use established matching, separator and Pfaffian techniques. Priority for this particular application is provisional.

* **General graphs.** The reviewer compared 700 vertex queries on 33 cubic graphs against fresh maximum matchings, including cases of deficiency 0, 2, 4 and 6. The review confirmed the exposure count and repair caps. The quadratic RAM bound needs the Gabow–Tarjan search primitive. A prototype with full-array relabeling does not show that complexity.
* **Planar graphs.** The reviewer compared 378 decisions on 11 graphs and 58 residual counts on six graphs against independent matching and counting oracles. The repaired proof uses the Gram matrix and distance-three queries. The field-size condition, separator cost and arithmetic model matter. A fixed prime has no asymptotic vanishing-error guarantee.
* **Correction to the reviewed text.** Girth five alone does not force distance three. The Petersen graph has diameter two. The proposition now uses the dodecahedron, with the numbering from the included script. The earlier review observed 22 missing accesses with the distance-two shortcut. The included ordering gives 24. Fill and ordering affect that number. The test asks whether any required entry is missing. It does not rule out other algorithms.
* **Timing counterexample.** At 1,000 vertices the historical sparse prototype took about 10.2 times as long as warm-start blossom repair. Its asymptotic arithmetic bound provides no measured speed advantage over that baseline here. Historical experiments in Section 5 are separate from the portable test cases.

The two reviews predate the editorial restriction of the girth statement. No human review or new independent confirmation is claimed.

[Return to the note](README.md)
