// Exhaust all strict profiles on fixed cubic supports. No random sampling.
use std::{thread,time::Instant};
const P:[[usize;3];6]=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const NONE:usize=5;
type Lists=[[usize;3];5];
#[derive(Default)]
struct Stats{count:[u64;6],tight:[u64;6],bad:u64}
fn test(n:usize, g:&Lists, mut id:usize, out:&mut Stats) {
    // Both supports have symmetric adjacency matrices.
    let mut a=[[0;3];5]; let mut b=[[3;6];5];
    for x in 0..n {
        let p=P[id%6]; id/=6;
        let q=P[id%6]; id/=6;
        for i in 0..3 {a[x][i]=g[x][p[i]]; b[x][g[x][q[i]]]=i;}
    }
    // Deferred acceptance. A displaced proposer continues immediately.
    let mut next=[0;5]; let mut held=[NONE;5];
    for start in 0..n {
        let mut x=start;
        while x!=NONE && next[x]<3 {
            let y=a[x][next[x]]; next[x]+=1;
            if b[y][x]<b[y][held[y]] {std::mem::swap(&mut held[y],&mut x);}
        }
    }
    let mut m=0; let mut mate=[NONE;5];
    for y in 0..n {if held[y]!=NONE {m+=1; mate[held[y]]=y;}}
    let u=n-m;
    let mut ok=m>=3 && 3*u<=2*m;
    let mut cuts=[0usize;2]; let mut gap=0;
    for x in 0..n {
        let mut wants=true;
        for i in 0..3 {
            let y=a[x][i]; let j=b[y][x];
            if y==mate[x] {wants=false;}
            if wants && j<b[y][held[y]] {ok=false;}
            gap+=i.abs_diff(j);
            for k in 1..3 {cuts[k-1]+=((i<k)!=(j<k)) as usize;}
        }
    }
    // Cross multiplication of m/n >= (n - u_max)/n for the observed budget.
    let feasible=|v:usize| n-v>=3 && 3*v<=2*(n-v) &&
        2*(v+(2*v).saturating_sub(n-v))<=gap;
    let limit=(0..=n).rev().find(|&v| feasible(v)).unwrap();
    let bounds=[2*u,2*(2*u).saturating_sub(m)];
    ok &= m*n>=(n-limit)*n && gap==cuts[0]+cuts[1] &&
        cuts[0]>=bounds[0] && cuts[1]>=bounds[1];
    out.count[u]+=1;
    if cuts==bounds {out.tight[u]+=1;}
    if !ok {out.bad+=1;}
}
fn main(){
    let now=Instant::now();
    let graphs=[
        (4,[[1,2,3],[0,2,3],[0,1,3],[0,1,2],[0,0,0]]),
        (5,[[0,3,4],[1,3,4],[2,3,4],[0,1,2],[0,1,2]])
    ];
    let mut total=0;
    for (n,g) in graphs {
        let size=6usize.pow(2*n as u32);
        let jobs:Vec<_>=(0..16).map(|w|thread::spawn(move||{
            let mut s=Stats::default();
            for i in (w..size).step_by(16) {test(n,&g,i,&mut s);}
            s
        })).collect();
        let mut sum=Stats::default();
        for job in jobs {let s=job.join().unwrap(); sum.bad+=s.bad;
            for i in 0..6 {sum.count[i]+=s.count[i];sum.tight[i]+=s.tight[i];}}
        assert_eq!(sum.count.iter().sum::<u64>(),size as u64);
        println!("n={n} profiles={size} by_u={:?} tight={:?} violations={}",sum.count,sum.tight,sum.bad);
        assert_eq!(sum.bad,0); assert!(sum.tight[n-3]>0); total+=size;
    }
    println!("workers=16 total={total} elapsed_s={:.3}",now.elapsed().as_secs_f64());
}
