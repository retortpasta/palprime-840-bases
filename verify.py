from math import gcd, isqrt, prod
p=1042014855584102401
fs={2:11,3:3,5:2,7:1,11:1,13:1,17:1,37:1,59:1,103:1,197:1}
assert prod(q**e for q,e in fs.items())==p-1
def digits(n,b):
 t=[]
 while n:
  n,d=divmod(n,b); t.append(d)
 return t
assert str(p)==str(p)[::-1]
assert all(all(q%i for i in range(2,isqrt(q)+1)) for q in fs)
assert pow(47,p-1,p)==1
assert all(gcd(pow(47,(p-1)//q,p)-1,p)==1 for q in fs)
small=set()
def divisors(f):
 out=[1]
 for q,e in f.items():out=[b*q**j for b in out for j in range(e+1)]
 return out
for b in divisors(fs):
 c=(p-1)//b-b
 if 0<=c<b:small.add(b)
assert len(small)==836
extras={1536595:[441321,758269,441321],1646520:[384361,838157,384361],53146627:[368,48456843,368]}
for b,w in extras.items():assert digits(p,b)==w and b not in small
assert 10 not in small
with open("bases.txt") as f: published=list(map(int,f))
assert len(published)==840 and published==sorted(small|set(extras)|{10})
print("Lucas certificate stands; all 840 distinct bases directly verified")
