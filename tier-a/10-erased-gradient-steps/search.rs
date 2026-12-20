// Enumerate multisets on the two strict sides of the constant step.
// Offset i means step h+rho*i/n. Products are divided by rho^(k+1).
use std::thread;
type Z = i128;
#[derive(Clone, Copy)]
struct Grid {
    a: Z,
    b: Z,
    k: u32,
    n: Z,
    gain: bool,
}
fn blocks(k: u32, lo: Z, hi: Z, mut row: [Z; 4], out: &mut Vec<[Z; 4]>) {
    if k == 0 {
        out.push(row);
        return;
    }
    for i in lo..=hi {
        row[(k - 1) as usize] = i;
        blocks(k - 1, i, hi, row, out)
    }
}
fn choose(n: Z, k: u32) -> Z {
    (1..=k as Z).fold(1, |p, i| p * (n + 1 - i) / i)
}
fn run(g: Grid) {
    let Grid { a, b, k, n, gain } = g;
    let mut left = vec![];
    let mut right = vec![];
    blocks(k, 1, n, [0; 4], &mut left);
    blocks(k, 1, n * b / a, [0; 4], &mut right);
    let (count, wins, errors) = thread::scope(|scope| {
        let mut jobs = vec![];
        for id in 0..16 {
            let l = &left;
            let r = &right;
            jobs.push(scope.spawn(move || {
                let (mut count, mut wins, mut errors) = (0i128, 0i128, 0i128);
                let m = k as usize - 1;
                let d = k as Z + 1;
                let step = |i: Z| 2 * b * n + (a - b) * i;
                for p in l.iter().skip(id).step_by(16) {
                    for q in r {
                        let (i, j) = (p[m], q[m]);
                        let (x, y) = (step(i), step(-j));
                        // At the peak lambda=(k/beta+1/alpha)/(k+1)
                        let den = d * x * y;
                        let num = k as Z * x + y;
                        let residual = |s: Z| (den - step(s) * num).abs() * (a + b);
                        let mut l0 = n - i;
                        let mut r0 = b * n - a * j;
                        let mut z0 = residual(-j);
                        for e in 0..=m {
                            l0 *= n + q[e];
                            r0 *= b * n + a * p[e];
                            z0 *= residual(p[e]);
                        }
                        let lc = (n - i) * (n + j).pow(k);
                        let rc = (b * n - a * j) * (b * n + a * i).pow(k);
                        let zc = (k as Z).pow(k) * ((x - y) * (a + b)).pow(k + 1) * x.pow(k) * y;
                        let beats = lc < n.pow(k + 1)
                            && rc < (b * n).pow(k + 1)
                            && zc < (den * (a - b)).pow(k + 1);
                        count += 1;
                        if beats {
                            wins += 1
                        }
                        if lc > l0 || rc > r0 || zc > z0 || (!gain && beats) {
                            errors += 1
                        }
                    }
                }
                (count, wins, errors)
            }));
        }
        jobs.into_iter()
            .map(|j| j.join().unwrap())
            .fold((0, 0, 0), |(a, b, c), (x, y, z)| (a + x, b + y, c + z))
    });
    assert_eq!(
        count,
        choose(n + k as Z - 1, k) * choose(n * b / a + k as Z - 1, k)
    );
    println!("k={k} K={a}/{b} n={n} workers=16 schedules={count} compressed_strict_wins={wins} violations={errors}");
    assert_eq!(errors, 0);
    if gain {
        assert!(wins > 0)
    }
}
fn main() {
    for (a, b, k, n, gain) in [
        (2, 1, 2, 64, true),
        (11, 10, 3, 33, true),
        (3, 2, 3, 30, false),
        (3, 1, 4, 27, false),
    ] {
        run(Grid { a, b, k, n, gain })
    }
}
