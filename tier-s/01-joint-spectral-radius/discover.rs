use std::thread;
use std::sync::{Arc,Barrier};

fn binom(n: usize,h:usize)->u128 {
    if n<h {return 0}
    (1..=h).fold(1, |v,i| v*(n+1-i) as u128/i as u128)
}
#[derive(Default)]
struct Best { score:u128, count:u64, winners:u64, gaps:Vec<usize> }
fn explore(left:usize,s:usize,h:usize,w:u128,gaps:&mut Vec<usize>,best:&mut Best){
    let lo=if s==1 {left} else {0};
    for k in lo..=left {
        let score=w.checked_mul(binom(k,h)).unwrap();
        gaps.push(k);
        if s>1 {explore(left-k,s-1,h,score,gaps,best)}
        else {
            best.count+=1;
            if best.count==1 || score>best.score {
                best.score=score;best.gaps=gaps.clone();best.winners=1;
            } else if score==best.score {best.winners+=1}
        }
        gaps.pop();
    }
}
fn main(){
    let barrier=Arc::new(Barrier::new(16));
    let jobs:Vec<_>=(0..16).map(|i|{
        let gate=barrier.clone();
        thread::spawn(move||{
            let h=1+i/4;let s=1+i%4;
            gate.wait();
            (s..=96).map(|t|{
                let mut b=Best::default();
                explore(t-s,s,h,1,&mut vec![],&mut b);
                format!("{h},{s},{t},{},{},{},{}",b.count,b.score,b.winners,b.gaps.iter().map(|k|k.to_string()).collect::<Vec<_>>().join(" "))
            }).collect::<Vec<_>>()
        })
    }).collect();
    println!("h,s,total,count,score,winners,gaps");
    for j in jobs {for row in j.join().unwrap(){println!("{}",row)}}
}
