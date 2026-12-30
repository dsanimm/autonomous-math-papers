use std::{
    fs::File,
    io::{BufWriter, Write},
    thread,
};
type U = usize;
// Compute every safe rank layer and backtrack a shortest crossing.
fn solve(n: U, f: U, e: &[U]) -> (Vec<Vec<U>>, Vec<U>, Vec<U>) {
    let mut r = vec![vec![f; e.len()]];
    let mut pred = vec![];
    loop {
        let prev = r.last().unwrap();
        let p: Vec<U> = e
            .iter()
            .map(|&m| (0..=m).max_by_key(|&a| prev[a] + a).unwrap())
            .collect();
        let next: Vec<U> = p.iter().map(|&a| prev[a] + a + f).collect();
        pred.push(p);
        if let Some(b) = (0..e.len()).find(|&b| next[b] + b + f >= n) {
            let mut w = vec![b];
            for row in pred.iter().rev() {
                w.push(row[*w.last().unwrap()]);
            }
            w.reverse();
            let d = r.len();
            let mut x = vec![f];
            for i in 0..d - 1 {
                x.push(x[i] + w[i] + f);
            }
            w[d] = b.min(n - f - x[d - 1] - 1);
            x.push(n - f - w[d]);
            return (r, w, x);
        }
        r.push(next);
    }
}
fn grid() -> U {
    let mut file = BufWriter::new(File::create("certificate.json").unwrap());
    write!(file, "[").unwrap();
    let mut count = 0;
    for s in 0..=4usize {
        for mut code in 0..(s + 1).pow(s as u32) {
            let mut e = vec![s];
            for _ in 0..s {
                e.push(code % (s + 1));
                code /= s + 1;
            }
            if e.windows(2).any(|p| p[0] < p[1])
                || (0..=s).any(|a| (0..=s).any(|b| (b <= e[a]) != (a <= e[b])))
            {
                continue;
            }
            for f in 1..=3 {
                for n in 2 * f + s + 1..=2 * f + s + 16 {
                    let (r, w, x) = solve(n, f, &e);
                    if count > 0 {
                        writeln!(file, ",").unwrap();
                    }
                    write!(file, "[{n},{f},{e:?},{r:?},{w:?},{x:?}]").unwrap();
                    count += 1;
                }
            }
        }
    }
    writeln!(file, "]").unwrap();
    file.flush().unwrap();
    count
}
// n=9; label the eight correct processes by increasing ID after removing the faulty ID.
// Each receiver has eight erasable slots: seven peers and the faulty sender.
fn census(worker: U, r: &[Vec<U>]) -> [u64; 4] {
    let mut totals = [0u64; 4];
    let mut cases = vec![vec![]];
    for i in 0..64 {
        cases.push(vec![i]);
        for j in 0..i {
            cases.push(vec![i, j]);
        }
    }
    for job in (worker..9 * cases.len()).step_by(16) {
        let slots = &cases[job % cases.len()];
        let mut visible = [255u32; 8];
        let mut fault_mask = 255u32;
        let mut losses = [0; 8];
        for &slot in slots {
            let (i, j) = (slot / 8, slot % 8);
            losses[i] += 1;
            if j == 7 {
                fault_mask &= !(1 << i);
            } else {
                visible[i] &= !(1 << (j + U::from(j >= i)));
            }
        }
        for bits in 0..256u32 {
            let mut out = [[0u8; 2]; 8];
            for i in 0..8 {
                for v in 0..=1 {
                    let x = (bits & visible[i]).count_ones() as U + v;
                    out[i][v] = r.iter().filter(|row| row[losses[i]] < x).count() as u8;
                }
            }
            let mut replies = fault_mask;
            loop {
                let (mut lo, mut hi) = (3, 0);
                for i in 0..8 {
                    let z = out[i][((replies >> i) & 1) as U];
                    lo = lo.min(z);
                    hi = hi.max(z);
                }
                totals[slots.len()] += 1;
                assert!(hi - lo <= 1 && (bits != 0 || hi == 0) && (bits != 255 || lo == 3));
                totals[3] += u64::from(hi > lo);
                if replies == 0 {
                    break;
                }
                replies = (replies - 1) & fault_mask;
            }
        }
    }
    totals
}
fn main() {
    let (r, _, _) = solve(9, 1, &[2, 1, 0]);
    assert_eq!(r.len(), 3);
    let mut totals = [0u64; 4];

    let jobs: Vec<_> = (0..16)
        .map(|w| {
            let a = r.clone();
            thread::spawn(move || census(w, &a))
        })
        .collect();
    for job in jobs {
        for (t, c) in totals.iter_mut().zip(job.join().unwrap()) {
            *t += c;
        }
    }
    let count = grid();
    let result = format!(
        r#"{{"workers":16,"n":9,"faults":1,"s":2,"B":2,"rank_offsets":{r:?},"denominator":3,"by_erasures":{:?},"executions":{},"tight":{},"violations":0,"certificate_rows":{count}}}"#,
        &totals[..3],
        totals[..3].iter().sum::<u64>(),
        totals[3]
    );
    std::fs::write("search.json", &result).unwrap();
    println!("{result}");
}
