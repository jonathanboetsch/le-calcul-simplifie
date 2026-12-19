"""dessiner_abaques.py SORTIE MEDIA MESURES.json : fig. 35, 37, 48 recalculées (SVG + PNG gris) et superposition."""
import sys,json,math,numpy as np,cv2
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
O,MED,MES=sys.argv[1:4]
plt.rcParams.update({'font.family':'serif','font.serif':['Liberation Serif'],'mathtext.fontset':'stix','font.size':17,'svg.fonttype':'path','axes.linewidth':1.2})
def sauve(f,n):
    f.savefig(f'{O}/{n}.svg',facecolor='white'); f.savefig(f'{O}/{n}.png',dpi=150,facecolor='white'); plt.close(f)
    im=Image.open(f'{O}/{n}.png').convert('L').quantize(16); im.save(f'{O}/{n}.png',optimize=True)
fr=lambda v:(f'{v:g}').replace('.',',').replace('-','−')
# --- 35
k=0.476936276; f,a=plt.subplots(figsize=(9,8.6)); f.subplots_adjust(.11,.09,.97,.97)
r=np.linspace(0,4,400); a.plot(r,[1000*math.erf(k*x) for x in r],'k',lw=2.6)
a.set_xlim(0,4); a.set_ylim(0,1000); a.set_xticks(range(5)); a.set_yticks(range(0,1001,100)); a.set_xticks(np.arange(0,4,.1),minor=True); a.set_yticks(range(0,1000,20),minor=True)
a.grid(which='major',color='.55',lw=.9); a.grid(which='minor',color='.85',lw=.5); a.set_xlabel('écart rapporté à l’écart probable, ρ',fontsize=20); a.set_ylabel('nombre N d’écarts inférieurs, sur 1 000',fontsize=20)
for x in (1,2,3):
    y=1000*math.erf(k*x); a.plot([x,x,0],[0,y,y],'k--',lw=1.5); a.plot(x,y,'ko',ms=9); a.annotate(f'ρ = {x} : N = {y:.0f}',(x,y),(x+.1,y-58),fontsize=20,bbox=dict(fc='white',ec='none',pad=2))
sauve(f,'abaque35')
# --- 37 : lignes concourantes
L=np.log10; f,a=plt.subplots(figsize=(9,9)); f.subplots_adjust(.08,.08,.97,.97)
V=[1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,8.5,9,9.5,10]
for v in V: c=dict(color='.45' if v==int(v) else '.78',lw=1); a.plot([L(v)]*2,[0,1],**c); a.plot([0,1],[L(v)]*2,**c)
for z in list(range(2,11))+[10*i for i in range(2,10)]:
    s=np.array([max(0,L(z)-1),min(1,L(z))]); a.plot(s,L(z)-s,'k',lw=1.5); m=L(z)/2; a.text(m,m,str(z),rotation=-45,ha='center',va='center',fontsize=16,bbox=dict(fc='white',ec='none',pad=1))
a.plot([L(3)]*2,[0,L(4)],'k--',lw=3); a.plot([0,L(3)],[L(4)]*2,'k--',lw=3); a.plot([L(3)],[L(4)],'ko',ms=12)
s=np.array([L(12)-1,1]); a.plot(s,L(12)-s,'k:',lw=2.6); a.text(.83,L(12)-.83+.005,'12',rotation=-45,ha='center',va='center',fontsize=19,fontweight='bold',bbox=dict(fc='white',ec='none',pad=1))
a.set_xticks([L(i) for i in range(1,11)],range(1,11)); a.set_yticks([L(i) for i in range(1,11)],range(1,11)); a.set_xlim(0,1); a.set_ylim(0,1); a.set_aspect('equal'); a.set_xlabel('$z_1$',fontsize=24); a.set_ylabel('$z_2$',fontsize=24,rotation=0,labelpad=10); a.tick_params(labelsize=19,length=0)
sauve(f,'abaque37')
# --- 37 bis : points alignés
f,a=plt.subplots(figsize=(9,9)); f.subplots_adjust(.01,.01,.99,.99); a.axis('off')
def ech(x,fct,vals,sens,maj,fs=19):
    for v in vals:
        g=v in maj; a.plot([x,x+sens*(.028 if g else .016)],[fct(v)]*2,'k',lw=1.4 if g else .8)
        if g: a.text(x+sens*.042,fct(v),fr(v),ha='left' if sens>0 else 'right',va='center',fontsize=fs)
d=[round(x,1) for x in np.arange(1,10.01,.1)]; ech(0,L,d,-1,range(1,11)); ech(1,L,d,1,range(1,11))
d3=[round(x,1) for x in np.arange(1,10,.2)]+[round(x) for x in range(10,101,2)]+[15,25]; ech(.5,lambda v:L(v)/2,d3,1,[1,2,3,4,5,6,8,10,15,20,30,40,50,60,80,100],17)
for x in(0,.5,1): a.plot([x,x],[0,1],'k',lw=2)
a.plot([0,1],[L(3),L(4)],'k--',lw=2.4); a.plot([0,.5,1],[L(3),L(12)/2,L(4)],'ko',ms=11); a.text(.48,L(12)/2+.035,'12',fontsize=24,fontweight='bold',ha='right')
for x,t in((0,'$z_1$'),(.5,'$z_3=z_1z_2$'),(1,'$z_2$')): a.text(x,1.055,t,ha='center',fontsize=24)
a.set_xlim(-.14,1.14); a.set_ylim(-.04,1.1); sauve(f,'abaque37bis')
# --- 48
f,a=plt.subplots(figsize=(9,13)); f.subplots_adjust(.01,.01,.99,.99); a.axis('off')
for z in [.1,.2,.3,.4,.5,.6,.7,.8,.9,1,1.2,1.4,1.6,1.8,2,2.5,3,3.5,4,5,6,8,10]:
    x=1/(1+z); g=z in(.2,.5,1,2,3,5,10); lo=max(-10,-(z**3+10*z*z)/(1+z)); hi=min(10,-(z**3-10*z*z)/(1+z)); a.plot([x,x],[lo,hi],color='.35' if g else '.72',lw=1.1 if g else .8)
    if g: a.text(x,-.12 if 0 else .16,fr(z),ha='center',va='bottom',fontsize=18,bbox=dict(fc='white',ec='none',pad=1),zorder=6)
for n in range(-10,11):
    z=np.r_[np.linspace(.001,2,400),np.linspace(2,10,900)]; x=1/(1+z); y=-(z**3+n*z*z)/(1+z); y[abs(y)>10]=np.nan; a.plot(x,y,'k',lw=1.9 if n%5==0 else 1.0)
for n,zz in {-10:.95,-8:1.15,-6:1.45,-4:1.75,-3:1.6,-2:1.2,0:1.75,2:1.45,4:1.15,6:1.02,10:.83}.items():
    a.text(1/(1+zz),-(zz**3+n*zz*zz)/(1+zz),fr(n),fontsize=16,style='italic',ha='center',va='center',bbox=dict(fc='white',ec='none',pad=1),zorder=6)
for x,s,t in((0,-1,'p'),(1,1,'q')):
    a.plot([x,x],[-10,10],'k',lw=2)
    for v in np.arange(-10,10.01,.2):
        g=abs(v-round(v))<1e-6; a.plot([x,x+s*(.022 if g else .011)],[v,v],'k',lw=1.3 if g else .7)
        if g: a.text(x+s*.03,v,fr(round(v)+0),ha='left' if s>0 else 'right',va='center',fontsize=18)
    a.text(x,10.5,f'${t}$',ha='center',fontsize=28)
a.plot([0,1],[0,0],'k',lw=1.2)
for p,q,z,n,m in((2,-6,1.4562,0,'A'),(-2.16,-3.2,1.6,1,'B')):
    a.plot([0,1],[p,q],'k--',lw=2); x=1/(1+z); y=p+(q-p)*x; a.plot([0,1],[p,q],'ko',ms=8); a.plot(x,y,'ko',ms=12,zorder=7); a.annotate(m,(x,y),(x+.02,y+.22),fontsize=24,fontweight='bold',zorder=8,bbox=dict(fc='white',ec='none',pad=1))
a.text(.1,10.5,'$z$ : verticales      $n$ : courbes',fontsize=19)
a.set_xlim(-.1,1.1); a.set_ylim(-10.3,11.1); sauve(f,'abaque48')
# --- superposition 48
h=np.array(json.load(open(MES))['48h']); im=cv2.imread(f'{MED}/fig48.png',0); im=255-((255-im)*.42).astype(np.uint8)
def pr(P): Q=np.c_[P,np.ones(len(P))]@h.T; return Q[:,:2]/Q[:,2:]
for n in range(-10,11):
    z=np.r_[np.arange(.15,1,.005),np.arange(1,4.5,.01)]; P=np.c_[1/(1+z),-(z**3+n*z*z)/(1+z)]; Q=pr(P[abs(P[:,1])<9.9])
    c=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; u=np.arange(0,c[-1],1.5); X=np.c_[np.interp(u,c,Q[:,0]),np.interp(u,c,Q[:,1])]
    for i in range(0,len(X)-9,15): cv2.polylines(im,[(X[i:i+8]*16).round().astype(np.int32)],False,0,2,cv2.LINE_AA,4)
cv2.imwrite(f'{O}/superposition48.png',im[470:1720,290:1290]); Image.open(f'{O}/superposition48.png').quantize(16).save(f'{O}/superposition48.png',optimize=True)
