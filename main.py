import os,sys
from math import gcd,isqrt
SP=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251]
def is_p(n):
 # caller guarantees no prime factor <= 251
 if n<65536:return n>1
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in (2,325,9375,28178,450775,9780504,1795265022):
  a%=n
  if not a:continue
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def rho(n):
 c=1
 while True:
  y=2;r=1;q=1;g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=128
   r<<=1
  if g==n:
   g=1
   while g==1:
    ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g<n:return g
  c+=1
def fac(n,out):
 stack=[n]
 while stack:
  n=stack.pop()
  if n==1:continue
  r=isqrt(n)
  if r*r==n:stack.append(r);stack.append(r);continue
  if is_p(n):out.append(n);continue
  d=rho(n);stack.append(d);stack.append(n//d)
def solve_one(n,cache):
 v=cache.get(n)
 if v is not None:return v
 f=[];m=n
 for p in SP:
  if p*p>m:break
  while m%p==0:f.append(p);m//=p
 if m>1:fac(m,f)
 f.sort()
 s=' '.join(map(str,f));cache[n]=s;return s
def main():
 try:
  name=os.listdir('/input')[0]
  data=open('/input/'+name,'rb').read()
 except Exception:
  data=sys.stdin.buffer.read();name=None
 v=list(map(int,data.split()))
 cache={}
 ans='\n'.join(solve_one(x,cache) for x in v[1:1+v[0]])+'\n'
 if name:
  os.makedirs('/output',exist_ok=True)
  open('/output/'+name[:-3]+'.out','w').write(ans)
 else:sys.stdout.write(ans)
main()
