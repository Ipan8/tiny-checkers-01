import json as j,os,urllib.request as u
D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[-1]*128;T=[-1]*128
for q in range(32):
 r,f=q//4,(q%4)*2+(q//4)%2
 for d,(a,b) in enumerate(D):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   S[q*4+d]=x*4+(y>>1);x,y=r+2*a,f+2*b
   if 0<=x<8 and 0<=y<8:T[q*4+d]=x*4+(y>>1)
A=[0,0,2,4,7,11,16,0];VM=[0]*32;VK=[0]*32
for q in range(32):
 r,f=q//4,(q%4)*2+(q//4)%2;v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6)else(4 if f==4 else 0)
 VM[q]=100+v;VK[q]=175+3*(min(f,7-f)+min(r,7-r))-6
DS=[[(0,1),(0,1,2,3)],[(2,3),(0,1,2,3)]]
def nm(q):
 r,f=q//4,(q%4)*2+(q//4)%2
 return chr(97+f)+str(r+1)
def lf(b,w,k,s):
 o=b if s==0 else w;p=w if s==0 else b;c=b|w;q=0;m=o
 while m:
  l=m&-m;x=l.bit_length()-1;m^=l
  for d in DS[s][(k>>x)&1]:
   t=S[x*4+d]
   if t<0:continue
   if(c>>t)&1:
    y=T[x*4+d]
    if(p>>t)&1 and y>=0 and not(c>>y)&1:return 2
   else:q=1
 return q
def jp(b,w,k,s,q,g,p,c,o):
 d=DS[s][g];z=False;v=b|w
 for e in d:
  t=S[q*4+e]
  if t<0 or not((w if s==0 else b)>>t)&1:continue
  y=T[q*4+e]
  if y<0 or(v>>y)&1:continue
  z=True
  if s==0:B=(b&~(1<<q))|(1<<y);W=w&~(1<<t)
  else:W=(w&~(1<<q))|(1<<y);B=b&~(1<<t)
  G=k&~(1<<q)&~(1<<t)
  if g:G|=1<<y
  if not g and((s==0 and y>=28)or(s==1 and y<4)):
   G|=1<<y;o.append((tuple(p+[y]),c|(1<<t)))
  else:jp(B,W,G,s,y,g,p+[y],c|(1<<t),o)
 if not z and len(p)>1:o.append((tuple(p),c))
def gn(b,w,k,s):
 o=b if s==0 else w;c=[];m=o
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  jp(b,w,k,s,q,(k>>q)&1,[q],0,c)
 if c:return c
 v=b|w;z=[];m=o
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=(k>>q)&1
  for d in DS[s][g]:
   t=S[q*4+d]
   if t>=0 and not(v>>t)&1:z.append(((q,t),0))
 return z
def ap(b,w,k,s,v):
 p,c=v;f,t=p[0],p[-1]
 G=k&~(1<<f)&~c
 if(k>>f)&1 or(s==0 and t>=28)or(s==1 and t<4):G|=1<<t
 if s==0:return(b&~(1<<f))|(1<<t),w&~c,G,1
 return b&~c,(w&~(1<<f))|(1<<t),G,0
def ev(b,w,k,s):
 a=0;m=b
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  a+=VK[q]if(k>>q)&1 else VM[q]
 m=w
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  a-=VK[31-q]if(k>>q)&1 else VM[31-q]
 return a if s==0 else-a
V=100000;C=0;Y=20000;TT={};KL={}
class Ab(Exception):pass
def sc(b,w,k,s,d,a,e,p,q,g):
 global C
 C+=1
 if C>Y:raise Ab
 if q>=40:return 0
 y=(b,w,k,s,q if q>=20 else 0,(g>>5)if g>=350 else 0)
 t=TT.get(y)if g<400 else None;m=None
 if t is not None and t[0]>=d:
  _,h,o,v=t
  if h==0:return o
  if h==1 and o>=e:return o
  if h==2 and o<=a:return o
  m=v
 if d<=0:
  h=lf(b,w,k,s)
  if h==0:return-V+p
  if h==1:return ev(b,w,k,s)
 L=gn(b,w,k,s)
 if not L:return-V+p
 if g>=400:return 0
 def ok(v):
  f,c=v;r=1000000 if v is m else 0
  if c:r+=1000+c.bit_count()*100
  if(s==0 and v[0][-1]>=28)or(s==1 and v[0][-1]<4):r+=500
  z=KL.get(p)
  if z and v in z:r+=300
  return-r
 L.sort(key=ok);a0=a;B=-V-1;v=None
 for mv in L:
  B2,W2,K2,s2=ap(b,w,k,s,mv);n2=mv[1].bit_count()
  o=-sc(B2,W2,K2,s2,d-1,-e,-a,p+1,0 if n2 else q+1,g+1)
  if o>B:B=o;v=mv
  if o>a:a=o
  if a>=e:
   z=KL.setdefault(p,[])
   if mv not in z:
    z.insert(0,mv);del z[2:]
   break
 h=0 if B>a0 and B<e else(1 if B>=e else 2)
 if len(TT)<300000:TT[y]=(d,h,B,v)
 return B
def bm(b,w,k,s,q,g):
 global TT,KL,C
 TT={};KL={};L=gn(b,w,k,s)
 if len(L)==1:return L[0]
 B=L[0];S2={};C=0
 for d in range(1,41):
  try:
   L.sort(key=lambda v:-S2.get(v,0));F=None;E=-V-1
   for mv in L:
    B2,W2,K2,s2=ap(b,w,k,s,mv);n2=mv[1].bit_count()
    o=-sc(B2,W2,K2,s2,d-1,-V,V,1,0 if n2 else q+1,g+1);S2[mv]=o
    if o>E:E=o;F=mv
   B=F
  except Ab:break
 return B
def pp(z):
 t=z.split();s=t[0];b=w=k=0
 for i,c in enumerate(s):
  v=1<<i
  if c in'bB':b|=v
  elif c in'wW':w|=v
  if c.isupper():k|=v
 return b,w,k,0 if t[1]=='b' else 1,int(t[2])if len(t)>2 else 0
def ps(x,d):
 with u.urlopen(x,j.dumps(d).encode(),timeout=30)as z:return j.load(z)
E=os.environ['MAKEFUN_ENV_URL']
while True:
 G=ps(E+'/game',{})
 if G.get('status')=='done':break
 n=G['game']
 while G.get('status')=='your_move':
  b,w,k,s,q=pp(G['position'])
  mv=bm(b,w,k,s,q,G['plies']);v=''.join(nm(x)for x in mv[0])
  G=ps(E+'/move',{'game':n,'move':v})
