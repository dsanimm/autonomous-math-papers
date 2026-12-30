"""One-sided Stokes data at depth h in the variable s=-tau; gamma=1/alpha=b/(1-c^2 Q b), b=1/A(rho z)."""
import mpmath as mp
def mul(a,b,n): return [mp.fdot(a[:k+1],b[k::-1]) for k in range(n+1)]
def inv(a,n):
    r=[1/a[0]]
    for k in range(1,n+1): r.append(-mp.fdot(a[1:k+1],r[k-1::-1])/a[0])
    return r
def wave(h,n):
    """A_k (A=1+Ky+theta y), y_k in the variable z"""
    c2=mp.tanh(h); r=mp.exp(-2*h)
    A=[mp.mpf(1)]; a=[mp.mpf(1)]; q=[mp.mpf(1)]; P=[mp.mpf(1)]  # P=A*a
    for k in range(1,n+1):
        rk=r**k
        # f: A_k, a_k=rk f, y_k=(1-rk) f/(2k), q_k=-(1-rk) f/(k c2);  sum q*P=0
        t=mp.fsum(A[i]*a[k-i] for i in range(1,k))
        rest=t+mp.fsum(q[i]*P[k-i] for i in range(1,k))
        lin=1+rk-(1-rk)/(k*c2)
        if k==1: f=2*mp.mpf(1)/2/(1-r)       # y_1=1/2
        else: f=-rest/lin
        A.append(f); a.append(rk*f); q.append(-(1-rk)*f/(k*c2)); P.append((1+rk)*f+t)
    return A,q
def series(h,n):
    """coefficients in s=-tau of b and gamma, up to order n"""
    h=mp.mpf(h); c2=mp.tanh(h); r=mp.exp(-2*h)
    A,q=wave(h,n)
    iq=inv(q,n); g=[0]+[iq[k]/k for k in range(1,n+1)]
    e=[mp.mpf(1)]
    for k in range(1,n+1): e.append(mp.fsum(i*g[i]*e[k-i] for i in range(1,k+1))/k)
    # tau=z*e(z); invert by Lagrange: [tau^k] f(z) = 1/k [z^{k-1}] f'(z) e^{-k}
    B=inv([A[k]*r**k for k in range(n+1)],n); ie=inv(e,n)
    b=[mp.mpf(1)]; pw=[mp.mpf(1)]+[mp.mpf(0)]*n
    for k in range(1,n+1):
        pw=mul(pw,ie,n)
        b.append(mp.fsum(i*B[i]*pw[k-i] for i in range(1,k+1))/k*(-1)**k)
    den=[-c2*k*b[k] for k in range(n+1)]; den[0]=mp.mpf(1)
    return b,mul(b,inv(den,n),n)
def beta_local(p,h,gam):
    """beta with tanh(h(phi+j)) replaced by 1"""
    c=mp.sqrt(mp.tanh(h)); sf=(p*c-1/c)/2; S=[c*j-sf for j in range(p+1)]
    u=[S[0]]
    for j in range(1,p): u.append(S[j]**2/(c*c*j*(p-j))*mp.fsum(gam[j-i]*u[i] for i in range(j)))
    th=S[p]*mp.fsum(gam[p-i]*u[i] for i in range(p))
    return (-1)**p*th/(2*mp.sqrt(-S[0]*S[p]))
