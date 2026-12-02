import json as J,os as O,urllib.error as E,urllib.request as U;a=100000
def b(c,d):
 return(8*c+d)//2
def e(f,g):
 h,i=f//4,(f%4)*2+(f//4%2);j,k=g//4,(g%4)*2+(g//4%2);return(8*((h+j)//2)+(i+k)//2)//2
l=((1,1),(1,-1),(-1,1),(-1,-1));m=[(n//4,(n%4)*2+(n//4%2))for n in range(32)];o=[[(b(c+p,d+q),p)for p,q in l  if 0<=c+p<8 and 0<=d+q<8]for c,d in m];r=[[(b(c+2*p,d+2*q),b(c+p,d+q),p) for p,q in l if 0<=c+2*p<8 and 0<=d+2*q<8] for c,d in m];s=[6*c+4*(2<=d<=5)+8*(c==0)for c,d in m];t=[6*(2<=d<=5 and 2<=c<=5) -4*(d in(0,7)or c in(0,7))for c,d in m]
def u(v):
 g,w,x=v.split();y=bytearray(32)
 for n,z in enumerate(g):
  y[n]=".bBwW".index(z)
 return y,w=="w",int(x)
def aa(ab):
 return abs(ab[0]//4-ab[1]//4)==2
def ac(y,ad,ae,ab,af):
 ag=y[ae];ah=ag%2==0;ai=1 if ad==0 else-1;aj=False
 for ak,al,p in r[ae]:
  if ah or p==ai:
   am=y[al]
   if am and(am-1)//2!=ad and not y[ak]:
    y[al]=0;y[ae]=0;an=ag%2 and ak//4==7-7*(ag==3);y[ak]=ag+an;ab.append(ak)
    if an:
     af.append(tuple(ab))
    else:
     ac(y,ad,ak,ab,af)
    ab.pop();y[ak]=0;y[al]=am;y[ae]=ag;aj=True
 if not aj and len(ab)>1:
  af.append(tuple(ab))
def ao(y,ad):
 ap=[];aq=[]
 for ae in range(32):
  ar=y[ae]
  if ar and(ar-1)//2==ad:
   ac(y,ad,ae,[ae],ap);ah=ar%2==0;ai=1 if ad==0 else-1
   for at,p in o[ae]:
    if(ah or p==ai)and not y[at]:
     aq.append((ae,at))
 return ap if ap else aq
def au(y,ad,ab):
 av=bytearray(y);ag=av[ab[0]];av[ab[0]]=0
 for f,g in zip(ab,ab[1:]):
  if abs(f//4-g//4)==2:
   av[e(f,g)]=0
 aw=ab[-1]
 if ag%2 and aw//4==7-7*(ag==3):
  ag+=1
 av[aw]=ag;return av
def ax(y,ad):
 w=0;ay=0;az=0
 for n,ar in enumerate(y):
  if ar:
   ba=175-75*(ar%2);bb=s[n]if ar==1 else s[31-n]if ar==3 else t[n];az+=1
   if ar<3:
    w+=ba+bb;ay+=ba
   else:
    w-=ba+bb;ay-=ba
 if az<=10:
  w+=ay*(12-az)//24
 return(w if ad==0 else-w)+5
def bc(y,ad,bd,be):
 def bf(bg):
  bh=sum(100 if y[e(f,g)]%2 else 175  for f,g in zip(bg,bg[1:]) if abs(f//4-g//4)==2);ag=y[bg[0]];bi=50 if ag%2 and bg[-1]//4==7-7*ad else 0;return(bg==be,bh,bi)
 return sorted(bd,key=bf,reverse=True)
def bj(y,ad,bk,bl,bm,bn,bo):
 global bp;bp+=1
 if bp>bq:
  raise StopIteration
 if bn>=40:
  return 0
 bf=(bytes(y),ad,bn);br=bs.get(bf);be=br[3]if br and br[0]>=bk else None
 if br and br[0]>=bk:
  bt,bu=br[1],br[2]
  if bt==0 or bt==1 and bu<=bl or bt==2 and bu>=bm:
   return bu
 bd=ao(y,ad)
 if not bd:
  return-a+bo
 if bk<=0:
  bd=[bv for bv in bd if aa(bv)]
  if not bd:
   return ax(y,ad)
 bd=bc(y,ad,bd,be);bw=-a-1;bx=None;by=bl
 for bg in bd:
  bz=au(y,ad,bg);ca=0 if aa(bg)else bn+1;cb=-bj(bz,1-ad,bk-1,-bm,-bl,ca,bo+1)
  if cb>bw:
   bw,bx=cb,bg
  if cb>bl:
   bl=cb
  if bl>=bm:
   break
 bt=(bw<=by)+2*(bw>=bm);bs[bf]=(bk,bt,bw,bx);return bw
def cc(y,ad,bk,bn):
 bd=bc(y,ad,ao(y,ad),None);cd=[];bl=-a-1
 for bg in bd:
  bz=au(y,ad,bg);ca=0 if aa(bg)else bn+1;cb=-bj(bz,1-ad,bk-1,-a,-bl,ca,1);cd.append((cb,bg))
  if cb>bl:
   bl=cb
 bw=max(cd)[0];bx=max(cd,key=lambda bb:bb[0]+( 15 if ce(bb[1],bw,bn)else 0))[1];return bw,bx
def cf(y,ad,cg=20000,bn=0):
 global bp,bq,bs;bd=ao(y,ad)
 if not bd:
  return-a,None
 if len(bd)==1:
  return 0,bd[0]
 bp=0;bq=cg;bs={};bw,bx=-a-1,bd[0]
 for bk in range(64):
  try:
   cb,bg=cc(y,ad,bk,bn)
  except StopIteration:
   break
  bw,bx=cb,bg
  if abs(cb)>a-1000:
   break
  if bp>=cg:
   break
 return bw,bx
def ce(bg,ch,bn):
 return aa(bg)if ch>100 else not aa(bg)if ch<-100 and bn>=20 else False
def ci(cj,ck):
 y,ad,bn=u(cj);cl,bg=cf(y,ad,20000,bn);return "".join(chr(97+(cm%4)*2+(cm//4%2))+str(cm//4+1) for cm in bg)if bg else ck[0]
def cn(co,ab,cp):
 cq=U.Request( co+ab,J.dumps(cp).encode())
 try:
  with U.urlopen(cq)as cr:
   return J.load(cr)
 except E.HTTPError:
  raise SystemExit(1)
def cs():
 co=O.environ["MAKEFUN_ENV_URL"]
 while True:
  ct=cn(co,"/game",{})
  if ct["status"]=="done":
   break
  while ct["status"]=="your_move":
   bv={"game":ct["game"]}
   try:
    bv["move"]=ci(ct["position"],ct["legal_moves"]);ct=cn(co,"/move",bv)
   except Exception:
    bv["move"]=ct["legal_moves"][0];ct=cn(co,"/move",bv)
if __name__=="__main__":
 cs()
