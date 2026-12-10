import sympy as s
from math import isqrt
from itertools import product
M=720720
for L in (17,19):
 h=(L+1)//2; t=h//2
 w=[10**(L-1-i)+(10**i if 2*i!=L-1 else 0) for i in range(h)]
 D={}
 def dec(ds,cs): return sum(a*b for a,b in zip(ds,cs))
 for zs in product(range(10),repeat=h-t):
  v=dec(zs,w[t:]); D.setdefault(v%M,[]).append(v)
 best=227; c=0
 for top in product((1,3,7,9),*([range(10)]*(t-1))):
  u=dec(top,w[:t])
  for v in D.get((1-u)%M,[]):
   p=u+v
   if not s.isprime(p): continue
   c+=1
   fs=s.factorint(p-1)
   count=1+sum(0<=((p-1)//b-b)<b for b in s.divisors(p-1) if b>10)
   if count>best: best=count; print(L,p,count,fs,flush=True)
 print('tested primes',c,flush=True)
