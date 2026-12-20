"""Exact finite controls for Section 6 and the cubic example."""
from fractions import Fraction as F
from collections import defaultdict
from math import comb

def stratify(law, slots):
    # Enumerate changes in the quantile bins as the common offset varies.
    jumps, edges, c = [], {F(0), F(1)}, F(0)
    for x, mass in sorted(law.items()):
        c += mass
        jumps.append((c, x))
        edges.add((slots*c) % 1)
    assert c == 1
    edges = sorted(edges)
    for a, b in zip(edges, edges[1:]):
        points = [next(x for c,x in jumps if c > (i+(a+b)/2)/slots)
                  for i in range(slots)]
        yield b-a, points

def block(n, cap, slots, rho):
    law = {2*i-n:F(comb(n,i),2**n) for i in range(n+1)}
    high, low, need = {}, {}, rho
    for x in sorted(law, reverse=True):
        take = min(need, law[x]) if abs(x)<=cap else F(0)
        if take:
            high[x] = take/rho
        if take < law[x]:
            low[x] = (law[x]-take)/(1-rho)
        need -= take
    assert need == 0
    check = defaultdict(F)
    counts = 0
    means = []
    for weight,dist in [(rho,high),(1-rho,low)]:
        mean = sum(x*p for x,p in dist.items())*slots
        means.append(mean)
        q = sum((p for x,p in dist.items() if abs(x)>cap),F(0))
        assert slots*q/2 < 1
        tail = [(1-slots*q/2,[])]
        tail += [(slots*p,[x,-x]) for x,p in dist.items() if x>cap]
        bounded = {x:p/(1-q) for x,p in dist.items() if abs(x)<=cap}
        err = F(0)
        for outprob,pair in tail:
            for prob,main in stratify(bounded, slots-len(pair)):
                draw = pair+main
                mass = outprob*prob
                correction = mean-sum(draw)
                assert abs(correction)<=4*cap
                err += mass*correction
                for x in draw:
                    check[x] += weight*mass/slots
                counts += 1
        assert err == 0
    assert dict(check) == law and rho*means[0]+(1-rho)*means[1] == 0
    return counts

cases = [block(n,cap,s,rho) for n,cap in [(12,8),(20,12),(30,14)]
         for s in [5,13,31] for rho in [F(1,11),F(3,50),F(1,100)]]
print('Stratified models:',len(cases),'exact conditional configurations:',sum(cases))
print('Marginal reconstruction, correction bound and centering passed.')
for a in range(1,20):
    for b in range(1,20):
        u = list(range(a+b))
        v = [(x+a)%(a+b) for x in u]
        assert sorted(v)==u
        diffs = [y-x for x,y in zip(u,v)]
        assert diffs.count(a)==b and diffs.count(-b)==a
print('Uniform rotations: 361 exact tables passed.')
for j in range(2,26):
    k = j*j
    rho = F(1,j**9)
    jump = F(1,j)
    count = k**5-k**4
    var = count*jump**2*rho*(1-rho)
    third = count*jump**3*rho*(1-rho)*(1-2*rho)
    assert 0<var<1 and third*k==(1-F(1,k))*(1-rho)*(1-2*rho)
    assert k**4 * F(1,k**4)*(1-var)+var == 1
print('Third-moment escape: 24 exact variance and skewness controls passed.')

# Exact integer and rational checks of Section 9 for sampled moment orders.
ncheck = 0
for p in range(3,31):
    assert p**p < 2**p * (p-1)**(p-1)
    assert p**2 > 4*(p-1)
    for i in range(1,20):
        a = 1+F(i,20)*(p-2)
        b = a/(p-1)
        h = (1-b)/(a-b)
        assert 0 < b < 1 < a and 0 < h*a < 1
        assert h*a+(1-h)*b == 1
        x2 = (1+a)**2/(4*a)
        assert x2 > 1
        tp = (p**(2*p)*a**p)/(2**(2*p-4)*(p-1)**(2*p-2)*(1+a)**4)
        assert x2**(p-2) > tp
        assert (a+b)**(2*p)/(4*a)**p == tp*x2**2*b**2
        assert p*(1+a) > 4*a
        ncheck += 1
print('Unequal-side comparison: exact rational checks passed for',ncheck,'interior points.')
