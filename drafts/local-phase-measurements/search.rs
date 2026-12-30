use std::thread;
const N:usize=13;
const R:usize=6;
const SIZE:usize=(N+1)*(N+1)*R;
fn slot(m:usize,s:usize,r:usize)->usize{(m*(N+1)+s)*R+r-1}
fn intensity(a:i32,b:i32,c:i32,d:i32)->[i32;2]{
    [(a+c).pow(2)+(b+d).pow(2),(a-d).pow(2)+(b+c).pow(2)]
}
fn main(){
    let mut cost=[[0u16;4];4];
    let points=[(0,0),(1,0),(1,1),(0,1)];
    for (i,&(a,b)) in points.iter().enumerate(){
        for (j,&(c,d)) in points.iter().enumerate(){
            let x=intensity(a,b,c,d);
            let y=intensity(a,-b,c,-d);
            cost[i][j]=(x[0]!=y[0]) as u16+(x[1]!=y[1]) as u16;
            assert_eq!(cost[i][j],(i*j!=0 && i!=j) as u16);
        }
    }
    let jobs:Vec<_>=(0..16).map(|worker|thread::spawn(move||{
        let mut minima=[u16::MAX;SIZE];
        let mut eligible=0u64;
        for word in ((worker as usize)..(1<<(2*N))).step_by(16){
            let mut freq=[0;4];
            let mut x=[0;2*N];
            for i in 0..N{
                let v=(word>>(2*i))&3;
                freq[v]+=1;
                x[i]=v; x[i+N]=v;
            }
            let m=N-freq[0];
            let s=m-*freq[1..].iter().max().unwrap();
            if s==0 {continue}
            eligible+=1;
            let (mut flat,mut ramp)=(0,0);
            for r in 1..=R{
                for i in 0..N {flat+=cost[x[i]][x[i+r]];}
                ramp+=flat;
                let k=slot(m,s,r);
                minima[k]=minima[k].min(ramp);
            }
        }
        (eligible,minima)
    })).collect();
    let mut best=[u16::MAX;SIZE];
    let mut total=0;
    for j in jobs{
        let (e,b)=j.join().unwrap(); total+=e;
        for k in 0..SIZE{best[k]=best[k].min(b[k]);}
    }
    let (mut tested,mut sharp,mut strict,mut violations)=(0,0,0,0);
    for m in 2..=N{
        let z=N-m;
        for s in 1..=m-m.div_ceil(3){
            let cap=m-s;
            let q=m.div_ceil(cap);
            let l=m-(q-1)*cap;
            for r in 1..=R{
                let val=(s..m).map(|a|best[slot(m,a,r)]).min().unwrap() as i32;
                assert!(val<65535);
                let mut lower=0;
                let mut f=0;
                for d in 1..=r{
                    let w=(r+1-d) as i32;
                    let e=|a:usize|(a.saturating_sub(d)+(a+d).saturating_sub(N)) as i32;
                    lower+=w*(N as i32-2*z as i32-(q-1) as i32*e(cap)-e(l));
                    f+=w*(s.min(d.saturating_sub(z/2))+s.min(d.saturating_sub(z.div_ceil(2)))) as i32;
                }
                let fit=z<=1 || (z-1)*r.div_ceil(cap)+r.saturating_sub(l).div_ceil(cap)<=q-1;
                tested+=1;
                if fit{sharp+=1;}else{strict+=1;}
                if val<lower || (val==lower)!=fit || (2*s<=m && val!=f){violations+=1;}
            }
        }
    }
    println!(r#"{{"n":13,"workers":16,"words":{},"positive_distance_pairs":{},"cells":{},"packing_equal":{},"packing_strict":{},"violations":{}}}"#,1u64<<(2*N),total,tested,sharp,strict,violations);
    assert_eq!(violations,0);
}
