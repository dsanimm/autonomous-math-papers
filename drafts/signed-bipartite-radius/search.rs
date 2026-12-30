use std::thread;
type I=i64;
fn sign(x:I,y:I,b:I)->I {
    if b==0 || y==0 {return x.signum()}
    if x.signum()==y.signum() || x==0 {return y.signum()}
    (x*x-b*y*y).signum()*x.signum()
}
fn test(c:[I;8],n:I)->(usize,bool) {
    // Row switching by each of the eight projective signs.
    let mut f=2*n;
    for r in 0usize..8 {
        let mut cost=0;
        for j in 0usize..8 {
            let k=(r^j).count_ones() as I;
            cost+=c[j]*k.min(4-k);
        }
        f=f.min(cost);
    }
    let d=n-f;
    let (a,b)=if d>0 {(4*(f/4)+2*(d+1)-n,4*((d-1)*(d-1)+d*(f%4)))}
        else if n%4==0 && d%2!=0 {(0,12)} else {((4-n%4)%4,0)};
    // Off-diagonals of BB' - nI in order 01,02,03,12,13,23.
    let corr=|mask:usize| ->I {(0usize..8).map(|j|if (j&mask).count_ones()%2==0 {c[j]} else {-c[j]}).sum()};
    let (u,v,w,x,y,z)=(corr(1),corr(2),corr(4),corr(3),corr(5),corr(6));
    let p=u*u+v*v+w*w+x*x+y*y+z*z;
    let q=2*(u*v*x+u*w*y+v*w*z+x*y*z);
    let h=u*z; let i=v*y; let j=w*x;
    let det=h*h+i*i+j*j-2*(h*i+i*j+h*j);
    // Coefficients in descending order after translation by a+sqrt(b).
    let m=a*a+b;
    let s=[sign(4*a,4,b),sign(6*m-p,12*a,b),
        sign(4*a*(a*a+3*b)-2*p*a-q,4*(3*a*a+b)-2*p,b),
        sign(m*m+4*a*a*b-p*m-q*a+det,4*a*m-2*p*a-q,b)];
    assert!(!s.iter().all(|&z|z>0),"{:?} {}",c,f);
    (f as usize,s[3]==0 && s.iter().all(|&z|z>=0))
}
fn enumerate(c:&mut [I;8],k:usize,left:I,n:I,out:&mut [[u64;2]]) {
    if k==7 {c[k]=left; let (f,eq)=test(*c,n);out[f][0]+=1;out[f][1]+=eq as u64;}
    else {for i in 0..=left {c[k]=i;enumerate(c,k+1,left-i,n,out)}}
}
fn main(){
    const N:usize=32;
    let jobs:Vec<_>=(0..16).map(|id|thread::spawn(move||{
        let mut out=[[[0u64;2];2*N+1];N+1];
        for n in 4..=N {
            for i in 0..=n {for j in 0..=n-i {
                if (n+5*i+j)%16!=id {continue}
                let mut c=[0;8];c[0]=i as I;c[1]=j as I;
                enumerate(&mut c,2,(n-i-j) as I,n as I,&mut out[n]);
            }}
        }
        out
    })).collect();
    let mut total=[[[0u64;2];2*N+1];N+1];
    for t in jobs {let v=t.join().unwrap();for n in 4..=N {for f in 0..=2*n {for k in 0..2 {total[n][f][k]+=v[n][f][k]}}}}
    println!("n,f,counts,minimizers");
    for n in 4..=N {for f in 0..=2*n {
        let [m,e]=total[n][f];let l=5*n as I-4*f as I;
        let feasible=f<n || (l>=2 || (l==0 && (f-n)%2==0));
        assert_eq!(m>0,feasible);assert_eq!(e>0,feasible);
        if m>0 {println!("{n},{f},{m},{e}")}
    }}
}
