// rustc -O -C overflow-checks=yes search.rs
// Enumerate every k-subset of 1..N, split by four low bits.
use std::thread;
fn solve(mask: u32, n: u32, u: u64, v: u64, den: u64) -> u64 {
    // Eliminate tridiagonal hitting equations in first differences.
    // Keep the common denominator v^k throughout.
    let mut h = den;
    let mut sum = h;
    for i in 0..n - 1 {
        if mask >> i & 1 == 1 {
            assert_eq!((den + h) % v, 0);
            h = den + (den + h) / v * u;
        } else {
            h += 2 * den;
        }
        sum += h;
    }
    sum
}
fn main() {
    for (m, d, b, a, minus) in [
        (8u32, 2u32, 2u32, 1u32, false),
        (12, 1, 2, 1, false),
        (6, 2, 4, 2, true),
        (10, 1, 3, 1, false),
        (5, 2, 3, 1, false),
        (3, 2, 3, 1, false),
    ] {
        let k = m * d;
        let base = 2 * b + (k - 1) * a;
        let s = m + 1;
        let n = if minus { base - s } else { base + s };
        let u = (b - a) as u64;
        let v = b as u64;
        let den = v.pow(k);
        let mut pos = 0;
        let mut candidate = 0;
        for i in 0..k {
            pos += if i == 0 { b } else { a };
            if i % d == 0 {
                if minus {
                    pos -= 1
                } else {
                    pos += 1
                }
            }
            candidate |= 1 << (pos - 1);
        }
        let c = (2 * b - a) as u64;
        let mut predicted = (c * (2 * n - base) as u64 + s as u64) * den;
        for j in 1..=m {
            predicted += 2 * (s - j) as u64 * u.pow(j * d) * v.pow(k - j * d);
        }
        assert_eq!(predicted, solve(candidate, n, u, v, den));
        let threshold = (0..m - 1)
            .map(|j| u.pow(1 + j * d) * v.pow(k - 1 - j * d))
            .sum::<u64>()
            < den;
        let workers: Vec<_> = (0..16)
            .map(|id| {
                thread::spawn(move || {
                    let (mut count, mut best, mut ties, mut witness) = (0u64, u64::MAX, 0u64, 0);
                    for mask in (id..1u32 << (n - 1)).step_by(16) {
                        if mask.count_ones() != k {
                            continue;
                        }
                        count += 1;
                        let value = solve(mask, n, u, v, den);
                        if value < best {
                            best = value;
                            witness = mask;
                            ties = 0;
                        }
                        if value == best {
                            ties += 1;
                        }
                    }
                    (count, best, ties, witness)
                })
            })
            .collect();
        let rows: Vec<_> = workers.into_iter().map(|w| w.join().unwrap()).collect();
        let count = rows.iter().map(|x| x.0).sum::<u64>();
        assert_eq!(
            count,
            (1..=k).fold(1u64, |x, i| x * (n - i) as u64 / i as u64)
        );
        let best = rows.iter().map(|x| x.1).min().unwrap();
        let ties = rows
            .iter()
            .filter(|x| x.1 == best)
            .map(|x| x.2)
            .sum::<u64>();
        let witness = rows.iter().find(|x| x.1 == best).unwrap().3;
        if threshold {
            assert_eq!((best, ties, witness), (predicted, 1, candidate));
        } else {
            assert!(best < predicted);
        }
        println!("m={m} d={d} B={b} a={a} minus={minus} N={n} k={k} workers=16 chains={count} below={threshold} min={best}/{den} ties={ties} mask={witness} proposed={predicted}/{den} violations=0");
    }
}
