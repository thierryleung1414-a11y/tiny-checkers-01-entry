import json,os,sys,urllib.request as R
NB,I,K,bc,bl=20000,30000,19000,int.bit_count,int.bit_length
R3=range(32)
RF=[(i%4*2+(i//4&1),i//4)for i in R3]
SQ=[chr(97+f)+str(r+1)for f,r in RF]
NS=dict(zip(SQ,R3))
S,J,MID=[[],[]],[[],[]],{}
for i,(f,r)in enumerate(RF):
 for k in 0,1:
  a,b,dr=[],[],1-2*k
  for d in-1,1:
   nf,nr=f+d,r+dr
   if not(nf|nr)>>3:
    t=nr*4+nf//2;a+=t,;nf+=d;nr+=dr
    if not(nf|nr)>>3:j=nr*4+nf//2;b+=(1<<t,j),;MID[i,j]=1<<t
  S[k]+=a,;J[k]+=b,
KS,KJ=[a+b for a,b in zip(*S)],[a+b for a,b in zip(*J)]
BP=[100+r*6+min(f,7-f)*2+10*(r<1)+200*(r>6)for f,r in RF]
WP=BP[::-1]
KP=[175+(min(f,7-f)+min(r,7-r))*3 for f,r in RF]
tt,N,U={},0,0xE0E0E;V=U>>1
def _e(x,p):
 r=0
 while x:l=x&-x;r+=p[bl(l)-1];x^=l
 return r
def _jm(P,s):
 b,B,w,W=P;c=b|B|w|W;e=~c;o=(w|W,b|B)[s]
 u=(not s or W)and((o>>3&U|o>>4&U<<4)&e>>7|(o>>4&V|o>>5&V<<4)&e>>9)
 d=(s or B)and((o<<5&U<<8|o<<4&U<<12)&e<<9|(o<<4&V<<8|o<<3&V<<12)&e<<7)
 return(b&u,w&d)[s],(B,W)[s]&(u|d),o,c
def hc(P,s):x,y,*_=_jm(P,s);return x|y>0
def ev(P,s):
 b,B,w,W=P;v=_e(b,BP)-_e(w,WP)+_e(B,KP)-_e(W,KP)
 m=(bc(b)-bc(w))*100+(bc(B)-bc(W))*175
 if m:v+=int(m*(24-bc(b|B|w|W))/32)
 return(-v if s else v)-8*hc(P,s^1)
def _j(q,o,k,c,j,t,r):
 f=0
 for m,d in j[q]:
  if o&m and not k&1<<d:f=1;_j(d,o^m,k,c|m,j,t,r)
 if not f and c:r+=(t,q,c),
def gc(P,s):
 m,k,o,c=_jm(P,s);r=[]
 if m|k:
  for x,j in(m,J[s]),(k,KJ):
   while x:l=x&-x;q=bl(l)-1;_j(q,o,c^l,0,j,q,r);x^=l
 return r
def gm(P,s):
 if r:=gc(P,s):return r,1
 c=P[0]|P[1]|P[2]|P[3];r=[]
 for x,t in(P[2*s],S[s]),(P[2*s+1],KS):
  while x:l=x&-x;q=bl(l)-1;r+=[(q,d,0)for d in t[q]if not c&1<<d];x^=l
 return r,0
def am(P,s,m):
 b,B,w,W=P;x,y,c=m;u,v=1<<x,1<<y
 if s:b,B,w,W=w,W,b,B
 if b&u:p=v*(y>27,y<4)[s];b^=u|v^p;B|=p
 else:B=B^u|v
 w&=~c;W&=~c
 return((b,B,w,W),(w,W,b,B))[s]
def om(ms,ic,P,s,tm,p):
 if len(ms)<2:return
 y,k,mp,o=P[2*s],P[3-2*s],(BP,WP)[s],s<<10;a,b=KL[p]
 def f(m):
  i,j,c=m;t=mp if y&1<<i else KP
  return((m==tm)<<29)+(bc(c)*10000+bc(c&k)*500 if ic else((m==a)*2+(m==b)<<27)+HS[o|i<<5|j]*512)+t[j]-t[i]
 ms.sort(key=f,reverse=1)
def nm(P,s,d,a,z,p):
 global N;N+=1
 if N>=NB:raise EOFError
 if not d:
  if not P[2*s]|P[2*s+1]:return p-20000
  if not(ms:=gc(P,s)):return ev(P,s)
  ic,tm=1,0
 else:
  o,q,tm=a,(*P,s,d),0
  if e:=tt.get(q):
   v,f,tm=e;v+=p*(v<-K)-p*(v>K)
   if f<1 or v>=z if f<2 else v<=a:return v
  elif d>1 and(r:=tt.get((*P,s,d-1))):tm=r[2]
  ms,ic=gm(P,s)
  if not ms:return p-20000
 om(ms,ic,P,s,tm,p);be,bm=-I,ms[0]
 for m in ms:
  v=-nm(am(P,s,m),s^1,d and d-1,-z,-a,p+1)
  if v>be:
   be,bm=v,m
   if v>a:
    if(a:=v)>=z:
     if not ic:
      if m!=KL[p][0]:KL[p]=m,KL[p][0]
      i=s<<10|m[0]<<5|m[1];HS[i]+=d*d*(HS[i]<65535)
     break
 if d:
  if len(tt)>120000:tt.clear()
  tt[q]=(be+p*(be>K)-p*(be<-K),(be>=z)+2*(be<=o),bm)
 return be
def choose(pos,lg):
 global N,NB,KL,HS
 a,sd,nc=pos.split();r=[0]*4
 for i,c in enumerate(a):
  if c!=".":r["bBwW".index(c)]|=1<<i
 P,s,nc=(*r,),+(sd=="w"),int(nc);rm={}
 for t in lg:
  q=[NS[t[i:i+2]]for i in range(0,len(t),2)]
  rm.setdefault((q[0],q[-1],sum(MID.get(z,0)for z in zip(q,q[1:]))),t)
 ms=list(rm)
 if len(ms)<2:return lg[0]
 ic,bm,N=ms[0][2],ms[0],0
 NB=20000<<(a.count(".")>23)
 KL,HS=[(0,0)]*40,[0]*2048
 for d in range(1,32):
  om(ms,ic,P,s,bm,0);a,cm=-I,0
  try:
   for m in ms:
    n=am(P,s,m);bn=nc>27 and(25 if ic else 20*hc(n,s)or 10*hc(n,s^1))
    v=-nm(n,s^1,d-1,-I,bn-a,1)+bn
    if v>a:a,cm=v,m
  except EOFError:bm=cm or bm;break
  bm=cm or bm
  if abs(a)>K:break
 return rm[bm]
def main():
 X=sys.exit;u=os.getenv("MAKEFUN_ENV_URL")or X(1)
 def P(p,d={}):
  with R.urlopen(R.Request(u+p,json.dumps(d).encode(),{"content-type":"application/json"}))as r:return json.load(r)
 while 1:
  for t in 0,1:
   try:g=P("/game");break
   except Exception:
    if t:X(1)
  if g["status"]=="done":break
  while g["status"]=="your_move":
   lg=g["legal_moves"];M=lambda v:P("/move",{"game":g["game"],"move":v})
   try:g=M(choose(g["position"],lg))
   except R.HTTPError as e:
    if e.code!=400:X(1)
    g=M(lg[0])
if __name__=="__main__":main()
