// Exact LP primal and sparse dual via the path formula, small rational examples.
use std::ops::{Add, Div, Mul, Sub};
#[derive(Copy, Clone, Debug, PartialEq, Eq)]
struct Q(i128, i128);
fn gcd(a: i128, b: i128) -> i128 {
    if b == 0 {
        a.abs()
    } else {
        gcd(b, a % b)
    }
}
fn q(a: i128, b: i128) -> Q {
    assert!(b > 0);
    let g = gcd(a, b);
    Q(a / g, b / g)
}
fn z(x: usize) -> Q {
    Q(x as i128, 1)
}
impl Add for Q {
    type Output = Self;
    fn add(self, r: Q) -> Q {
        q(self.0 * r.1 + self.1 * r.0, self.1 * r.1)
    }
}
impl Sub for Q {
    type Output = Self;
    fn sub(self, r: Q) -> Q {
        self + Q(-r.0, r.1)
    }
}
impl Mul for Q {
    type Output = Self;
    fn mul(self, r: Q) -> Q {
        q(self.0 * r.0, self.1 * r.1)
    }
}
impl Div for Q {
    type Output = Self;
    fn div(self, r: Q) -> Q {
        self * q(r.1, r.0)
    }
}
impl Ord for Q {
    fn cmp(&self, r: &Q) -> std::cmp::Ordering {
        (self.0 * r.1).cmp(&(self.1 * r.0))
    }
}
impl PartialOrd for Q {
    fn partial_cmp(&self, r: &Q) -> Option<std::cmp::Ordering> {
        Some(self.cmp(r))
    }
}
impl std::fmt::Display for Q {
    fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
        write!(f, "\"{}/{}\"", self.0, self.1)
    }
}
fn solve(n: usize, b: usize, a: Q, delta: Q) -> String {
    let (one, zero) = (z(1), z(0));
    let odds = |i: usize| z(i) / z(n - i);
    let mut pow = vec![one];
    let mut sum = vec![zero];
    for j in 0..n {
        pow.push(pow[j] * a);
        sum.push(sum[j] + pow[j]);
    }
    let mut t = zero;
    let mut path = [0; 3];
    let prefix = format!("[{n},{b},{a},{delta},");
    for d in 0..=n.div_ceil(b) {
        let m = n.saturating_sub(d * b);
        for i in 0..=m {
            let l = m - i;
            if i == n || l == n {
                continue;
            }
            for r in 0..=d {
                let s = d - r;
                let c = pow[r] * odds(i) + pow[s] * odds(l);
                let y = one - delta * (sum[r] + sum[s]);
                if c == zero {
                    if y > zero {
                        return format!("{prefix}null,[],[0,0,{r}]]");
                    }
                } else if y > c * t {
                    t = y / c;
                    path = [i, l, r];
                }
            }
        }
    }
    let mut p = vec![zero];
    for j in 1..=n {
        let x = p[j.saturating_sub(b)];
        let u = if j == n { one } else { one.min(t * odds(j)) };
        p.push(u.min(a * x + delta).min(one - (one - x - delta) / a));
    }
    for i in 0..=n {
        assert!(zero <= p[i] && p[i] <= one);
        if i < n {
            assert!(p[i] <= t * odds(i));
        }
        if i > 0 {
            assert!(one - p[i] <= t * odds(n - i));
        }
        for j in i.saturating_sub(b)..=(i + b).min(n) {
            assert!(p[i] <= a * p[j] + delta && one - p[i] <= a * (one - p[j]) + delta);
        }
    }
    let pp = p
        .iter()
        .map(|x| x.to_string())
        .collect::<Vec<_>>()
        .join(",");
    format!("{prefix}{t},[{pp}],{path:?}]")
}
fn main() {
    let mut out = vec![];
    for n in 2..=16 {
        for b in 1..=n {
            for a in [z(1), q(3, 2), z(2), z(3)] {
                for delta in [
                    z(0),
                    z(1) / z(2 * n),
                    z(1) / z(n),
                    z(b) / z(n),
                    q(1, 2),
                    z(1),
                ] {
                    let row = solve(n, b, a, delta);
                    if (b == 1 || b == n / 2 || b == n)
                        && (delta == z(1) / z(n)
                            || delta == z(1) / z(2 * n)
                            || delta == z(b) / z(n))
                        && a != z(3)
                    {
                        out.push(row);
                    }
                }
            }
        }
    }
    out.sort();
    out.dedup();
    std::fs::write("certificate.json", format!("[\n{}\n]\n", out.join(",\n"))).unwrap();
    println!("{} distinct certificates", out.len());
}
