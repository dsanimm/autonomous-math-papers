// Find the least multiplier by scanning the full tight-width privacy rows
// of the nonprivate cap rule. Test whether a dual confined to the central
// rows attains it. All rational comparisons use cross products.
use std::thread;
type Q = (i64, i64);
fn gcd(a: i64, b: i64) -> i64 {
    if b == 0 {
        a
    } else {
        gcd(b, a % b)
    }
}
fn main() {
    let mut handles = vec![];
    for w in 0..16 {
        handles.push(thread::spawn(move || {
            let (mut count, mut bad, mut nontriv, mut intermediate, mut checksum) =
                (0u64, 0u64, 0u64, 0u64, 0u64);
            for n in 2i64..=101 {
                let k = n / 2;
                let h = n - k;
                let t = (k * h, k * k + h * h);
                let p: Vec<Q> = (0..=n)
                    .map(|i| {
                        let l = i.min(n - i);
                        let d = t.1 * (n - l);
                        let u = t.0 * l;
                        (if i <= k { u } else { d - u }, d)
                    })
                    .collect();
                for b in 1..=k {
                    let (a, c) = p[b as usize];
                    // Each row gives the affine expression (p[i+b]-delta)/p[i].
                    let rows: Vec<_> = (1..=n - b)
                        .map(|i| {
                            let (u, v) = p[i as usize];
                            let (x, y) = p[(i + b) as usize];
                            let g = gcd(x * v, gcd(y * v, y * u));
                            (x * v / g, y * v / g, y * u / g)
                        })
                        .collect();
                    for z in (w..4096i64).step_by(16) {
                        let (d, e) = (4096 * a + z * (c - a), 4096 * c);
                        // i=0 feasibility and the trivial A>=1 dual
                        assert!(a * e <= c * d);
                        let (mut full, mut dual) = ((1i128, 1i128), (1i128, 1i128));
                        let mut arg = 0;
                        for (pos, &(x, y, f)) in rows.iter().enumerate() {
                            let i = pos as i64 + 1;
                            let val = ((x * e - y * d) as i128, (f * e) as i128);
                            if val.0 * full.1 > full.0 * val.1 {
                                full = val;
                                arg = i;
                            }
                            if i <= k && i + b >= k && val.0 * dual.1 > dual.0 * val.1 {
                                dual = val;
                            }
                        }
                        if full.0 * dual.1 != dual.0 * full.1 {
                            bad += 1;
                        }
                        if arg > 0 {
                            nontriv += 1;
                            if arg < k && arg + b > h {
                                intermediate += 1;
                            }
                        }
                        count += 1;
                        checksum = checksum.wrapping_add(
                            (full.0 as u64).wrapping_mul(arg as u64 + 1) ^ (full.1 as u64),
                        );
                    }
                }
            }
            [count, bad, nontriv, intermediate, checksum]
        }));
    }
    let mut total = [0u64; 5];
    for (i, h) in handles.into_iter().enumerate() {
        let v = h.join().unwrap();
        println!("worker {i}: {v:?}");
        for j in 0..5 {
            total[j] = total[j].wrapping_add(v[j]);
        }
    }
    println!(
        "instances={} gaps={} A_gt_one={} strict_crossing_argmax={} checksum={}",
        total[0], total[1], total[2], total[3], total[4]
    );
    assert_eq!(total[0], 10444800);
    assert_eq!(total[1], 0);
}
