// rustc -O -C overflow-checks=yes search.rs -o search.exe
// F_2^3. Numbers 0..7 are vectors; flats are bit sets of vectors.
use std::{thread,collections::HashSet};
const W:usize=7;
const P:usize=16;
#[derive(Copy,Clone,Eq,PartialEq,Hash,Debug,Default)]
struct Flag { age:[u8;3], flat:[u8;3], n:usize }
fn extend(f:u8,x:u8)->u8 {
    let mut g=f;
    for y in 0..8 { if f&(1<<y)!=0 {g|=1<<(y^x);} }
    g
}
fn scan(a:&[u8])->Flag { // newest first
    let mut q=Flag::default();
    let mut f=1;
    for (t,&x) in a.iter().enumerate(){
        if t>W-3+q.n {break}
        if f&(1<<x)==0 {
            f=extend(f,x);
            q.age[q.n]=t as u8;
            q.flat[q.n]=f;
            q.n+=1;
            if q.n==3 {break}
        }
    }
    q
}
fn representative(q:Flag,zero:bool)->[u8;W] {
    let mut a=[if zero {0} else {q.flat[0].trailing_zeros() as u8};W];
    let mut f=1;
    for j in 0..q.n {
        let x=(q.flat[j]&!f).trailing_zeros() as u8;
        if !zero && j==0 {a.fill(x)}
        a[q.age[j] as usize]=x;
        f=q.flat[j];
    }
    a
}
// An independent rank predicate: three nonzero distinct vectors off one line.
fn spans(a:&[u8])->bool {
    let Some(&x)=a.iter().find(|&&e|e!=0) else{return false};
    let Some(&y)=a.iter().find(|&&e|e!=0&&e!=x) else{return false};
    a.iter().any(|&z|z!=0&&z!=x&&z!=y&&z!=x^y)
}
fn run(zero:bool) {
    let base=if zero {8usize} else {7};
    let jobs:Vec<_>=(0..P).map(|p|thread::spawn(move||{
        let mut flags=HashSet::new();
        let (mut trials,mut rejects,mut yes)=(0u64,0u64,0u64);
        for id in (p..base.pow(W as u32)).step_by(P) {
            let mut a=[0;W+1];
            let mut v=id;
            for x in &mut a[1..] {*x=(v%base+8-base) as u8; v/=base;}
            let q=scan(&a[1..]);
            flags.insert(q);
            let mut rep=[0;W+1];
            rep[1..].copy_from_slice(&representative(q,zero));
            for x in (8-base) as u8..8 {
                a[0]=x; rep[0]=x;
                let new=scan(&rep[..W]);
                let hit=spans(&a[..W]);
                trials+=1;
                yes+=hit as u64;
                if new!=scan(&a[..W]) || (new.n==3)!=hit {rejects+=1;}
            }
        }
        (flags,trials,rejects,yes)
    })).collect();
    let mut all=HashSet::new();
    let (mut total,mut bad,mut yes)=(0,0,0);
    for j in jobs {let (s,t,b,y)=j.join().unwrap();all.extend(s); total+=t; bad+=b; yes+=y;}
    let mut sizes=[0usize;4];
    for q in all {sizes[q.n]+=1;}
    println!(r#"{{"alphabet":{},"streams":{},"positive":{},"full_window_flags":{:?},"violations":{}}}"#,base,total,yes,sizes,bad);
    assert_eq!(bad,0);
    assert_eq!(total, (base as u64).pow(8));
    assert_eq!(sizes,if zero {[1,35,315,735]} else {[0,7,105,315]});
}
fn main(){
    println!(r#"{{"workers":{},"width":7,"threshold":3,"runs":["#,P);
    run(true);println!(",");run(false);println!("]}}");
}
