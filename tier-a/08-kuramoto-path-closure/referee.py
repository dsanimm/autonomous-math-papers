"""One anonymous, stdin-only assessment per invocation."""
from pathlib import Path
import sys, subprocess, hashlib
label=sys.argv[1]
i=int(label[0])
request="""Act as an independent blind mathematical referee. Use only the material below. Do not use tools, files, external searches or subagents. Test the statements skeptically, seek counterexamples, and report substantive required changes and a verdict ACCEPT, MINOR, MAJOR or REJECT, in under 400 words. Judge the supplied mathematical argument on its merits. Do not assume priority. """
brief="""Sharp robust multiplicity for closing a Kuramoto path. Unit edges on an m-edge path with flows f, |f_i|<=r<1, injections their divergence, closing edge weight b>=1 directed consistently. Count equilibria modulo rotation with all principal angle differences strictly inside (-pi/2,pi/2). By conservation and integration this counts multiples 2pi Z strictly between L=H(-d) and U=H(e), H(t)=asin(t/b)+sum asin(f_i+t), d=min(b,1+min f), e=min(b,1-max f). Strictly increasing H. Thus each has positive weighted Laplacian on relative phases.
For every p>=1 integer, m>=6p, q=m-2, delta=0 (p even), pi (p odd), C(h)=acos(1-2h)+asin(h/b), B(h)=pi p-C(h), h=1-r. Uniform guarantee of >=p equilibria iff h>h*, unique root h=cos(delta/q) sin(B(h)/q) with B>=0. RHS decreasing to nonpositive residual by h=1 or B=0, positive at zero.
Proof: fewer implies [L,U] inside [D-p pi,D+p pi] for D=(2k+p)pi, WLOG D>=delta by signs. If d or e equals b width>2pi p since every path term increases by >=pi/3 (sine argument increment >=1). Thus path edges attain endpoints. Remove a min and max index (distinct, also possible for constant path). Their and closing edge contributions at endpoints are -acos(1-d-e)-asin(d/b) and acos(1-d-e)+asin(e/b), bounded by -C and C outward. Means a,c of remaining lower,upper angles obey a>=(D-B)/q, c<=(D+B)/q, hence B>0. Map x to asin(sin x+d+e), strictly convex by second derivative (d+e)(1+sin x(sin x+d+e))/cos^3(output) on interior, continuous on domain. Jensen gives 2h<=d+e<=sin c - sin a. Maximum possible sine difference under the angle bounds occurs at D=delta: sin(min(pi/2,(D+B)/q))-sin((D-B)/q) strictly decreases for feasible D>=0, via product formula before clipping, monotonicity after. No clipping at delta as q>=2(p+1). Thus h<=RHS. Equality forces d=e=h, D=delta, both angular means tight, all q interior flows equal. Conversely at root take -r,r and q copies of sin(delta/q)cos(B/q); these satisfy the flow bounds since asin(f+-h)=(delta+-B)/q. Interval exactly the gap endpoints, p-1 windings. All equality cases up to permutation and signs. Same witness works in any larger box.
p=1, m=2 always succeeds. For 3<=m<=5 first failure at root (m-1) asin(1-2h)=pi/2+asin(h/b), h in (0,1/3). WLOG failure requires L>=0, so d<1, one saturated path minimum, all other lower arguments <=1-2h. Thus root necessary as upper bound on h. Equality forces one -r, rest r. This gives L=0,U=(m-1)pi/2-asin(1-2h)+asin(h/b)<2pi since root h<1/3. Please check proof, classification, and all domains."""
data=brief if i==1 else Path('paper.tex').read_text(encoding='utf-8-sig')+'\nVerifier:\n'+Path('dumb_verifier.py').read_text(encoding='utf-8-sig')+'\n'+Path('certificate.json').read_text()
if i==3: data+='\nGrid code and outputs:\n'+'\n'.join(Path(f).read_text(encoding='utf-8-sig') for f in ['grid_check.py','grid_check.json','search.csv'])
if label=='3b': data+='\nLocal replay output (for independent inspection):\n'+Path('timing.json').read_text()
cmd=['codex.cmd','exec','--skip-git-repo-check','--ephemeral','-m','gpt-6.3-astra','-c','model_reasoning_effort="high"','-']
Path('.build').mkdir(exist_ok=True)
p=subprocess.run(cmd,input=request+'\n'+data,text=True,encoding='utf8',capture_output=True,cwd='.build')
meta='\n'.join(x for x in p.stderr.splitlines() if x.startswith(('model:', 'reasoning effort:', 'session id:', 'ERROR','error:','exec')))
if p.returncode or not p.stdout.strip():
    print(p.stderr[-1500:]); sys.exit(1)
Path(f".build/round{label}.txt").write_text(meta+'\n\n'+p.stdout,encoding='utf8')
print(meta,p.stdout)
