import os,json,urllib.request as u
A=0x101010101010101;H=0x8080808080808080;P=0xAA55AA55AA55AA55;N=[0];T={};X=Exception;I=-100000;F='02466420'
def M(p):return ''.join(chr(97+i%8)+str(i//8+1)for i in p)
def R(t):
 p,s,n=t.split();B=[0]*4
 for i,ch in enumerate(p):
  if ch!='.':
   r=i//4;f=i%4*2+(r&1);B['bBwW'.index(ch)]|=1<<r*8+f
 return B,s=='b',int(n)
def J(b,s,p,k,pa,ca,o):
 bm,bk,wm,wk=b;e=~(bm|bk|wm|wk)&P;en=wm|wk if s else bm|bk
 D=[(-7,H),(-9,A),(7,A),(9,H)]
 if not k:D=D[2*s:2*s+2]
 f=0;u=2*s
 for d,m in D:
  if d>0:q=((p&~m)<<d)&en;g=((q&~m)<<d)&e
  else:q=((p&~m)>>-d)&en;g=((q&~m)>>-d)&e
  while g:
   x=g&-g;g^=x;i=x.bit_length()-1;z=1<<(i-d);f=1;y=b[:]
   y[u]&=~z;y[u+1]&=~z
   if k:y[3-u]^=p^x
   elif i>55 if s else i<8:y[2-u]^=p;y[3-u]|=x;o.append((pa+(i,),ca|z,1,k));continue
   else:y[2-u]^=p^x
   J(y,s,x,k,pa+(i,),ca|z,o)
 if not f and pa[1:]:o.append((pa,ca,0,k))
def G(b,s,q=0):
 bm,bk,wm,wk=b;e=~(bm|bk|wm|wk)&P;o=[]
 for k,v in enumerate((bm,bk)if s else(wm,wk)):
  n=v
  while n:
   x=n&-n;n^=x;J(b,s,x,k,(x.bit_length()-1,),0,o)
 if o:o.sort(key=lambda m:(-m[1].bit_count(),m[0]));return o
 if q:return o
 def Q(v,w,k):
  for d,m in w:
   if d>0:g=((v&~m)<<d)&e
   else:g=((v&~m)>>-d)&e
   n=g
   while n:
    x=n&-n;n^=x;i=x.bit_length()-1;j=i-d;o.append(((j,i),0,not k and((s and i>55)or(not s and i<8)),k))
 if s:Q(bm,[(7,A),(9,H)],0);Q(bk,[(7,A),(9,H),(-7,H),(-9,A)],1)
 else:Q(wm,[(-7,H),(-9,A)],0);Q(wk,[(7,A),(9,H),(-7,H),(-9,A)],1)
 o.sort(key=lambda m:(not m[2],m[0]));return o
def V(b,s):
 bm,bk,wm,wk=b;v=(bm.bit_count()-wm.bit_count())*100+(bk.bit_count()-wk.bit_count())*200
 n=bm
 while n:
  x=n&-n;n^=x;i=x.bit_length()-1;v+=(i>>3)*7+int(F[i&7])
 n=wm
 while n:
  x=n&-n;n^=x;i=x.bit_length()-1;v-=(7-(i>>3))*7+int(F[i&7])
 n=bk
 while n:
  x=n&-n;n^=x;i=x.bit_length()-1;v+=int(F[i&7])*2
 n=wk
 while n:
  x=n&-n;n^=x;i=x.bit_length()-1;v-=int(F[i&7])*2
 v+=((bm&255).bit_count()-(wm>>56).bit_count())*4
 e=~(bm|bk|wm|wk)&P
 v+=((((bm|bk)&~A)<<7|((bm|bk)&~H)<<9|((bk&~H)>>7)|((bk&~A)>>9))&e).bit_count()*2
 v-=((((wm|wk)&~H)>>7|((wm|wk)&~A)>>9|((wk&~A)<<7)|((wk&~H)<<9))&e).bit_count()*2
 return v if s else -v
def Y(b,s,a,bb,pl,m):
 N[0]+=1
 if N[0]>20000:raise X()
 if not m or not m[0][1]:
  z=V(b,s)
  if z>=bb:return bb
  if z>a:a=z
  if not m:return a
 for v in m:
  if not v[1]:break
  nb=A_(b,s,v)
  q=-Y(nb,not s,-bb,-a,pl+1,G(nb,not s,1))
  if q>=bb:return bb
  if q>a:a=q
 return a
def A_(b,s,m):
 pa,ca,pr,k=m;f,t=pa[0],pa[-1];x,y=1<<f,1<<t;u=2*s;b=b[:]
 if k:b[3-u]^=x^y
 elif pr:b[2-u]^=x;b[3-u]|=y
 else:b[2-u]^=x^y
 b[u]&=~ca;b[u+1]&=~ca
 return b
def S(b,s,n,d,a,bb,pl):
 N[0]+=1
 if N[0]>20000:raise X()
 if n>=40:return 0
 e=None
 if pl:
  k=(*b,s,n,d);e=T.get(k)
  if e:
   v,f=e[0],e[1]
   if f==0 or v>=bb and f==1 or v<=a and f==-1:return v
 m=G(b,s)
 if not m:return pl-9999
 if d<=0:return Y(b,s,a,bb,pl,m)
 if e:m.sort(key=lambda v:v!=e[2])
 w=I;ao=a;z=None
 for j,v in enumerate(m):
  nb=A_(b,s,v);nn=0 if v[1]else n+1;F=lambda x,y:-S(nb,not s,nn,d-1,x,y,pl+1)
  q=F(-a-1,-a)if j else F(-bb,-a)
  if j and a<q<bb:q=F(-bb,-a)
  if q>w:w=q;z=v
  if w>a:a=w
  if a>=bb:break
 if pl:T[k]=(w,(w>=bb)-(w<=ao),z)
 return w
def C(t,l=None):
 b,s,n=R(t);m=G(b,s)
 if not m:return
 if len(m)==1:return M(m[0][0])
 if l:m=[v for v in m if M(v[0])in l]or m
 N[0]=0;T.clear();r=m[0]
 try:
  for d in range(1,11):
   a=I;w=I;z=None;c=[]
   for v in m:
    q=-S(A_(b,s,v),not s,0 if v[1]else n+1,d-1,I,-a,1)
    c.append((q,v))
    if q>w:w=q;z=v
    if q>a:a=q
   if z:r=z
   c.sort(reverse=True);m=[v for q,v in c]
 except X:pass
 return M(r[0])
def O(e,p,d):
 q=u.Request(e+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
 return json.loads(u.urlopen(q).read())
def main():
 e=os.getenv('MAKEFUN_ENV_URL')
 if not e:return
 z=O(e,'/game',{})
 while 1:
  t=z.get('status')
  if t=='done':break
  if t!='your_move':z=O(e,'/game',{});continue
  m=C(z['position'],z.get('legal_moves'))
  if m is None:O(e,'/resign',{'game':z['game']});z=O(e,'/game',{});continue
  z=O(e,'/move',{'game':z['game'],'move':m})
main()
