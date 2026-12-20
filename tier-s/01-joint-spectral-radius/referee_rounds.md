# Independent referee record

Three separate read-only T3 delegates ran sequentially with Codex gpt-6.3-astra at high reasoning effort. The executed model was checked in each run. No referee received another verdict or transcript. They could see the shared checkout and the manuscript as it stood at their round. These are independent model sessions, not human reviews or independent model families. No LLM CLI was used.

## 1. Novelty and prior art

[Blind novelty and priority referee](t3-thread://v2/bb164938-acb8-45e3-9050-dde496e288ca/thread:delegated-task:command%3Amcp%3Ae63dcc7e-6093-4400-810f-ea5a835b15a6%3Adelegate-task%3A0f2188e1-2d15-442a-88e4-9484aca7a0dd)

The referee reviewed the proposed theorem, proof outline and search records. Major revision on priority. Morris already implies qualitative finiteness in this class. The initial broad queries missed his 2011 paper on rank-one matrices. The referee also identified the risk of attributing single-background formulas or cycle means to this work.

I retrieved the Morris record directly from DataCite, checked its abstract and rewrote the background discussion to credit these results. Section 1 distinguishes arbitrary switching within a gap from powers of one matrix. Section 6 distinguishes checking a fixed numerical claim from computing a periodic bound for a given alphabet. No claim to first discovery remains.

## 2. Proof and edge cases

[Blind proof and edge-case referee](t3-thread://v2/bb164938-acb8-45e3-9050-dde496e288ca/thread:delegated-task:command%3Amcp%3Ae63dcc7e-6093-4400-810f-ea5a835b15a6%3Adelegate-task%3Aab4d34b2-84a7-4304-a070-e064586b9cd7)

The referee accepted the envelope and finite separation and found one real defect in the additional waiting-time theorem. At zero background diagonal the draft predicted rh. For h = r = 1 the two off-diagonal matrix units need two steps. I changed the abstract and Theorem 4 to take the maximum with r(h+1), included the counterexample and checked the two endpoint branches separately. The referee independently matched all 15 rational cases. I also made the one-reset comparison explicit in the checker.

## 3. Acceptance and clarity

[Blind final acceptance referee](t3-thread://v2/bb164938-acb8-45e3-9050-dde496e288ca/thread:delegated-task:command%3Amcp%3Ae63dcc7e-6093-4400-810f-ea5a835b15a6%3Adelegate-task%3Aea4ba454-b290-4f43-aed6-0a626136e961)

Accept with one notation clarification. The referee confirmed the zero endpoint and ties and reported independent checks of 53,926 allocations, all 15 certificate rows and 250 waiting-time cases. These counts are referee-reported checks. The reproducible local search and timing are separately documented in REPORT.md.

The draft used q at the minimum horizon, while defining it only above that horizon. Section 2 now defines q for every positive length and the multiplier only above the minimum horizon. Rebuilt and checked the PDF. No known open proof defect. The literature screen cannot resolve priority.
