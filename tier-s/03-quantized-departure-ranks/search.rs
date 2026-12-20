use std::thread;
use std::time::Instant;
const N:usize=24;
fn solve(s:&[usize],h:&[f64])->f64{
    let mut c=1.0;
    for _ in 0..100 {
        let(mut x,mut slope)=(0.0f64,0.0);
        let mut next=c;
        for &b in s.iter().rev(){
            let t=b.min(1+x.max(0.0) as usize);
            slope=b as f64*(1.0+slope/t as f64);
            x=b as f64*(c-h[b]+h[t]+x/t as f64-1.0);
            if x<0.0 {next=next.max(c-x/slope);}
        }
        if next-c<1e-13{return next}
        c=next;
    }
    panic!("no convergence")
}
fn main(){
 let now=Instant::now();
 let mut h=[0.;N+1]; for b in 1..=N{h[b]=h[b-1]+1./b as f64;}
 let handles:Vec<_>=(0..16).map(|id|thread::spawn(move||{
    let mut best=[[(f64::MAX,0usize,0usize);N+1];N+1];
    for n in 1..=N{
        for mask in (id..(1usize<<(n-1))).step_by(16){
            let mut s=[0;N];let(mut k,mut last,mut m)=(0,0,mask);
            while m>0{let j=m.trailing_zeros() as usize+1;s[k]=j-last;last=j;k+=1;m&=m-1;}
            s[k]=n-last;k+=1;
            let v=solve(&s[..k],&h);
            let p=&mut best[n][k];p.2+=1;
            if v<p.0{p.0=v;p.1=mask;}
        }
    }
    best
 })).collect();
 let all:Vec<_>=handles.into_iter().map(|h|h.join().unwrap()).collect();
 println!("n,k,value,mask,count");
 for n in 1..=N{for k in 1..=n{
    let r=all.iter().map(|x|x[n][k]).min_by(|a,b|a.0.total_cmp(&b.0)).unwrap();
    let count:usize=all.iter().map(|x|x[n][k].2).sum();
    println!("{n},{k},{:.15},{},{count}",r.0,r.1);
 }}
 eprintln!("16 workers {:?}",now.elapsed());
}
