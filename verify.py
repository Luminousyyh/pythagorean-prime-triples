"""Integer enclosures and auxiliary inequalities. Python 3, standard library."""
from fractions import Fraction as F
from itertools import product
from math import prod

M, scale = 10000, 10**18
end = 128*M//25
lower = upper = [scale if i>=M else 0 for i in range(end+1)]
cost = 0
for h in range(2,6):
    lo, hi = [0]*(end+1), [0]*(end+1)
    for j in range(h*M+1, end+1):
        i = j-M
        lo[j] = lo[j-1]+lower[i-1]//i
        hi[j] = hi[j-1]+(upper[i]+i-2)//(i-1)
        assert lo[j] <= hi[j]
    lower, upper = lo, hi
    cost += (2**(h-1)-2)*hi[end]
    print("h, scaled lower, scaled upper:",h,lo[end],hi[end])
assert scale-cost == 3666819750237528 and 1000*(scale-cost) > 3*scale
print("retained lower:", F(scale-cost,scale))
theta,u = F(25,128), F(805,1000)
checks = {
 "support":6*theta-1,
 "trace CRT":1-u-F(36,512)-F(18,1000),
 "conductor":u+theta-1,
 "density":2-u*F(12,5),
 "Bessel":F(33,200)-u*(F(3,16)+F(1,1000))-F(12,100000)-F(1,100),
 "dual":5*F(66,100)-4*u,
 "cube":3-F(7,2)*u-F(9,10000)-F(18,100),
 "balanced":F(10,3)-u-(20*F(668,1000)-2)*F(209,1000)-F(15,100),
 "trace spacing":5-8*F(58,100),
 "compression": F(18,100)*4/F(82,100),
 "minorant":F(scale-cost,scale)-F(3,1000)}
for name, val in checks.items():
    assert val > 0, (name,val)
    print(name,val)
assert 1-checks["compression"]==F(5,41)
# Boundary cases for the exact stopping rule, including repeated primes.
def factors(n):
    a = []
    for p in range(2,n+1):
        while n%p==0:
            a.append(p)
            n//=p
        if n==1: break
    return a
fac=[[]]+[factors(n) for n in range(1,501)]
cases=0
for n,z,D in product(range(1,501),(2,3,5,7,11),(2,3,5,6,7,12,35,50)):
    primes=sorted(set(p for p in fac[n] if p<=z))
    total=0
    for mask in product((0,1),repeat=len(primes)):
        d=prod(p for p,m in zip(primes,mask) if m)
        if d<D or (d//fac[d][0]<D and min(fac[n//d] or [501])>=fac[d][0]):
            total+=(-1)**sum(mask)
    assert total==int(not primes)
    cases+=1
print("prefix tests:", cases)
print("These checks do not verify the analytic estimates.")
