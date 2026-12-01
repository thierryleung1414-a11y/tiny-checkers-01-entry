import json,os,sys
from urllib import error as E,request as R
NB,I,K=10000,30000,19000
R3=range(32)
RF=[((i%4)*2+(i//4&1),i//4)for i in R3]
SQ=[chr(97+f)+str(r+1)for f,r in RF]
NS,C2=dict(zip(SQ,R3)),dict(zip(RF,R3))
S,J,KS,KJ,MID=[[],[]],[[],[]],[],[],{}
for i,(f,r)in enumerate(RF):
 a,b=[[],[]],[[],[]]
 for k in(0,1):
  dr=1-2*k
  for df in(-1,1):
   if(t:=C2.get((f+df,r+dr)))!=None:
    a[k]+=(t,1<<t),
    if(j:=C2.get((f+2*df,r+2*dr)))!=None:b[k]+=(1<<t,j,1<<j),;MID[i,j]=1<<t
 for k in(0,1):S[k]+=a[k],;J[k]+=b[k],
 KS+=a[0]+a[1],;KJ+=b[0]+b[1],
BP=[100+r*4+min(f,7-f)*2+8*(r<1)for f,r in RF]
WP=BP[::-1]
KP=[175+(min(f,7-f)+min(r,7-r))*3 for f,r in RF]
BT,WT,KT=[[[sum(p[o+j]for j in range(8)if m&1<<j)for m in range(256)]for o in(0,8,16,24)]for p in(BP,WP,KP)]
tt,N,U,V={},0,0xE0E0E,0x70707
def _e(x,t):return x and t[0][x&255]+t[1][x>>8&255]+t[2][x>>16&255]+t[3][x>>24]
def ev(b,B,w,W,s):v=_e(b,BT)-_e(w,WT)+_e(B,KT)-_e(W,KT);return-v if s else v
def _up(o,e):return(o>>3&U|o>>4&U<<4)&e>>7|(o>>4&V|o>>5&V<<4)&e>>9
def _dn(o,e):return(o<<5&U<<8|o<<4&U<<12)&e<<9|(o<<4&V<<8|o<<3&V<<12)&e<<7
def _j(q,o,oc,c,jt,st,r):
 f=0
 for mb,d,db in jt[q]:
  if o&mb and not oc&db:f=1;_j(d,o^mb,oc,c|mb,jt,st,r)
 if not f and c:r+=(st,q,c),
def gc(b,B,w,W,s):
 oc=b|B|w|W;e=~oc;o=(w|W,b|B)[s];r=[]
 u=_up(o,e)if not s or W else 0
 d=_dn(o,e)if s or B else 0
 for x,jt in(((b&u,w&d)[s],J[s]),((B,W)[s]&(u|d),KJ)):
  while x:lb=x&-x;q=lb.bit_length()-1;_j(q,o,oc^lb,0,jt,q,r);x^=lb
 return r
def gm(b,B,w,W,s):
 if r:=gc(b,B,w,W,s):return r,1
 oc=b|B|w|W;r=[]
 for x,st in(((b,w)[s],S[s]),((B,W)[s],KS)):
  while x:
   lb=x&-x;q=lb.bit_length()-1
   for d,db in st[q]:
    if not oc&db:r+=(q,d,0),
   x^=lb
 return r,0
def am(b,B,w,W,s,m):
 x,y,c=m;sb,db=1<<x,1<<y
 if s:b,B,w,W=w,W,b,B
 if b&sb:p=db*(y>27,y<4)[s];b^=sb|db^p;B|=p
 else:B=B^sb|db
 w&=~c;W&=~c
 return((b,B,w,W),(w,W,b,B))[s]
def om(ms,ic,b,B,w,W,s,tm):
 if len(ms)<2:return
 my,ok,mp=(w,B,WP)if s else(b,W,BP)
 ms.sort(key=lambda m:(ic and m[2].bit_count()*10000+(m[2]&ok).bit_count()*500)+((200*(m[1]>27,m[1]<4)[s]+mp[m[1]]-mp[m[0]])if my&1<<m[0]else KP[m[1]]-KP[m[0]])+(1<<20)*(m==tm),reverse=1)
def nm(b,B,w,W,s,d,a,z,p):
 global N;N+=1
 if N>=NB:raise EOFError
 if d<1:
  if not(b|B,w|W)[s]:return p-20000
  if not(ms:=gc(b,B,w,W,s)):return ev(b,B,w,W,s)
  ic,tm=1,0
 else:
  oa,ky,tm=a,(b,B,w,W,s,d),0
  if en:=tt.get(ky):
   v,fl,tm=en;v+=p*(v<-K)-p*(v>K)
   if fl<1 or v>=z if fl<2 else v<=a:return v
  elif d>1 and(pr:=tt.get((b,B,w,W,s,d-1))):tm=pr[2]
  ms,ic=gm(b,B,w,W,s)
  if not ms:return p-20000
 om(ms,ic,b,B,w,W,s,tm);be,bm=-I,ms[0]
 for m in ms:
  sc=-nm(*am(b,B,w,W,s,m),s^1,d and d-1,-z,-a,p+1)
  if sc>be:be,bm=sc,m
  if sc>a:
   if(a:=sc)>=z:break
 if d:
  if len(tt)>=120000:tt.clear()
  tt[ky]=(be+p*(be>K)-p*(be<-K),(be>=z)+2*(be<=oa),bm)
 return be
def pp(p):
 s=p.split();r=[0]*4
 for i,c in enumerate(s[0]):
  if c!=".":r["bBwW".index(c)]|=1<<i
 return*r,+(s[1]=="w")
def choose(pos,lg):
 global N
 if len(lg)<2:return lg[0]
 b,B,w,W,s=pp(pos);rm={}
 for st in lg:
  q=[NS[st[i:i+2]]for i in range(0,len(st),2)];c=0
  for x,y in zip(q,q[1:]):c|=MID.get((x,y),0)
  rm.setdefault((q[0],q[-1],c),st)
 ms=list(rm)
 if len(ms)<2:return lg[0]
 ic,bm,N=ms[0][2],ms[0],0
 for d in range(1,32):
  om(ms,ic,b,B,w,W,s,bm);a,cm=-I,0
  try:
   for m in ms:
    sc=-nm(*am(b,B,w,W,s,m),s^1,d-1,-I,-a,1)
    if sc>a:a,cm=sc,m
  except EOFError:bm=cm or bm;break
  bm=cm or bm
  if abs(a)>K:break
 return rm.get(bm,lg[0])
def main():
 X=sys.exit;u=os.getenv("MAKEFUN_ENV_URL")or X(1)
 def P(p,d={}):
  with R.urlopen(R.Request(u+p,json.dumps(d).encode(),{"content-type":"application/json"}))as r:return json.load(r)
 while 1:
  for t in(0,1):
   try:g=P("/game");break
   except Exception:
    if t:X(1)
  if g["status"]=="done":break
  while g["status"]=="your_move":
   lg=g["legal_moves"];M=lambda v:P("/move",{"game":g["game"],"move":v})
   try:g=M(choose(g["position"],lg))
   except E.HTTPError as e:
    if e.code!=400:X(1)
    g=M(lg[0])
if __name__=="__main__":main()
