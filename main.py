import json,os
# Checkers engine: negamax alpha-beta + quiescence (captures forced),
# transposition table, PST eval (man 100/king 170), shared 20000-node
# budget per move via iterative deepening; fixed node count, never a
# clock, so live and replay reproduce moves exactly. Pure stdlib.
from urllib.request import Request,urlopen
U=os.environ['MAKEFUN_ENV_URL']
def P(p,b):
 r=Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with urlopen(r)as x:return json.load(x)
A=[1,1,-1,-1];F=[-1,1,-1,1]
def I(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
S=[];J=[]
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4)%2;S.append([I(r+A[d],f+F[d])for d in range(4)]);J.append([I(r+2*A[d],f+2*F[d])for d in range(4)])
def D(p):return range(4)if abs(p)==2 else range(2)if p>0 else range(2,4)
def C(b,d,s,p,t,c,o):
 f=0
 for x in D(p):
  m=S[s][x];l=J[s][x]
  if m<0 or l<0:continue
  q=b[m]
  if q==0 or q*d>0 or b[l]:continue
  f=1;b[m]=0;b[s]=0;b[l]=p
  if abs(p)==1 and(d>0 and l>=28 or d<0 and l<4):o.append((t+(l,),c+(m,)))
  else:C(b,d,l,p,t+(l,),c+(m,),o)
  b[m]=q;b[s]=p;b[l]=0
 if not f and len(t)>1:o.append((t,c))
def G(b,d):
 o=[]
 for s,p in enumerate(b):
  if p*d>0:C(b,d,s,p,(s,),(),o)
 if o:return o
 m=[]
 for s,p in enumerate(b):
  if p*d<=0:continue
  for x in D(p):
   l=S[s][x]
   if l>=0 and not b[l]:m.append(((s,l),()))
 return m
def M(b,v,d):
 t,c=v;p=b[t[0]];k=[(m,b[m])for m in c];b[t[0]]=0
 for m in c:b[m]=0
 q=p
 if abs(p)==1 and(d>0 and t[-1]>=28 or d<0 and t[-1]<4):q=2*d
 b[t[-1]]=q;return(p,k)
def N(b,v,u):
 t,c=v;p,k=u;b[t[-1]]=0
 for m,q in k:b[m]=q
 b[t[0]]=p
MP=(6,6,6,6,2,2,2,2,4,4,4,4,8,8,8,8,12,12,12,12,16,16,16,16,20,20,20,20,24,24,24,24)
KP=(0,0,0,0,1,1,1,1,1,2,2,1,2,2,2,2,2,2,2,2,1,2,2,1,1,1,1,1,0,0,0,0)
def E(b,d):
 s=0
 for i,p in enumerate(b):
  if p:
   v=(100+MP[i if p>0 else 31-i])if abs(p)==1 else 170+KP[i]
   s+=v if p*d>0 else -v
 return s
V=[0];B=20000;T={};Z=100000;Y=10**9
class H(Exception):pass
def O(b,m,y,t):
 def k(v):
  if v==t:return 100000
  a,c=v
  if c:
   z=0
   for x in c:z+=300 if abs(b[x])==2 else 100
   return 10000+100*len(c)+z
  p=b[a[0]]
  return MP[a[-1]if p>0 else 31-a[-1]]-MP[a[0]if p>0 else 31-a[0]] if abs(p)==1 else 0
 return sorted(m,key=k,reverse=True)
def R(b,d,e,a,f,y,n,q):
 V[0]+=1
 if V[0]>B:raise H
 if n>=40:return 0
 t=None;K=None
 if e>0:
  K=(tuple(b),d);w=T.get(K)
  if w and w[0]>=e:
   _,s,g,m=w
   if g==0:return s
   if g==1 and s>=f:return s
   if g==2 and s<=a:return s
   t=m
  elif w:t=w[3]
 m=G(b,d)
 if not m:return -Z+y
 if q>=400:return 0
 if e<=0:
  if not m[0][1]:return E(b,d)
  s=-Y
  for v in m:
   u=M(b,v,d);x=-R(b,-d,0,-f,-a,y+1,0,q+1);N(b,v,u)
   if x>s:s=x
   if s>a:a=s
   if a>=f:break
  return s
 m=O(b,m,y,t);s=-Y;z=None;o=a
 for v in m:
  u=M(b,v,d);x=-R(b,-d,e-1,-f,-a,y+1,0 if v[1]else n+1,q+1);N(b,v,u)
  if x>s:s=x;z=v
  if s>a:a=s
  if a>=f:break
 if len(T)>200000:T.clear()
 T[K]=(e,s,1 if s>=f else 2 if s<=o else 0,z)
 return s
def Q(s):return(int(s[1])-1)*4+(ord(s[0])-97)//2
def W(b,t):
 a=tuple(Q(t[i:i+2])for i in range(0,len(t),2));c=[]
 for x,y in zip(a,a[1:]):
  if abs(x//4-y//4)==2:
   for k in range(4):
    if J[x][k]==y:c.append(S[x][k]);break
 return(a,tuple(c))
def X(p):
 z=p.split()[0];return[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c]for c in z]
def L(b,d,l,n,q):
 if len(l)==1:return l[0]
 v=[W(b,t)for t in l];h=l[0];V[0]=0
 for e in range(1,40):
  try:
   c=None;a=-Y
   for w,t in zip(v,l):
    u=M(b,w,d);x=-R(b,-d,e-1,-Y,-a,1,0 if w[1]else n+1,q+1);N(b,w,u)
    if x>a:a=x;c=t
   h=c
  except H:break
 return h
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  p=g['position'].split();b=X(g['position']);g=P('/move',{'game':g['game'],'move':L(b,1 if p[1]=='b' else -1,g['legal_moves'],int(p[2]),g['plies'])})
