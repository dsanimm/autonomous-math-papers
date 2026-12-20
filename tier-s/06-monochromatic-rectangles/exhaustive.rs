// Enumerate all eight-row multisets. At widths 6,7 prune by nonnegative partial cost.
use std::thread;
fn visit(
    row: &mut [usize; 8],
    d: usize,
    start: usize,
    m: usize,
    c: &[[u32; 128]; 128],
    sum: u32,
    cut: u32,
    r: &mut [u64; 4],
) {
    if d == 8 {
        r[0] += 1;
        r[1] = r[1].min(sum as u64);
        return;
    }
    for x in start..m {
        let s = sum + row[..d].iter().map(|&y| c[x][y]).sum::<u32>();
        if s >= cut {
            r[2] += 1;
            continue;
        }
        row[d] = x;
        visit(row, d + 1, x, m, c, s, cut, r);
    }
}
fn main() {
    for n in 1..=7 {
        let m = 1usize << n;
        let target = [0, 0, 0, 2, 4, 12, 18, 30][n];
        let cut = if n < 6 { u32::MAX } else { target + 1 };
        let mut c = [[0u32; 128]; 128];
        let f = |x: usize| {
            let a = x.count_ones();
            a * a.saturating_sub(1) / 2
        };
        for i in 0..m {
            for j in 0..m {
                c[i][j] = f(i & j) + f((m - 1) ^ (i | j));
            }
        }
        let results = thread::scope(|scope| {
            let c = &c;
            (0..16)
                .map(|id| {
                    scope.spawn(move || {
                        let mut r = [0, u64::MAX, 0, 0];
                        let mut row = [0usize; 8];
                        for i in 0..m {
                            for j in i..m {
                                if (j * (j + 1) / 2 + i) % 16 != id {
                                    continue;
                                }
                                row[0] = i;
                                row[1] = j;
                                if c[i][j] >= cut {
                                    r[2] += 1;
                                    continue;
                                }
                                visit(&mut row, 2, j, m, c, c[i][j], cut, &mut r);
                            }
                        }
                        r
                    })
                })
                .collect::<Vec<_>>()
                .into_iter()
                .map(|h| h.join().unwrap())
                .collect::<Vec<_>>()
        });
        let leaves = results.iter().map(|r| r[0]).sum::<u64>();
        let best = results.iter().map(|r| r[1]).min().unwrap();
        assert_eq!(best, target as u64);
        if n < 6 {
            assert_eq!(
                leaves,
                (1..=8).fold(1u64, |s, i| s * (m as u64 + i - 1) / i)
            );
        }
        println!(
            "{n},{leaves},{},{best},{}",
            results.iter().map(|r| r[2]).sum::<u64>(),
            results.iter().filter(|r| r[0] > 0).count()
        );
    }
}
