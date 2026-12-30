// Enumerate all words beginning in zero. Pack four-ary digits in two bits.
// No run-based pruning. Hash collisions are resolved by comparing full keys.
use std::{thread, time::Instant};
const N: usize = 24;
#[derive(Copy, Clone, Default)]
struct Best {
    size: usize,
    count: u64,
    word: u64,
    seen: u64,
}
fn add(b: &mut Best, size: usize, count: u64, word: u64, seen: u64) {
    b.seen += seen;
    if size > b.size {
        b.size = size;
        b.count = count;
        b.word = word
    } else if size == b.size {
        b.count += count;
        b.word = b.word.min(word)
    }
}
fn mask(i: usize) -> u64 {
    (1u64 << (2 * i)) - 1
}
fn worker(id: u64) -> Vec<Vec<Best>> {
    let mut table = [0u64; 2048];
    let mut stamp = [0u32; 2048];
    let mut epoch = 0;
    let mut out = vec![];
    let mut x = [0u8; N];
    for (q, limit) in [(2u64, 24), (3, 15), (4, 12)] {
        for n in 3..=limit {
            let mut best = vec![Best::default(); n];
            for code in (id..q.pow(n as u32 - 1)).step_by(16) {
                epoch += 1;
                let (mut c, mut word, mut w) = (code, 0, 0);
                for k in 1..n {
                    x[k] = (c % q) as u8;
                    c /= q;
                    w += (x[k] != x[k - 1]) as usize;
                    word |= (x[k] as u64) << (2 * k);
                }
                let mut size = 0;
                for b in 0..=n - 3 {
                    let right = (word >> 6) & !mask(b);
                    for j in 1..=2 {
                        let mid = (word >> (2 * j)) & mask(b);
                        for a in 0..=b - (j - 1).min(b) {
                            if b == 0 && j == 2 {
                                continue;
                            }
                            let key = right | (mid & !mask(a)) | (word & mask(a));
                            let mut h = (key.wrapping_mul(0x9e3779b97f4a7c15) >> 53) as usize;
                            while stamp[h] == epoch && table[h] != key {
                                h = (h + 1) & 2047
                            }
                            if stamp[h] != epoch {
                                stamp[h] = epoch;
                                table[h] = key;
                                size += 1
                            }
                        }
                    }
                }
                // Separate check of the per-word decomposition.
                let mut v = 0;
                let mut incidences = 0;
                let mut gaps = 0;
                let mut u = 0;
                let mut last = None;
                for i in 0..n - 1 {
                    if x[i] != x[i + 1] {
                        if let Some(k) = last {
                            gaps += (i > k + 1) as usize
                        }
                        last = Some(i)
                    }
                    if i + 2 < n && x[i] != x[i + 2] {
                        v += 1;
                        incidences += (x[i] != x[i + 1]) as usize + (x[i + 1] != x[i + 2]) as usize;
                    }
                    if i + 3 < n {
                        u += (x[i] != x[i + 3]) as usize
                    }
                }
                assert_eq!(
                    size + incidences + gaps,
                    1 + u + w * v,
                    "q={q} n={n} code={code}"
                );
                add(&mut best[w], size, 1, code, 1);
            }
            out.push(best);
        }
    }
    out
}
fn main() {
    let t = Instant::now();
    let threads: Vec<_> = (0..16)
        .map(|id| thread::spawn(move || worker(id)))
        .collect();
    let mut runs: Vec<_> = threads
        .into_iter()
        .map(|h| h.join().unwrap().into_iter())
        .collect();
    let mut total = 0;
    println!("q,n,w,size,count,example,seen");
    for (q, limit) in [(2u64, 24), (3, 15), (4, 12)] {
        for n in 3..=limit {
            let mut all = vec![Best::default(); n];
            for run in &mut runs {
                for (b, r) in all.iter_mut().zip(run.next().unwrap()) {
                    add(b, r.size, r.count, r.word, r.seen)
                }
            }
            assert_eq!(all.iter().map(|r| r.seen).sum::<u64>(), q.pow(n as u32 - 1));
            for (w, b) in all.iter().enumerate() {
                let mut k = b.word;
                let mut x = "0".to_string();
                for _ in 1..n {
                    x.push(char::from(b'0' + (k % q) as u8));
                    k /= q
                }
                println!("{q},{n},{w},{},{},{x},{}", b.size, b.count, b.seen);
                total += b.seen;
            }
        }
    }
    eprintln!(
        "workers=16 words={total} seconds={:.4}",
        t.elapsed().as_secs_f64()
    );
}
