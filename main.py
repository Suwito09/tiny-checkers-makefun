import json,os,urllib.request as r
U=os.environ["MAKEFUN_ENV_URL"]
M=[ord(c)-49 for c in "09591110266358847;;8<??;@AAA1110"]
K=[ord(c)-55 for c in "17:47=:47=@:=C@::@C=:@=74:=74:71"]
B=(-1,1,-1,1);A=(1,1,-1,-1);S=[-1]*128
for q in range(32):
 r_,f=q//4,(q&3)*2+q//4%2
 for d in range(4):
  a=r_+A[d];b=f+B[d]
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*4+(b-a%2)//2
J=[S[S[i]*4+i%4]if S[i]>=0 else-1 for i in range(128)]
C=(15<<28,15)
def j(q,g,F,L,o,t,T,p,W,O):
 a=0
 for d in range(F,L+1):
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  m=S[q*4+d]
  if not t>>m&1:continue
  a=1;x=T|1<<m
  if not g and W>>l&1:O.append((p+(l,),x))
  else:j(l,g,F,L,o&~(1<<m),t&~(1<<m),x,p+(l,),W,O)
 if not a and T:O.append((p,T))
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;f=0 if s==0 else 2;O=[]
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=k>>q&1;F=0 if g else f;L=3 if g else f+1
  j(q,g,F,L,o^1<<q,t,0,(q,),C[s],O)
 if O:return list({(p[0],p[-1],T):(p,T) for p,T in O}.values())
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=k>>q&1;F=0 if g else f;L=3 if g else f+1
  for d in range(F,L+1):
   y=S[q*4+d]
   if y>=0 and not o>>y&1:O.append(((q,y),0))
 return O
def V(b,w,k,s,p,T):
 a,z=p[0],p[-1];g=k>>a&1;c=not g and C[s]>>z&1
 if s==0:b=(b^1<<a)|1<<z;w&=~T
 else:w=(w^1<<a)|1<<z;b&=~T
 k&=~T
 if g:k^=1<<a|1<<z
 elif c:k|=1<<z
 return b,w,k,s^1
def E(b,w,k,s):
 a=0;c=0;m=b
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if k>>q&1:a+=130;c+=K[q]
  else:a+=100;c+=M[q]
 m=w
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;z=31-q
  if k>>q&1:a-=130;c-=K[z]
  else:a-=100;c-=M[z]
 n=(b|w).bit_count();a+=int(a*(24-n)/96)+c
 return a if s==0 else -a
D=14000;T={};N=0;L=0;Z=0;H=[0]*2048;R=[[0,0]for _ in range(128)]
def X(b,w,k,s,q,d,a,e,p,g,c):
 global N,Z
 N+=1
 if L and N>=L:Z=1;return 0
 if q>=40:return 0
 v=G(b,w,k,s)
 if not v:return -100000+p
 if g>=c:return 0
 z=v[0][1]!=0
 if p>=128 or d<=0 and not z:return E(b,w,k,s)
 if d<0:d=0
 y=(b,w,k,s,q);t=T.get(y);m=None;W=C[s]
 if t and t[0]>=d:
  x=t[1]
  if x>99872:x-=p
  elif x<-99872:x+=p
  if t[2]==1 or t[2]==2 and x>=e or t[2]==3 and x<=a:return x
  m=t[3]
 def o(mv):
  pp,tt=mv;f,ll=pp[0],pp[-1]
  if m and (f,ll,tt)==m:return 6000000
  if tt:return 5000000+tt.bit_count()*10+(tt&k).bit_count()*2+(1 if not k>>f&1 and W>>ll&1 else 0)
  if not k>>f&1 and W>>ll&1:return 4000000
  if (f,ll)==R[p][0]:return 3000001
  if (f,ll)==R[p][1]:return 3000000
  return H[s*1024+f|ll<<5]
 v.sort(key=o,reverse=True)
 a0=a;B_=-100001;Y=v[0]
 for mv in v:
  pp,tt=mv;nb,nw,nk,ns=V(b,w,k,s,pp,tt)
  x=-X(nb,nw,nk,ns,0 if tt else q+1,d-1,-e,-a,p+1,g+1,c)
  if Z:return 0
  if x>B_:B_=x;Y=mv
  if x>a:a=x
  if a>=e:
   if not tt and not(not k>>pp[0]&1 and W>>pp[-1]&1):
    z=R[p]
    if z[0]!=(pp[0],pp[-1]):z[1]=z[0];z[0]=(pp[0],pp[-1])
    H[s*1024+pp[0]|pp[-1]<<5]+=d*d+1
   break
 x=B_
 if x>99872:x+=p
 elif x<-99872:x-=p
 T[y]=(d,x,3 if B_<=a0 else 2 if B_>=e else 1,(Y[0][0],Y[0][-1],Y[1]))
 return B_
def O(b,w,k,s,q,g,c):
 global N,Z,L
 v=G(b,w,k,s)
 if len(v)==1:return v[0]
 if len(T)>2e5:T.clear()
 O_=list(v);Q={x:0 for x in v};B_=v[0];N=0;Z=0
 for d in range(1,65):
  L=0 if d==1 else D
  a=-100001;Y=B_;K_=1
  for mv in O_:
   pp,tt=mv;nb,nw,nk,ns=V(b,w,k,s,pp,tt)
   x=-X(nb,nw,nk,ns,0 if tt else q+1,d-1,-100001,-a,1,g+1,c)
   if Z:K_=0;break
   Q[mv]=x
   if x>a:a=x;Y=mv
  if not K_:break
  B_=Y;O_.sort(key=lambda x:Q[x],reverse=True)
  if a>99800:break
 return B_
def F(t):
 f=t.split();b=w=k=0
 for i,ch in enumerate(f[0]):
  if ch!='.':
   x=1<<i
   if ch in 'bB':b|=x
   else:w|=x
   if ch.isupper():k|=x
 return b,w,k,0 if f[1]=='b' else 1,int(f[2])
def P(p,y):
 q=r.Request(U+p,data=json.dumps(y).encode())
 try:
  with r.urlopen(q) as z:return json.load(z)
 except Exception:return {}
while True:
 g=P("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  b,w,k,s,q=F(g["position"])
  mv=O(b,w,k,s,q,g["plies"],g["max_plies"])
  ms="".join("abcdefgh"[(x&3)*2+x//4%2]+str(x//4+1) for x in mv[0])
  if ms not in g["legal_moves"]:ms=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":ms})
