import json,os,random,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
S=[];J=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);s=[];j=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;s.append(a*4+b//2 if(a|b)&~7==0 else-1)
  a,b=a+dr,b+df;j.append(a*4+b//2 if(a|b)&~7==0 else-1)
 S.append(s);J.append(j)
DR=[(0,1,2,3),(2,3),0,(0,1),(0,1,2,3)]
PM=[-1,8,4,8,0,0,0,-1,2,6,6,3,5,8,8,4,7,11,11,8,12,15,15,11,16,17,17,17,0,0,0,-1]
VS=[[0]*32 for _ in range(5)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);k=3*(min(f,7-f)+min(r,7-r))-6
 VS[3][q]=100+PM[q];VS[4][q]=275+k;VS[1][q]=-100-PM[31-q];VS[0][q]=-275-k
G=random.getrandbits;random.seed(1);Z=[[G(64)for _ in range(32)]for _ in range(5)];ZS=G(64)
B=[0]*32;side=1;quiet=sc=hv=0;undo=[];TT={}
MV=[[]for _ in range(64)];CP=[[]for _ in range(64)]
nodes=0;MATE=100000
class TO(Exception):pass
def cr(pc,t):return pc*pc==1 and(t>27 if pc>0 else t<4)
def adj(s,p):return s+(p if s>99000 else-p if s<-99000 else 0)
def jumps(a,sq,pc,caps,mv,cp):
 an=0
 for d in DR[pc+2]:
  land=J[sq][d]
  if land<0 or B[land]or B[S[sq][d]]*pc>=0:continue
  mid=S[sq][d];mp=B[mid];an=1;B[mid]=0;c2=caps|1<<mid
  if cr(pc,land):mv.append(a|land<<5|1024);cp.append(c2)
  else:jumps(a,land,pc,c2,mv,cp)
  B[mid]=mp
 if not an and caps:mv.append(a|sq<<5);cp.append(caps)
def gen(ply):
 mv=MV[ply];cp=CP[ply];del mv[:];del cp[:];st=[]
 for q in range(32):
  pc=B[q]
  if pc*side>0:
   B[q]=0;jumps(q,q,pc,0,mv,cp);B[q]=pc
   for d in DR[pc+2]:
    t=S[q][d]
    if t>=0 and not B[t]:st.append(q|t<<5|1024*cr(pc,t))
 if not mv:mv+=st;cp+=[0]*len(st)
 return len(mv)
def make(m,c):
 global side,quiet,sc,hv
 f=m&31;t=m>>5&31;pc=B[f];ck=0
 undo.append([m,c,pc,quiet,sc,hv,0]);cc=c
 while cc:
  sq=(cc&-cc).bit_length()-1;cc&=cc-1;v=B[sq]
  ck|=(1<<sq)*(v*v==4)
  sc-=VS[v+2][sq];hv^=Z[v+2][sq];B[sq]=0
 undo[-1][6]=ck;nq=pc*(1+(m>>10&1))
 sc+=VS[nq+2][t]-VS[pc+2][f];hv^=Z[nq+2][t]^Z[pc+2][f];B[f]=0;B[t]=nq
 quiet=(quiet+1)*(not c);side=-side;hv^=ZS
def unmake():
 global side,quiet,sc,hv
 m,c,pc,quiet,sc,hv,ck=undo.pop();side=-side
 B[m>>5&31]=0;B[m&31]=pc;cc=c
 while cc:
  sq=(cc&-cc).bit_length()-1;cc&=cc-1;B[sq]=-side*(1+(ck>>sq&1))
def order(ply,n,tm):
 mv=MV[ply];cp=CP[ply]
 sc2=[(cp[i].bit_count()*100000+200*(mv[i]>>10&1)+((mv[i]==tm)<<28),mv[i],cp[i])for i in range(n)]
 sc2.sort(reverse=1);MV[ply]=[x[1]for x in sc2];CP[ply]=[x[2]for x in sc2]
def search(d,alpha,beta,ply):
 global nodes
 nodes+=1
 if nodes>10000:raise TO
 if quiet>=40:return 0
 ent=TT.get(hv);tm=ent[3]if ent else 0
 if ent and ent[0]>=d:
  s=adj(ent[1],-ply);ef=ent[2]
  if ef==0:return s
  if ef==1:alpha=max(alpha,s)
  else:beta=min(beta,s)
  if alpha>=beta:return s
 n=gen(ply)
 if n==0:return ply-MATE
 if d<1 and not CP[ply][0]:return sc*side
 order(ply,n,tm);mv=MV[ply];cp=CP[ply];a0=alpha;best=-MATE-1
 for i in range(n):
  m=mv[i];c=cp[i];make(m,c);s=-search(d-1,-beta,-alpha,ply+1);unmake()
  if s>best:best,bm=s,m
  alpha=max(alpha,s)
  if alpha>=beta:break
 TT[hv]=(d,adj(best,ply),(best>=beta)+2*(best<=a0),bm)
 return best
def root():
 global nodes
 n=gen(0)
 if n==1:return MV[0][0],CP[0][0]
 for depth in range(1,64):
  nodes=0
  try:search(depth,-MATE-1,MATE+1,0)
  except TO:break
  bm=TT[hv][3]
 return bm,CP[0][MV[0].index(bm)]
def setup(pos):
 global side,quiet,sc,hv
 p=pos.split();side=(p[1]=='b')*2-1;quiet=sc=hv=0
 for q,ch in enumerate(p[0]):
  v=(0,1,2,-1,-2)['.bBwW'.index(ch)];B[q]=v
  if v:sc+=VS[v+2][q];hv^=Z[v+2][q]
 hv^=ZS*(side<0)
def keyof(txt):
 ss=[(ord(b)-49)*4+((ord(a)-97)>>1)for a,b in zip(txt[::2],txt[1::2])];caps=0
 for a,b in zip(ss,ss[1:]):caps|=sum(1<<S[a][d]for d in range(4)if J[a][d]==b)
 return ss[0]|ss[-1]<<5,caps
def post(p,b):
 r=U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(U.urlopen(r))
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  setup(g["position"]);m,c=root();lm=g["legal_moves"]
  mp={keyof(t):t for t in lm}
  g=post("/move",{"game":g["game"],"move":mp.get((m&1023,c),lm[0])})
