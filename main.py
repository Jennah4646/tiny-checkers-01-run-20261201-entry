import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
D=((1,-1),(1,1),(-1,-1),(-1,1))
RK=[s//4 for s in range(32)]
FL=[(s&3)*2+((s//4)&1) for s in range(32)]
ST=[];JM=[]
for s in range(32):
 r=RK[s];f=FL[s];a=[-1]*4;b=[(-1,-1)]*4
 for d in range(4):
  dr,df=D[d];x=r+dr;y=f+df
  if 0<=x<8 and 0<=y<8:
   a[d]=x*4+(y>>1);x+=dr;y+=df
   if 0<=x<8 and 0<=y<8:b[d]=(x*4+(y>>1),a[d])
 ST.append(tuple(a));JM.append(tuple(b))
J=lambda a,c:abs(RK[a]-RK[c])==2
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
def cp(b,s,t,p,o):
 q=b[s];k=q%2==0;f=0
 for d,(l,j) in enumerate(JM[s]):
  if l<0 or (not k and (d>1)==(t==0)):continue
  v=b[j]
  if v and (v-1)//2!=t and not b[l]:
   f=1;b[l]=q;b[s]=0;b[j]=0
   if not k and (l>27 if t==0 else l<4):o.append(p+(l,))
   else:cp(b,l,t,p+(l,),o)
   b[s]=q;b[l]=0;b[j]=v
 if not f and len(p)>1:o.append(p)
def gn(b,t):
 b=bytearray(b);o=[]
 for s,q in enumerate(b):
  if q and (q-1)//2==t:cp(b,s,t,(s,),o)
 if o:return o
 for s,q in enumerate(b):
  if q and (q-1)//2==t:
   ds=range(4) if q%2==0 else (0,1) if t==0 else (2,3)
   for d in ds:
    l=ST[s][d]
    if l>=0 and not b[l]:o.append((s,l))
 return o
def ap(b,m):
 w=bytearray(b);q=w[m[0]];w[m[0]]=0
 for i in range(1,len(m)):
  a=m[i-1];c=m[i]
  if J(a,c):
   r=(RK[a]+RK[c])//2;f=(FL[a]+FL[c])//2;w[r*4+(f>>1)]=0
 l=m[-1]
 if q==1 and l>27:q=2
 if q==3 and l<4:q=4
 w[l]=q;return bytes(w)
def ev(b,t):
 m=[0,0];p=[0,0];n=[0,0];mn=[0,0];kg=[0,0];gr=[0,0];ed=[0,0]
 for s,x in enumerate(b):
  if x:
   u=(x-1)//2;n[u]+=1;r=RK[s];f=FL[s]
   if x&1:
    mn[u]+=1;m[u]+=100;p[u]+=7*(r if u==0 else 7-r)+(5 if 2<=f<=5 else 0)
    if (u==0 and r==0) or (u==1 and r==7):gr[u]+=1;p[u]+=8
    if f in(0,7):ed[u]+=1
   else:kg[u]+=1;m[u]+=175;p[u]+=(5 if 2<=f<=5 else 0)+(-6 if f in(0,7)else 3)
 o=1-t;v=m[t]-m[o]+p[t]-p[o]
 if not mn[o]:v-=gr[t]*8
 if not mn[t]:v+=gr[o]*8
 v+=(m[t]-m[o])*(24-n[0]-n[1])//10
 if kg[t] and not kg[o]:v+=ed[o]*4
 return v+4
TT={};HI={};KI=[[]for _ in range(96)];ND=[0];BG=20000
class A(Exception):pass
def od(ms,b,t,z,p):
 c=[]
 for m in ms:
  v=HI.get((m[0],m[-1]),0)
  if z and m==z[3]:v+=99999
  if m in KI[p]:v+=500
  a=m[0];e=m[1]
  if J(a,e):
   r=(RK[a]+RK[e])//2;f=(FL[a]+FL[e])//2;j=b[r*4+(f>>1)];v+=(175 if j%2==0 else 100)*10
  q=b[a]
  if q==1 and m[-1]>27 or q==3 and m[-1]<4:v+=50
  c.append((v,m))
 c.sort(reverse=True);return[m for _,m in c]
def sr(b,t,d,a,e,p):
 ND[0]+=1
 if ND[0]>BG:raise A
 k=(b,t);z=TT.get(k)
 if z and z[0]>=d:
  if z[1]==0:return z[2]
  if z[1]==1:a=max(a,z[2])
  else:e=min(e,z[2])
  if a>=e:return z[2]
 ms=gn(b,t)
 if not ms:return -99999+p
 if d<=0 and not J(ms[0][0],ms[0][1]):
  v=ev(b,t);TT[k]=(0,0,v,None);return v
 ao=a;bv=-10**9;bs=None;ct=0
 for m in od(ms,b,t,z,p):
  v=-sr(ap(b,m),1-t,d-1,-e,-a,p+1)
  if v>bv:bv=v;bs=m
  if v>a:a=v
  if a>=e:
   ct=1
   if not J(m[0],m[1]):
    if m not in KI[p]:KI[p]=[m]+KI[p][:1]
    HI[(m[0],m[-1])]=HI.get((m[0],m[-1]),0)+d*d
   break
 if abs(bv)<90000:TT[k]=(d,1 if ct else(0 if bv>ao else 2),bv,bs)
 return bv
def ch(b,t,n,ms):
 if len(ms)==1:return ms[0]
 TT.clear();ND[0]=0;bs=ms[0];ls={}
 d=1
 while d<13:
  try:
   a=-10**9;e=10**9;sc={}
   for m in od(ms,b,t,(0,0,0,bs),0):
    v=-sr(ap(b,m),1-t,d-1,-e,-a,1);sc[m]=v
    if v>a:a=v;bs=m
   ls=sc;d+=1
  except A:break
 if not ls:return ms[0]
 bv=max(ls.values())
 md=sum((100+75*(x%2==0))*(1-2*((x-1)//2!=t))for x in b if x)
 cd=[m for m,v in ls.items() if v>=bv-12]
 if md>0:
  cp=[m for m in cd if J(m[0],m[1])]
  if cp:return max(cp,key=ls.get)
 elif md<0 and n>=20:
  qu=[m for m in cd if not J(m[0],m[1])]
  if qu:return max(qu,key=ls.get)
 return max(ls,key=ls.get)
def ps(p,o):
 q=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(q)as r:return json.load(r)
while 1:
 g=ps('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  p,s,n=g['position'].split();b=bytes(MP[c] for c in p);t=0 if s=='b' else 1
  ms=gn(b,t)
  mv=ch(b,t,int(n),ms)
  g=ps('/move',{'game':g['game'],'move':''.join(chr(97+FL[x])+str(RK[x]+1)for x in mv)})
