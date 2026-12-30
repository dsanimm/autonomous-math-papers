# Outside check and corrections

A cross-family AI reviewer (Gemini Neon) checked the proofs and independently reconstructed finite examples and SAT tests. No human review has occurred.

* The original suggestion that completion itself increases dimension was false. Baker’s theorem excludes it. The construction changes dimension through amalgamation, before completion.
* The reviewer checked the 2d cap when all shared points are maximal in both pieces, the lower bound by counting singleton targets, the coordinate embeddings and the rigidity proof. The latter rests on the two rankings listing the sources in reverse orders, so each shared point sees an interval of sources.
* At d = 2 the independent search found 3 and 12 extremal patterns at k = 3 and 4 respectively. The k!/2 count labels the source–target pairs and leaves the shared points unlabeled. The included script reruns those two small cases. Finite enumeration does not prove the general theorem.
* No unrestricted lower bound follows when shared points can serve several targets. The priority search was incomplete, including throttled literature queries and possible unindexed exercises or older notes. Section 1 and the common-maximal case provide background. The particular single-target bound and rigidity are the focus of the note.

[Return to the note](README.md)
