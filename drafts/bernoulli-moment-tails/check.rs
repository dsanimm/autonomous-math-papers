use num_bigint::BigInt as Z;
use std::thread;
// Expand T_d(2x-1) by its recurrence. Evaluate the transformed polynomial
// by homogeneous Horner at d+1 integer arguments, enough for polynomial identity.
fn trial(d: usize) {
    let mut a = vec![Z::from(1)];
    let mut b = vec![Z::from(-1), Z::from(2)];
    for j in 2..=d {
        let mut c = vec![Z::from(0); j + 1];
        for (i, v) in b.iter().enumerate() {
            c[i] -= v * 2;
            c[i + 1] += v * 4
        }
        for (i, v) in a.iter().enumerate() {
            c[i] -= v
        }
        a = b;
        b = c;
    }
    assert_eq!(b[d], Z::from(1) << (2 * d - 1));
    let mut choose = Z::from(1);
    let mut tail = Z::from(0);
    let mut delta = Vec::new();
    for k in 0..=d {
        let mass = if k % 2 == 0 {
            &choose * 2
        } else {
            &choose * (-2)
        };
        tail -= &mass;
        delta.push(mass);
        choose = choose * (d - k) / (k + 1);
        let target = if k % 2 == 0 {
            &choose * (-2)
        } else {
            &choose * 2
        };
        assert_eq!(&tail * (d as i64), target * ((k + 1) as i64));
    }
    for z in 0..=d as i64 {
        let homogeneous = |s: i32| {
            let mut acc = b[d].clone();
            let mut pow = Z::from(1);
            for j in (0..d).rev() {
                pow *= 1 - z;
                acc += &b[j] * &pow
            }
            acc + pow * s
        };
        let w = 1 - z;
        let (mut prev, mut curr) = (Z::from(1), Z::from(1 + z));
        for _ in 2..=d {
            let next = &curr * (2 * (1 + z)) - &prev * (w * w);
            (prev, curr) = (curr, next);
        }
        let scale = Z::from(w).pow(d as u32);
        assert_eq!(homogeneous(1), &curr + &scale);
        assert_eq!(homogeneous(-1), &curr - &scale);
        let val = delta.iter().rev().fold(Z::from(0), |v, x| v * z + x);
        assert_eq!(homogeneous(1) - homogeneous(-1), val);
        assert_eq!(val, Z::from(1 - z).pow(d as u32) * 2);
    }
}
fn main() {
    let pool: Vec<_> = (0..16)
        .map(|i| {
            thread::spawn(move || {
                for d in (2 + i..=256).step_by(16) {
                    trial(d)
                }
            })
        })
        .collect();
    for job in pool {
        job.join().unwrap()
    }
    println!("Exact PGF and tail identities passed for d=2..256");
}
