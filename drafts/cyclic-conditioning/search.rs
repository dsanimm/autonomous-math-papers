// rustc -O -C overflow-checks=yes search.rs -o .build/search.exe
use std::{collections::HashSet, thread};
type U = u128;
fn gcd(a: u32, b: u32) -> u32 {
    if b == 0 {
        a
    } else {
        gcd(b, a % b)
    }
}
fn choose(n: u32, k: u32) -> U {
    (0..k).fold(1, |v, i| v * U::from(n - i) / U::from(i + 1))
}

// Squared weights 1 and 4. Sum all paths ending at vertex 0, then slide
// the endpoint. Each update drops exactly one complete circuit.
fn energy(m: u32, n: u32, k: u32) -> U {
    let mut f = 1;
    for i in 1..n {
        f = 1 + (f << (2 * ((m >> i) & 1)));
    }
    let mut e = f;
    for i in 0..n - 1 {
        f = 1 + (f << (2 * ((m >> i) & 1))) - (1 << (2 * k));
        e += f;
    }
    e
}
fn levels(n: u32, k: u32) -> (U, U) {
    let d = gcd(n, k);
    let (p, q) = (n / d, k / d);
    let e0 = (0..n)
        .map(|l| U::from(n + 3 * (l * k % n)) << (2 * (l * k / n)))
        .sum::<U>();
    let gap = if d == 1 {
        let r = (1..p).find(|i| i * q % p == p - 1).unwrap();
        let j = (r * q + 1) / p;
        9 * ((1u128 << (2 * (j - 1))) + (1u128 << (2 * (q - j - 1))))
    } else {
        (1..d).map(|t| 9u128 << (2 * (t * q - 1))).sum()
    };
    (e0, e0 + gap)
}
fn predicted(n: u32, k: u32, second: bool) -> HashSet<u32> {
    let d = gcd(n, k);
    let (p, q) = (n / d, k / d);
    let mut set = HashSet::new();
    for mode in 0..=u32::from(second && d > 2) {
        let h = |i: u32| {
            let j = i % n;
            let z = (p - j * q % p) % p;
            if second && d == 1 && z == 1 {
                p + 1
            } else if second && d > 1 && z == 0 && ((j == 0) == (mode == 0)) {
                p
            } else {
                z
            }
        };
        let mut m = 0;
        for i in 0..n {
            let inc = h(i + 1) + q - h(i);
            assert!(inc == 0 || inc == p);
            m |= (inc / p) << i;
        }
        assert_eq!(m.count_ones(), k);
        for _ in 0..n {
            set.insert(m);
            m = (m >> 1) | ((m & 1) << (n - 1));
        }
    }
    set
}
fn main() {
    let mut total = 0;
    println!("16 workers per slice, a=1 x=4. LSB = first edge.");
    for (n, k) in [(26u32, 11u32), (26, 13), (26, 12), (25, 10), (24, 8)] {
        let (lo, hi) = levels(n, k);
        let (s0, s1) = (predicted(n, k, false), predicted(n, k, true));
        let d = gcd(n, k);
        assert_eq!(s0.len(), (n / d) as usize);
        assert_eq!(s1.len(), (if d > 2 { 2 * n } else { n }) as usize);
        let handles: Vec<_> = (0..16u32)
            .map(|lane| {
                thread::spawn(move || {
                    let mut count = 0u128;
                    let mut hits = Vec::new();
                    let mut bad = 0;
                    for m in (lane..1 << n).step_by(16) {
                        if m.count_ones() != k {
                            continue;
                        }
                        count += 1;
                        let v = energy(m, n, k);
                        if v <= hi {
                            hits.push((m, v));
                            if v != lo && v != hi {
                                bad += 1
                            }
                        }
                    }
                    (count, hits, bad)
                })
            })
            .collect();
        let (mut count, mut bad) = (0, 0);
        let (mut t0, mut t1) = (HashSet::new(), HashSet::new());
        for job in handles {
            let (num, hits, errors) = job.join().unwrap();
            count += num;
            bad += errors;
            for (m, v) in hits {
                if v == lo {
                    t0.insert(m);
                } else if v == hi {
                    t1.insert(m);
                }
            }
        }
        assert_eq!(count, choose(n, k));
        bad += s0.symmetric_difference(&t0).count() + s1.symmetric_difference(&t1).count();
        println!("n={n} k={k} d={d} matrices={count} min={lo} second={hi} min_count={} second_count={} violations={bad}",t0.len(),t1.len());
        assert_eq!(bad, 0);
        total += count;
    }
    println!("total={total} violations=0");
}
