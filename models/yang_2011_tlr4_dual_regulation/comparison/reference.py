"""Independent direct balances for the Yang 2011 reconstruction.

These equations are checked against the two reaction exports. No solver or
species ordering is imported from either export. Time is measured in hours.
"""
import numpy as np
from scipy.integrate import solve_ivp

STATES = ('LPS R LPSR mRNA_R IKK NFkBn mRNA_IkBa IkBa P A E F Rm RF FR FR_N '
          'EPI REPI EPIR cAMP IRAK mRNA_IRAKM IRAKM PI3K Akt').split()
BASAL = [0,1,0,1,0,0,1,0,1,1,1,1,25.8,540.7,0,0,1,1,0,1,0,1,0,0,0]
SCALE = 1.7400938771705472


def balances(t, y, mode, loss_factor):
    (l, r, lr, mr, k, n, mi, i, p, a, e, f, rm, g, fg, fn, ep, re, er,
     c, irak, mm, m, pi, akt) = y
    upstream = {'self': k, 'complex': lr}.get(mode, irak)
    binding = 0.00329 * (f-1) * g
    adr = 3.005 * (1 + 0.845*ep) * re
    return [
        l*(4.5*(1-l)-6.79),
        0.02*(mr-r) + 0.04*lr - 3*l*r,
        3*l*r - 5.04*lr,
        0.09*(1+1.74*p) - 0.25*mr,
        5*upstream/(1+i) - 2.24*k + p*k*k/(1+k*k),
        16.29*k*(1-n)/(1+i) - 1.18*n*i,
        0.46*(1+13.27*n) - 0.4634*mi,
        1.4*(mi*(1+0.403*akt)-1) - 0.87*(1+k)*(1-n)*i,
        0.03*(1+29.75*n)*(1+9.05*e)/a - 0.33*p,
        0.461*(1+0.145*c)*(1+0.534*e)*(1+0.401*fn/SCALE) - 0.809*a,
        0.08*(1+2.216*p)/a - 0.28*e,
        0.842*(1+0.256*p) - 1.058*f,
        2.9*(26.2/(26.2+fn) - rm/25.8),
        0.0572*(540.7*rm/25.8-g) + 0.49*0.57*fn - binding,
        binding - 0.63*fg,
        0.63*fg - 0.57*fn,
        5.921*(1+0.231*p) - 7.286*ep,
        11.011 - adr - 5.465*re,
        adr - 5.546*(er+1),
        ((1+er)**5.509-c)/0.053,
        5*lr/(1+m) - 3.1568*irak,
        0 if mode == 'clamp' else 0.901*(1+27.9706*akt)/(1+0.2709*p)-0.7089*mm,
        0 if mode in ('clamp', 'protein') else 1.1571*(mm-1)-0.0499*m,
        16.822*lr - loss_factor*0.6506*pi,
        (pi-akt)/0.6475
    ]


def integrate(times, initial, delay, second, mode, loss_factor):
    """Restart at the input, keeping the sample on the right of the jump."""
    y = np.array(BASAL, dtype=float)
    y[0] = initial
    if mode == 'clamp':
        y[21] = 0
    out = np.empty((len(times), len(STATES)))
    events = [(delay, second)] if second else []
    start = 0
    for stop, jump in events + [(times[-1], 0)]:
        if stop > start:
            q = solve_ivp(balances, (start, stop), y, args=(mode, loss_factor),
                          method='DOP853', rtol=1e-10, atol=1e-12, max_step=.1,
                          dense_output=True)
            if not q.success:
                raise RuntimeError(q.message)
            use = (times >= start) & (times <= stop)
            out[use] = q.sol(times[use]).T
            y = q.y[:, -1].copy()
        y[0] += jump
        start = stop
    return out
