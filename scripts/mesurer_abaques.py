"""mesurer_abaques.py MEDIA : recale les courbes théoriques sur les fig. 35, 37, 48 et mesure les écarts.
Recalage par homographie sur les seules lignes de référence (grille ou échelles) quand c'est possible."""
import sys,cv2,numpy as np,math,json
M=sys.argv[1]
def lire(n): return cv2.GaussianBlur(255-cv2.imread(f'{M}/fig{n}.png',0),(0,0),1.0).astype(np.float32)
def prof(I,p,d,r):
    """position (px) du maximum d'encre le long de d autour de p, centroïde local ; None si absent"""
    t=np.arange(-r,r+.01,.25); X=(p[0]+t*d[0]).astype(np.float32); Y=(p[1]+t*d[1]).astype(np.float32)
    v=cv2.remap(I,X[None],Y[None],cv2.INTER_LINEAR)[0]; i=int(np.argmax(v)); 
    if v[i]<90: return None
    w=np.where(abs(t-t[i])<=1.75,v,0); return float((w*t).sum()/w.sum())
def H(A,B): return cv2.findHomography(np.float32(A),np.float32(B),cv2.RANSAC,3.0)[0]
def app(h,P): P=np.atleast_2d(P).astype(np.float64); Q=np.c_[P,np.ones(len(P))]@h.T; return Q[:,:2]/Q[:,2:]
def stat(e): e=np.abs(e); return dict(n=len(e),mediane=float(np.median(e)),p95=float(np.percentile(e,95)),max=float(e.max()))
R={}
# ---- fig. 35 : N = 1000 erf(k rho), k tel que N(1)=500
k=0.476936276; I=lire(35)
A=[(0,0),(4,0),(0,1000),(4,1000)]; B=[(137,1112),(1190,1114),(137,57),(1190,57)]
h=H(A,B)
for it in range(4):
    a=[];b=[]
    for i in range(0,41):
        for N in range(10,1000,60):
            q=(i/10,N+0); p=app(h,q)[0]; d=prof(I,p,(1,0),5)
            if d is not None: a.append(q); b.append((p[0]+d,None,p[1]))
    for j in range(0,51):
        for r in np.arange(.05,4,.3):
            q=(r,j*20); p=app(h,q)[0]; d=prof(I,p,(0,1),5)
            if d is not None: a.append(q); b.append((None,p[1]+d,p[0]))
    PA=[];PB=[]
    for q,c in zip(a,b): PA.append(q); PB.append((c[0],c[2]) if c[1] is None else (c[2],c[1]))
    h=H(PA,PB)
hi=np.linalg.inv(h); res=[]
for r in np.arange(.05,3.99,.1):
    t=1000*math.erf(k*r); p=app(h,(r,t))[0]; tt=np.arange(-9,9.01,.25)
    v=cv2.remap(I,np.full((1,len(tt)),p[0],np.float32),(p[1]+tt)[None].astype(np.float32),cv2.INTER_LINEAR)[0].copy()
    yy=app(hi,np.c_[np.full(len(tt),p[0]),p[1]+tt])[:,1]; v[abs((yy+10)%20-10)<3.2]=0      # masque les horizontales
    i=int(np.argmax(v)); 
    if v[i]<110: continue
    w=np.where(abs(tt-tt[i])<=1.75,v,0); d=(w*tt).sum()/w.sum(); res.append((float(r),t,float(app(hi,(p[0],p[1]+d))[0][1])-t))
R['35']=dict(**stat([x[2] for x in res]),biais=float(np.mean([x[2] for x in res])),unite='écarts sur 1000',det=[(round(a,2),round(b,1),round(c,1)) for a,b,c in res])
# ---- fig. 37 : droites x=log z1, y=log z2, x+y=log z3
I=lire(37); V=[1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,8.5,9,9.5,10]; L=np.log10
h=H([(0,0),(1,0),(0,1),(1,1)],[(50,998),(1014,998),(54,34),(1016,36)]); 
def mes(h,r):
    PA=[];PB=[];sens=[]
    for v in V:
        for s in np.linspace(.03,.97,14):
            for q,d0 in(((L(v),s),(1,0)),((s,L(v)),(0,1))):
                p=app(h,q)[0]; o=q[1] if d0==(1,0) else q[0]
                if min(abs(o-L(w)) for w in V)*960<4: continue
                if min(abs((q[0]+q[1])-L(w)) for w in list(range(2,11))+[x*10 for x in range(2,11)]+[1.5,2.5,3.5,4.5,5.5,6.5,7.5,8.5,9.5])*960<6: continue
                d=prof(I,p,d0,r)
                if d is not None: PA.append(q); PB.append((p[0]+d*d0[0],p[1]+d*d0[1])); sens.append((d0,v))
    return PA,PB,sens
for r in (6,5,4): PA,PB,_=mes(h,r); h=H(PA,PB)
hi=np.linalg.inv(h); res=[]
for z in list(range(2,11))+[10*x for x in range(2,10)]:
    for s in np.linspace(max(0,L(z)-1)+.03,min(1,L(z))-.03,16):
        q=(s,L(z)-s)
        if min(min(abs(q[0]-L(w)),abs(q[1]-L(w))) for w in V)*960<7: continue
        p=app(h,q)[0]; n=app(h,(q[0]+.01,q[1]+.01))[0]-p; n/=np.hypot(*n); d=prof(I,p,n,4)
        if d is not None: u=app(hi,p+d*n)[0]; res.append((z,10**(u.sum())/z-1))
R['37']=dict(**stat([100*x[1] for x in res]),unite='% sur le produit')
# ---- fig. 48 : point (z,n) : x=1/(1+z), y=-(z^3+n z^2)/(1+z) ; axe p en x=0, axe q en x=1
I=lire(48)
h=H([(0,0),(0,10),(0,-10),(1,0),(1,10),(1,-10)],[(132,1127),(137,48),(112,2207),(1206,1135),(1209,67),(1195,2220)])
Z=[.5,.6,.7,.8,.9,1,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.2,2.4,2.6,2.8,3,3.5,4]
pt=lambda z,n:(1/(1+z),-(z**3+n*z*z)/(1+z))
def mes48(h,r):
    PA=[];PB=[];E=[]
    for n in range(-10,11):
        for z in np.arange(.45,4.2,.03):
            x,y=pt(z,n)
            if not -9.6<y<9.6: continue
            if min(abs(x-1/(1+w)) for w in Z)*1088<9: continue     # trop près d'une verticale
            vois=[abs(pt(z,m)[1]-y) for m in(n-1,n+1)]
            if min(vois)*108<14: continue
            p=app(h,(x,y))[0]; q=app(h,pt(z+.01,n))[0]-p; q/=np.hypot(*q); nn=np.array((-q[1],q[0]))
            d=prof(I,p,nn,r)
            if d is not None: PA.append((x,y)); PB.append(p+d*nn); E.append((n,float(z),d))
    return PA,PB,E
h0=h
for r in (9,7,5,5):
    PA,PB,E=mes48(h,r); e=np.array([x[2] for x in E]); print('r',r,len(e),'méd',np.median(abs(e)).round(2),'signé',np.median(e).round(2))
    for q in((-11,0),(0,11)):
        for zz in((.45,1),(1,2),(2,4.2)):
            m=[x[2] for x in E if q[0]<=x[0]<q[1] and zz[0]<=x[1]<zz[1]]; print('   ',q,zz,len(m),np.percentile(m,[10,50,90]).round(1) if m else '')
    h=H(PA,PB)
PA,PB,E=mes48(h,5); hi=np.linalg.inv(h)
# erreur en z : à partir du point mesuré, z lu = 1/x-1 sur la courbe n -> on exprime l'écart normal en z le long de la droite index horizontale
ez=[]
for (x,y),b,(n,z,d) in zip(PA,PB,E):
    u=app(hi,b)[0]; ez.append(d)
R['48']=dict(**stat(ez),unite='px (image x2)',px_par_unite_p=float(np.hypot(*(app(h,(0,1))[0]-app(h,(0,0))[0]))),largeur=float(np.hypot(*(app(h,(1,0))[0]-app(h,(0,0))[0]))))
R['48h']=h.tolist()
# contrôle : axes p et q prédits
R['48axes']={str(q):app(h,q)[0].round(1).tolist() for q in[(0,0),(0,10),(0,-10),(1,0),(1,10),(1,-10)]}
for a in('35','37','48','48axes'): print(a,json.dumps(R[a],ensure_ascii=False)[:1500])
json.dump(R,open('mesures.json','w'))
