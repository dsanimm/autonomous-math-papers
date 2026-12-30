"""Signs of the published coefficient (5.11) for all p=2..n at one depth; needs about 100 digits at n=32.
As a script: count sign changes on a depth grid, usage signs.py part parts"""
import sys
import mpmath as mp, stokes_beta as S
def all_signs(h, n):
    """signs of the exact coefficient (5.11) for p=2..n"""
    H = mp.mpf(h); a, P = S.top_coeffs(n, H); c = mp.sqrt(mp.tanh(H)); out = {}
    for p in range(2, n+1):
        f = S.phi(p, H); E = [mp.tanh(H*(f+j)) for j in range(p+1)]
        O = [mp.sqrt((f+j)*E[j]) for j in range(p+1)]; t = [mp.sqrt((f+j)/E[j]) for j in range(p+1)]
        am = [(None, mp.mpf(1))]                       # am[j] = (amp +, amp -)
        def tot(j, s): 
            x = a[j]-P[j]*(-t[0]+s*t[j])
            return x+mp.fsum(am[i][0]*(a[j-i]-P[j-i]*(t[i]+s*t[j]))+am[i][1]*(a[j-i]-P[j-i]*(-t[i]+s*t[j])) for i in range(1, j))
        for j in range(1, p): am.append(tuple(s*O[j]/(4*(c*j-s*O[j]-O[0]))*tot(j, s) for s in (1, -1)))
        out[p] = mp.sign(tot(p, 1))
    return out

if __name__ == '__main__':
    mp.mp.dps = 80; k, m = int(sys.argv[1]), int(sys.argv[2]); n = 20; G = 150
    for i in range(k, G+1, m):
        h = mp.mpf('0.05')+mp.mpf('2.05')*i/G; r = all_signs(h, n)
        print(i, ''.join('+' if r[p] > 0 else '-' for p in range(2, n+1)), flush=True)
