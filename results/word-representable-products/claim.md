**Question.** A graph is word-representable if some word over its vertices has two letters alternating exactly when adjacent. In the tensor product G×H, (g,h) and (g',h') are adjacent when gg' and hh' both are. Can G×H be word-representable when neither G nor H is? (Alshammari, arXiv:2609.20881, Problem 5.4, from Kitaev and Lozin's 2015 book.)

**Answer: yes, with or without triangles.** H is a known graph with 22 vertices and 42 edges.

| G | Product |
|---|---|
| 9 vertices, 18 edges, has triangles | 198 vertices, 1512 edges |
| 14 vertices, 28 edges, no triangle | 308 vertices, 2352 edges |

Either G works with every H having no odd cycle shorter than 7.

**Already known.** For triangle-free graphs, word-representable means "cover graph", the graph of a Hasse diagram (Limouzy). H is not one (Lih, Lin, Tong 2008). Lai, Lih, Lin and Tong (arXiv:1202.5720) studied the same product for cover graphs in 2012. If a triangle is allowed as a factor, their Theorem 6 gives an example. Lifting orientations from G to G×H is routine.

**Claimed.** The two graphs G. The second shows that two triangle-free non-cover graphs can have a cover-graph product. The 2012 paper asks when this happens in general; that stays open.

**Evidence.** `verify.py` rules out both G and H exhaustively, and tests an explicit word for each product on every vertex pair; separate code agreed.

**Limits.** By computer search, 9 and 14 are the smallest G for this method, not necessarily overall. The method fails when H's shortest odd cycle has length 5. The 2015 book was not opened.
