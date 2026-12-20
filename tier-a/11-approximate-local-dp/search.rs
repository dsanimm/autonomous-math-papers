// rustc --edition 2021 -O -C overflow-checks=yes search.rs
// Rows u*a+v*c<=w scaled by 64 after eliminating b. A=p/8, delta=d/64.
use std::{thread, time::Instant};
type I = i128;
fn solve(r: I, m: I, p: I, d: I, w: I) -> (usize, bool) {
    let (k, h) = ((r - 1) * m, m - 1);
    let jh = w * h; // target 2a - w h c, with w=0,1,2
    let rows = [
        (64, -8 * p, d),
        (64 * k + 8 * p, 8 * p * h, k * d + 8 * p),
        (-64 * h, -h * (64 * h + 8 * k * p), k * d - 64 * h),
        (
            64 * (k - h) + 8 * p,
            -h * (64 * h + 8 * (k - 1) * p),
            k * d - 64 * h + 8 * p,
        ),
    ];
    // Search every two-row basis until both primal and dual are feasible.
    for i in 0..4 {
        for j in i + 1..4 {
            let (u, v, w) = rows[i];
            let (x, y, z) = rows[j];
            let det = u * y - x * v;
            if det == 0 {
                continue;
            }
            let s = det.signum();
            let den = det.abs();
            let (l, t) = (s * (2 * y + jh * x), s * (-2 * v - jh * u));
            if l < 0 || t < 0 {
                continue;
            }
            let (a, c) = (s * (w * y - z * v), s * (u * z - x * w));
            let b = den - a - h * c; // actual b has denominator k*den
            if c < 0 || b < k * c || k * a < b {
                continue;
            }
            if rows.iter().any(|&(f, g, q)| f * a + g * c > q * den) {
                continue;
            }
            // Full event divergences for ordered pair types, without assuming signs.
            let pos = |v: I| v.max(0);
            let same = pos(8 * a - p * c) + pos(8 * c - p * a);
            let cross = pos(8 * k * a - p * b)
                + pos(8 * b - p * k * a)
                + h * (pos(8 * b - p * k * c) + pos(8 * k * c - p * b));
            assert!(8 * same <= d * den && 8 * cross <= d * k * den);
            assert_eq!(l * u + t * x, 2 * den);
            assert_eq!(l * v + t * y, -jh * den);
            assert_eq!(l * w + t * z, 2 * a - jh * c);
            // Compare the optimum with the independent closed-form prediction.
            let (num, q, branch) = if p >= 4 * jh {
                (8 * (64 - d), 64 * (p + 8 * (k + h)), 0)
            } else {
                let f = 8 * h + (k + 1) * p;
                let g = (8 * h - p) * f + k * p * (p - 8);
                let (n1, q1) = (8 * (h * (64 - d) - k * d), 64 * h * f);
                let (n2, q2) = (8 * (8 * h - p) * (64 - d), 64 * g);
                if n1 * q2 >= n2 * q1 {
                    (n1, q1, 1)
                } else {
                    (n2, q2, 2)
                }
            };
            assert_eq!(
                64 * q * (2 * a - jh * c),
                den * (2 * d * q + 16 * (p - 4 * jh) * num)
            );
            return (branch, p > 8 && p < 4 * jh && d > 0 && d < 64);
        }
    }
    panic!("no witness {r} {m} {p} {d} {w}")
}
fn main() {
    let start = Instant::now();
    let pool: Vec<_> = (2..=17)
        .map(|r| {
            thread::spawn(move || {
                let mut counts = [0u64; 4];
                for m in 2..=81 {
                    for p in 8..=135 {
                        for d in 0..=64 {
                            for w in 0..=2 {
                                let (id, interior) = solve(r, m, p, d, w);
                                counts[id] += 1;
                                counts[3] += interior as u64;
                            }
                        }
                    }
                }
                counts
            })
        })
        .collect();
    let mut total = [0u64; 4];
    for job in pool {
        let c = job.join().unwrap();
        for i in 0..4 {
            total[i] += c[i]
        }
    }
    assert_eq!(total[..3].iter().sum::<u64>(), 31_948_800);
    println!("workers=16 parallelism={:?} configs=31948800 violations=0 RR={} block={} union={} strict_interior={} elapsed_s={:.4}",
        thread::available_parallelism(),total[0],total[1],total[2],total[3],start.elapsed().as_secs_f64());
}

