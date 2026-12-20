use std::{collections::HashMap, thread};
fn score(a: &[u8]) -> i32 {
    let mut r = 0;
    for (i, &x) in a.iter().enumerate() {
        for &y in &a[..i] {
            let s = (x & y).count_ones() as i32;
            let t = (!(x | y)).count_ones() as i32;
            r += (s * (s - 1) + t * (t - 1)) / 2;
        }
    }
    r
}
// The conjecture was added after discovery. It never guides the search.
fn bound(n: usize) -> i32 {
    if n < 8 {
        return [0, 0, 0, 2, 4, 12, 18, 30][n];
    }
    let q = 12 * n / 56;
    let h = 12 * n % 56;
    (q * (12 * n) - 28 * q * (q + 1) + if h == 4 || h == 52 { 4 } else { 0 }) as i32
}
fn main() {
    let mut handles = vec![];
    for id in 0..16 {
        handles.push(thread::spawn(move || {
            let mut seed = 13271491u64 + id * 173;
            let mut rng = || {
                seed ^= seed << 13;
                seed ^= seed >> 7;
                seed ^= seed << 17;
                seed as usize
            };
            let vals: Vec<u8> = (0u8..=255).filter(|v| v.count_ones() == 4).collect();
            let mut res = HashMap::new();
            for n in 1usize..=42 {
                let mut best = (i32::MAX, Vec::new());
                for _ in 0..6 {
                    let mut a: Vec<_> = (0..n).map(|_| vals[rng() % 70]).collect();
                    let mut v = score(&a);
                    assert!(v >= bound(n));
                    for step in 0..6000 {
                        let i = rng() % n;
                        let old = a[i];
                        let x = if id < 12 || rng() % 5 != 0 {
                            vals[rng() % 70]
                        } else {
                            rng() as u8
                        };
                        let mut w = v;
                        for (j, &y) in a.iter().enumerate() {
                            if i != j {
                                for (c, k) in [(x, 1), (old, -1)] {
                                    let s = (c & y).count_ones() as i32;
                                    let t = (!(c | y)).count_ones() as i32;
                                    w += k * (s * (s - 1) + t * (t - 1)) / 2;
                                }
                            }
                        }
                        assert!(w >= bound(n));
                        if w <= v
                            || ((rng() % 1000000) as f64)
                                < 1000000.0
                                    * ((v - w) as f64
                                        / (0.05 + 2.0 * (6000 - step) as f64 / 6000.0))
                                        .exp()
                        {
                            a[i] = x;
                            v = w;
                            if v < best.0 {
                                best = (v, a.clone());
                            }
                        }
                    }
                }
                assert_eq!(score(&best.1), best.0);
                res.insert(n, best);
            }
            res
        }));
    }
    let all: Vec<_> = handles.into_iter().map(|h| h.join().unwrap()).collect();
    for n in 1usize..=42 {
        // Compare the unconstrained search with a separately lifted construction.
        let t = n.saturating_sub(8) / 14;
        let mut lifted = all
            .iter()
            .map(|m| &m[&(n - 14 * t)])
            .min()
            .unwrap()
            .1
            .clone();
        for _ in 0..t {
            lifted.extend(&all.iter().map(|m| &m[&14]).min().unwrap().1);
        }
        assert_eq!(score(&lifted), bound(n));
        let (v, a) = all.iter().map(|m| &m[&n]).min().unwrap();
        let q = 12 * n / 56;
        let h = 12 * n % 56;
        let base = q * (12 * n) - 28 * q * (q + 1);
        println!("{} {} {} {} {:?}", n, h, v, *v - base as i32, a);
    }
}
