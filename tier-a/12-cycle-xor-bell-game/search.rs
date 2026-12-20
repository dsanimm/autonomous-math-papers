// Compile with rustc -O -C overflow-checks=yes search.rs
use std::{thread, time::Instant};
fn main() {
    let start = Instant::now();
    let workers: Vec<_> = (0..16u32).map(|id| thread::spawn(move || {
        let mut count = [0u64; 8];
        let mask = (1u32 << 24) - 1;
        // The 24 bits encode either 24 classical signs or 12 fourth-root labels.
        for word in (id..=mask).step_by(16) {
            let rot = |s: u32| (word >> s) | ((word & ((1 << s)-1)) << (24-s));
            let d = (word ^ rot(1)).count_ones();
            let e = (word ^ rot(2)).count_ones();
            let change = word ^ rot(1);
            let isolated = (change | (rot(1)^rot(2))) == mask;
            for (j, t) in [1,2,3].iter().enumerate() {
                // w=t/4. Objective scaled by 4.
                let score = 4*d + t*e;
                let best = 96.max(48 + 24*t);
                let expected = [d == 24, isolated, e == 24][j];
                if score > best || (score == best) != expected {count[7]+=1}
                count[j] += (score == best) as u64;
            }
            // v_i = (fourth_root[label_i], third_root[i mod 3]) / sqrt(2).
            // Twice each squared chord is (0,2,4,2)[delta] + 3.
            let mut total = 0;
            let mut constant = true;
            for step in 1..=2 {
                let other = rot(2*step);
                for i in 0..12 {
                    let delta = (((word >> (2*i)) & 3) + 4 - ((other >> (2*i)) & 3)) % 4;
                    let chord = 3 + [0,2,4,2][delta as usize];
                    total += chord;
                    constant &= chord == 3 + 2*step;
                }
            }
            // Supporting line X+Y<=6. Equality in the game requires X=5/2,Y=7/2
            // and constant chords; check the predicted two orientations per phase.
            let first = word & 3;
            let spiral = [1,3].iter().any(|s| (0..12).all(|i| ((word>>(2*i))&3)==(first+s*i)%4));
            if total > 144 || constant != spiral {count[7]+=1}
            count[3] += (total == 144) as u64;
            count[4] += constant as u64;
            count[5] += 1;
            count[6] += 1;
        }
        count
    })).collect();
    let mut c = [0u64;8];
    for h in workers {
        for (a,b) in c.iter_mut().zip(h.join().unwrap()) {*a+=b;}
    }
    println!("workers=16 classical_n24={} vector_n12={} total={}",c[5],c[6],c[5]+c[6]);
    println!("classical_optima_w_1/4_1/2_3/4={:?} supporting_line_ties={} quantum_optima={} violations={} seconds={:.6}", &c[..3],c[3],c[4],c[7],start.elapsed().as_secs_f64());
    assert_eq!([c[0],c[2],c[4],c[5],c[6],c[7]],[2,4,8,1<<24,1<<24,0]);
}

