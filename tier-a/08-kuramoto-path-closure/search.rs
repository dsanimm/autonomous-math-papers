use std::f64::consts::{FRAC_PI_2, PI, TAU};
use std::thread;
// Integer thousandths make both the test grid and endpoint saturation exact.
fn main() {
    println!("m,p,b,grid_in_milli,words,below_boundary,deficient,near_endpoints,violations,least_deficient_milli,example_milli");
    for (m, p, b, g) in [
        (
            4,
            1,
            1,
            vec![-950, -800, -790, -770, -700, 0, 700, 770, 790, 800, 950],
        ),
        (
            6,
            1,
            1,
            vec![-820, -710, -705, -645, -500, 0, 500, 645, 705, 710, 820],
        ),
        (8, 1, 1, vec![-800, -743, -741, -477, 0, 477, 741, 743, 800]),
        (12, 2, 1, vec![-574, -572, 0, 574]),
        (12, 2, 3, vec![-570, -548, 0, 570]),
        (18, 3, 1, vec![-558, 174, 558]),
    ] {
        let mut lo = 0.;
        let mut hi = 1.;
        for _ in 0..60 {
            let h: f64 = (lo + hi) / 2.;
            let q = m as f64 - 2.;
            let z = (h / b as f64).asin();
            let score = if m < 6 {
                (m - 1) as f64 * (1. - 2. * h).asin() - FRAC_PI_2 - z
            } else {
                ((p % 2) as f64 * PI / q).cos()
                    * ((p as f64 * PI - (1. - 2. * h).acos() - z) / q).sin()
                    - h
            };
            if score > 0. {
                lo = h
            } else {
                hi = h
            }
        }
        let r = 1. - lo;
        let n = g.len().pow(m as u32);
        let mut workers = vec![];
        for id in 0..16 {
            let g = g.clone();
            workers.push(thread::spawn(move || {
                let mut count = [0u64; 5];
                let mut best = 1001;
                let mut witness = vec![];
                let mut f = vec![0i32; m];
                let angle = |v: i32| (v as f64 / 1000.).asin();
                let table: Vec<_> = (-1000..=1000).map(angle).collect();
                for word in (id..n).step_by(16) {
                    let mut w = word;
                    let (mut low, mut high) = (1000, -1000);
                    for v in &mut f {
                        *v = g[w % g.len()];
                        w /= g.len();
                        low = low.min(*v);
                        high = high.max(*v);
                    }
                    let radius = high.max(-low);
                    let d = (1000 * b).min(1000 + low);
                    let e = (1000 * b).min(1000 - high);
                    let mut l = -(d as f64 / (1000 * b) as f64).asin();
                    let mut u = (e as f64 / (1000 * b) as f64).asin();
                    for &v in &f {
                        l += table[(1000 + v - d) as usize];
                        u += table[(1000 + v + e) as usize];
                    }
                    let near = (l / TAU - (l / TAU).round())
                        .abs()
                        .min((u / TAU - (u / TAU).round()).abs())
                        < 1e-11;
                    // Endpoint multiples are excluded, snap for the exploratory count.
                    let deficient =
                        (u / TAU - 1e-11).ceil() - (l / TAU + 1e-11).floor() - 1. < p as f64;
                    let safe = (radius as f64) < 1000. * r;
                    count[0] += 1;
                    count[1] += safe as u64;
                    count[2] += deficient as u64;
                    count[3] += near as u64;
                    count[4] += (deficient && safe) as u64;
                    if deficient && radius < best {
                        best = radius;
                        witness = f.clone()
                    }
                }
                (count, best, witness)
            }));
        }
        let mut t = [0; 5];
        let mut min = 1001;
        let mut arg = vec![];
        for worker in workers {
            let (c, v, w) = worker.join().unwrap();
            for j in 0..5 {
                t[j] += c[j]
            }
            if v < min {
                min = v;
                arg = w
            }
        }
        assert_eq!(t[0], n as u64);
        println!(
            "{m},{p},{b},\"{g:?}\",{},{},{},{},{},{min},\"{arg:?}\"",
            t[0], t[1], t[2], t[3], t[4]
        );
        assert_eq!(t[4], 0);
    }
}
