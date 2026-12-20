use std::{collections::{BTreeSet,HashMap},thread};
fn canon(x:u64,n:u32)->u64 {
    let mut best=x;
    for mut w in [x,x.reverse_bits()>>(64-n)] {
        for _ in 0..n {
            best=best.min(w);
            w=(w>>1)|((w&1)<<(n-1));
        }
    }
    best
}
fn trace(x:u64,n:u32)->i128 {
    let (mut a,mut b,mut c,mut d)=(1i128,0i128,0i128,1i128);
    for i in 0..n {
        let (t,u,v)=if (x>>i)&1==0 {(3,4,-4)} else {(77,12,-108)};
        (a,b,c,d)=(a*t+b*v,a*u+b*t,c*t+d*v,c*u+d*t);
    }
    a+d
}
fn predicted(n:u32,k:u32)->BTreeSet<(u64,u64)> {
    let mut out=BTreeSet::new();
    if k==6 && (n-k)%3==0 {
        let t=(n-k)/3;
        let make=|g:[u32;6]| canon(g.iter().fold(0u64,|x,b|(x<<(b+1))|1),n);
        for u in 0..(t+1)/2 {
            for v in 0..=t/2 {
                if u==v {continue}
                let (h,z)=(t-u,t-v);
                let (x,y)=(make([u,v,h,u,h,z]),make([u,v,h,z,u,h]));
                assert_ne!(x,y);
                assert!(out.insert((x.min(y),x.max(y))));
            }
        }
        assert_eq!(out.len() as u32,(t+1)/2*(t/2));
    }
    out
}
fn choose(n:u32,k:u32)->u64 {
    (1..=k).fold(1,|x,i|x*u64::from(n-i+1)/u64::from(i))
}
fn main(){
    let start=std::time::Instant::now();
    // Partition combinations by the last four bits, using Gosper's successor.
    let handles:Vec<_>=(0..16u64).map(|tail|thread::spawn(move||{
        let mut rows=Vec::new();
        for n in 2..=38u32 {
            for k in 1..=(n/2).min(if n<=16 {8} else {6}) {
                if k>6 && n!=2*k {continue} // supplemental balanced exclusions only
                let l=n.min(4);
                if tail>=1<<l || tail.count_ones()>k {continue}
                let b=k-tail.count_ones();
                if b>n-l {continue}
                let mut top=(1u64<<b)-1;
                let mut reps=Vec::new();
                let mut count=0u64;
                while top<(1<<(n-l)) {
                    let x=(top<<l)|tail;
                    let y=canon(x,n);
                    let r=trace(x,n);
                    assert_eq!(r,trace(y,n));
                    if x==y {reps.push((x,r))}
                    count+=1;
                    if top==0 {break}
                    let low=top & top.wrapping_neg();
                    let high=top+low;
                    top=high|(((top^high)>>2)/low);
                }
                rows.push(((n,k),count,reps));
            }
        }
        rows
    })).collect();
    let mut table=std::collections::BTreeMap::new();
    for h in handles {
        for (key,count,reps) in h.join().unwrap() {
            let row=table.entry(key).or_insert((0u64,Vec::new()));
            row.0+=count;
            row.1.extend(reps);
        }
    }
    println!("n,k,labelled,bracelets,distinct_traces,coincident_pairs,nonexchange_pairs");
    let mut total=0;
    for ((n,k),(count,reps)) in table {
        assert_eq!(count,choose(n,k));
        total+=count;
        let mut seen=HashMap::<i128,Vec<u64>>::new();
        let mut pairs=BTreeSet::new();
        for &(w,v) in &reps {
            let bucket=seen.entry(v).or_default();
            for &old in bucket.iter(){pairs.insert((w.min(old),w.max(old)));}
            bucket.push(w);
        }
        let special=pairs.iter().filter(|&&(x,y)|canon(((1<<n)-1)^x,n)!=y).count();
        if k<=6 {assert_eq!(pairs,predicted(n,k),"{n} {k}");}
        else {assert_eq!(special,0);}
        println!("{n},{k},{count},{},{},{},{special}",reps.len(),seen.len(),pairs.len());
    }
    eprintln!("workers=16 total={total} violations=0 elapsed={:?}",start.elapsed());
}

