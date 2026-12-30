# Outside check and corrections

This summarizes two rounds of cross-family AI review by Claude Opus 5.6. No human referee has reviewed this result. A separate source comparison left priority open.

### Where the evidence changed

The first review covered all orders at h ≥ 2, plus orders 2 through 32 down to 1.99. It checked endpoint signs, projection, affine dependence on inverse order squared and the return from the reference series. Those limits still describe the original receipt. The reviewer reproduced it and compared literal and recursive path sums at orders 2, 3, 4 and 7 at four depths. A separate numerical wave experiment left a narrow band unresolved and supplies no part of the proof.

The follow-up review covered the second calculation and [lower strip](depth.md). The reviewer reconstructed signed paths for six orders at four depths, sampled boxes and recovered both negative witnesses by an unpreconditioned midpoint recurrence. The reviewer did not repeat the entire sweep. The rigorous lower bound uses an absolute tail charge and transfer of the residual sign to the actual coefficient. Both implementations depend on Arb and shared identities. The extension uses the second implementation.

A trial endpoint of 1.98537950 failed the reference maximum test. The wider local enclosure in the supplement concerns a different function. An earlier proposed spacing law for the zeros assumed an unproved phase offset. Seven numerical predictions at orders 30 and 40 were close, with partial prior exposure to signs near the largest zeros. Neither the spacing law nor an exact count of p − 2 zeros follows from those scans.

### Amplitude and precision

A separate reviewer derived the fourth-band centered coefficients from the wave and spectral equations before seeing the sixth-order calculation. The shifts were −15/4 and −49/8. The sixth-degree term 5/32 and finite-depth slope −25/8 give 20 for the limiting squared-amplitude ratio. The reviewer also examined the weighted inverse, analytic center and two-root count. A zero at the center alone would leave the possibility of a displaced unstable interval.

At order 60 and depth 11.5 a 200-decimal-digit evaluation lost precision through cancellation. The scaled value stabilized near 397.32235782320 at 260 and 340 digits. The 960- and 1440-bit ball evaluations overlapped. No sign change resulted. These spot checks supplement the bounds.

The finite-prefix rate is restricted to [2, 11.5]. The proof gives neither an all-order amplitude interval at a fixed depth nor a general stability result at a vanishing leading coefficient.

[Return to the note](README.md)
