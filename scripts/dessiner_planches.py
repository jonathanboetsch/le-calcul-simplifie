"""dessiner_planches.py SORTIE : planches A4 (PDF vectoriel) et figures de l'EPUB."""
import sys,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image
O=sys.argv[1]; plt.rcParams.update({'font.family':'serif','font.serif':['Liberation Serif'],'mathtext.fontset':'stix','pdf.fonttype':42})
def feuille():
    f=plt.figure(figsize=(210/25.4,297/25.4)); a=f.add_axes([0,0,1,1]); a.set_xlim(0,210); a.set_ylim(297,0); a.axis('off'); return f,a
def pied(a,t):
    a.plot([80,130],[286,286],'k',lw=1); [a.plot([x,x],[284.5,287.5],'k',lw=1) for x in(80,130)]; a.text(105,291,'Contrôle : ce trait doit mesurer 50 mm (imprimer à 100 %).',ha='center',fontsize=8)
    a.text(105,10,t,ha='center',fontsize=14,fontweight='bold')
def neper(a,x0,y0,c,ds,ms=range(1,10)):
    for i,d in enumerate(['×']+list(ds)):
        x=x0+i*c; a.add_patch(plt.Rectangle((x,y0),c,c*(len(ms)+1),fill=False,lw=1.4)); a.text(x+c/2,y0+c/2,str(d),ha='center',va='center',fontsize=c*1.25,fontweight='bold')
        for j,m in enumerate(ms):
            y=y0+(j+1)*c; a.plot([x,x+c],[y,y],'k',lw=.8)
            if i==0: a.text(x+c/2,y+c/2,str(m),ha='center',va='center',fontsize=c*1.1); continue
            a.plot([x+c,x],[y,y+c],'k',lw=.5); p=d*m; a.text(x+c*.27,y+c*.3,str(p//10),ha='center',va='center',fontsize=c*.95); a.text(x+c*.73,y+c*.72,str(p%10),ha='center',va='center',fontsize=c*.95)
def genaille(a,x0,y0,w,h,ds,ms,fs,tete=9):
    H=sum(ms)*h+tete; g=w*.27
    a.add_patch(plt.Rectangle((x0,y0),w,H,fill=False,lw=1.4)); a.text(x0+w*.36,y0+tete/2,'×',ha='center',va='center',fontsize=fs*1.5)
    for i,d in enumerate(ds):
        x=x0+(i+1)*w; a.add_patch(plt.Rectangle((x,y0),w,H,fill=False,lw=1.4)); a.text(x+w/2,y0+tete/2,str(d),ha='center',va='center',fontsize=fs*1.8,fontweight='bold')
        a.plot([x+w-g]*2,[y0+tete,y0+H],'k',lw=.5)
    a.plot([x0+w-g]*2,[y0+tete,y0+H],'k',lw=.5); y=y0+tete
    for m in ms:
        a.plot([x0,x0+w*(len(ds)+1)],[y,y],'k',lw=1.2); a.text(x0+w*.36,y+m*h/2,str(m),ha='center',va='center',fontsize=fs*1.5,fontweight='bold')
        for r in range(m):
            a.text(x0+w-g/2,y+(r+.5)*h,str(r),ha='center',va='center',fontsize=fs)
            for i,d in enumerate(ds): a.text(x0+(i+2)*w-g/2,y+(r+.5)*h,str((d*m+r)%10),ha='center',va='center',fontsize=fs)
        for i,d in enumerate(ds):
            x=x0+(i+1)*w
            for c in sorted({(d*m+r)//10 for r in range(m)}):
                rs=[r for r in range(m) if (d*m+r)//10==c]; a.fill([x,x+w-g,x+w-g],[y+(c+.5)*h,y+rs[0]*h,y+(rs[-1]+1)*h],'.25',lw=0)
        y+=m*h
with PdfPages(O+'/planches_a_imprimer.pdf') as pdf:
    for k in(1,2):
        f,a=feuille(); pied(a,f'Bâtons de Néper : jeu {k} sur 2. Découper selon les traits verticaux épais.'); neper(a,11.5,35,17,range(10)); pdf.savefig(f); plt.close(f)
    for k in(1,2):
        f,a=feuille(); pied(a,f'Réglettes de Genaille : jeu {k} sur 2. Découper selon les traits verticaux épais.'); genaille(a,11.5,16,17,5.6,range(10),range(2,10),8.5); pdf.savefig(f); plt.close(f)
    f,a=feuille(); pied(a,'Multiplication par points alignés : poser une règle de $z_1$ à $z_2$, lire au centre.')
    L=np.log10; Y=lambda t:272-245*t
    for x,vals,maj,s,fct in((25,np.arange(1,10.001,.05),range(1,11),-1,L),(185,np.arange(1,10.001,.05),range(1,11),1,L),(105,np.r_[np.arange(1,2,.05),np.arange(2,10,.1),np.arange(10,20,.5),np.arange(20,100.1,1)],[1,2,3,4,5,6,7,8,9,10,12,15,20,25,30,40,50,60,70,80,90,100],1,lambda v:L(v)/2)):
        a.plot([x,x],[Y(0),Y(1)],'k',lw=.8)
        for v in vals: e=abs(v*2-round(v*2))<1e-6 and v<=10 or abs(v/5-round(v/5))<1e-6; a.plot([x,x+s*(2.6 if e else 1.5)],[Y(fct(v))]*2,'k',lw=.4)
        for v in maj: a.plot([x,x+s*4],[Y(fct(v))]*2,'k',lw=.9); a.text(x+s*5.5,Y(fct(v)),str(v),ha='left' if s>0 else 'right',va='center',fontsize=11)
    for x,t in((25,'$z_1$'),(105,'$z_1 z_2$'),(185,'$z_2$')): a.text(x,21,t,ha='center',fontsize=15)
    pdf.savefig(f); plt.close(f)
def fig(n,w,h,g):
    f=plt.figure(figsize=(w/25,h/25)); a=f.add_axes([0,0,1,1]); a.set_xlim(0,w); a.set_ylim(h,0); a.axis('off'); g(a); f.savefig(f'{O}/{n}.png',dpi=200,facecolor='white'); plt.close(f); Image.open(f'{O}/{n}.png').convert('L').quantize(16).save(f'{O}/{n}.png',optimize=True)
fig('atelier_neper',88,60,lambda a:neper(a,2,2,21*.66 and 14,[3,6,5],range(6,9)))
def ge(a):
    genaille(a,2,2,20,7,[4,2,4,5,7],[8],13,tete=12)
    r=0; w=20;h=7
    for i,d in reversed(list(enumerate([4,2,4,5,7]))):
        a.add_patch(plt.Circle((2+(i+2)*w-w*.135,14+(r+.5)*h),2.9,fill=False,lw=1.8)); r=(d*8+r)//10
    a.add_patch(plt.Circle((2+w-w*.135,14+(r+.5)*h),2.9,fill=False,lw=1.8))
fig('atelier_genaille',124,72,ge)
