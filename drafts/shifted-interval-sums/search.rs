use std::collections::BTreeMap;
use std::thread;
type Table=BTreeMap<(usize,usize,usize,usize,usize),(usize,usize)>;
fn worker(id:u32)->(Table,usize,usize,usize){
    let mut table=Table::new();
    let (mut sets,mut tests,mut beyond)=(0,0,0);
    for k in 5..=27usize {
        let full=(1u32<<(k+1))-1;
        for raw in ((id+1)..(1u32<<(k-3))).step_by(16){
            let holes=raw<<2;
            let t=holes.count_ones() as usize;
            if 2*t+2>k {continue}
            sets+=1;
            let a=full^holes;
            let bmax=(holes.trailing_zeros() as usize-1).min(k-(31-holes.leading_zeros() as usize)-1).min(k-2*t-1);
            let mut gaps=[0usize;14];
            let (mut l,mut n,mut rest)=(0,0,holes);
            while rest>0 {
                rest>>=rest.trailing_zeros();
                let width=rest.trailing_ones() as usize;
                gaps[n]=width;n+=1;l=l.max(width);
                rest>>=width;
            }
            // Compute complete jA, with no fringe or genus shortcut.
            let mut bits=[0u64;7];bits[0]=a as u64;
            let mut profile=[0usize;15];profile[1]=t;
            let mut low=[0usize;15];
            for j in 2..=l+1 {
                let mut next=bits;
                let mut terms=a-1;
                while terms!=0 {
                    let s=terms.trailing_zeros();terms&=terms-1;
                    for i in 0..=((j-1)*k/64){
                        next[i]|=bits[i]<<s;
                        next[i+1]|=bits[i]>>(64-s);
                    }
                }
                bits=next;
                profile[j]=j*k+1-bits.iter().map(|x|x.count_ones() as usize).sum::<usize>();
                low[j]=((!bits[0])&((1u64<<k)-1)).count_ones() as usize;
                if profile[j]==0 {break}
            }
            if low[3]>0 {beyond+=1}
            for b in 1..=bmax {
                let mut total=t;
                for j in 2..=l+1 {
                    tests+=1;
                    let strip=(j-1)*b;
                    let cap:usize=gaps[..n].iter().map(|x|x.saturating_sub(strip)).sum();
                    assert!(profile[j]<=cap,"k={k} A={a} b={b} j={j}");
                    let row=table.entry((k,b,t,l,j)).or_default();
                    row.0=row.0.max(profile[j]);
                    row.1=row.1.max(total+low[j]); // q=j-1 (include q=1 as a diagnostic)
                    total+=profile[j];
                }
            }
        }
    }
    (table,sets,tests,beyond)
}
fn main(){
    let jobs:Vec<_>=(0..16).map(|id|thread::spawn(move||worker(id))).collect();
    let mut table=Table::new();
    let (mut sets,mut tests,mut beyond)=(0,0,0);
    for job in jobs {
        let (rows,s,h,x)=job.join().unwrap();
        sets+=s;tests+=h;beyond+=x;
        for (key,(m,g)) in rows{
            let row=table.entry(key).or_default();
            row.0=row.0.max(m);row.1=row.1.max(g);
        }
    }
    eprintln!("workers=16 distinct_sets={sets} run_bounds={tests} sets_with_low_3A_holes={beyond} extrema_rows={}",table.len());
    println!("k,b,t,L,j,max_missing,max_prefix_plus_last_low");
    for ((k,b,t,l,j),(m,g)) in table{
        println!("{k},{b},{t},{l},{j},{m},{g}");
        let f=|h:usize| t/l*l.saturating_sub(h*b)+(t%l).saturating_sub(h*b);
        assert_eq!(m,f(j-1));
        assert_eq!(g,(0..j).map(f).sum::<usize>());
    }
    eprintln!("violations=0");
}
