"""eclaircir_photos.py PAGES_NATIVES SORTIE : photographies sombres, reprises du scan natif.
Blanc du papier lu autour de la figure, léger lissage de la trame (gaussien, 0,7 px natif ; 0,4 px si petits textes),
agrandissement x2 (Lanczos), puis UNE courbe de tons monotone par image, qui ouvre les ombres.
Aucun procédé local, aucune retouche, rien d'inventé."""
import sys,json,cv2,numpy as np,os
NAT,OUT=sys.argv[1:3]; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=json.load(open(R+'/sources/recalage.json'))
FIG=sys.argv[3:] or ['7','12','13','14','22','27','61','62','65']  # essayées sans gain : 8, 15, 26, 66
DOUX={'13','22','27'}  # petits textes gravés : lissage et courbe réduits
import subprocess,tempfile
for k in FIG:
    inl,page,_,M=D[k]; M=np.float64(M)
    raw=subprocess.run(['git','-C',R,'show',f'base-v0.11.3:epub/EPUB/media/fig{k}.png'],capture_output=True).stdout
    h,w=cv2.imdecode(np.frombuffer(raw,np.uint8),0).shape
    g=cv2.imread(f'{NAT}/{page}.png',0).astype(np.float32); e=np.hypot(M[0,0],M[1,0]); S=2
    W,H=round(w*e*S),round(h*e*S)
    A=np.vstack([M,[0,0,1]])@np.diag([1/(e*S),1/(e*S),1])
    # papier : plan ajusté sur les pixels clairs de la page, autour de la figure
    c=M@np.array([[0,w,w,0],[0,0,h,h],[1,1,1,1]]); x0,y0=np.maximum(c.min(1)-60,0).astype(int); x1,y1=(c.max(1)+60).astype(int)
    z=cv2.GaussianBlur(g,(0,0),3)[y0:y1,x0:x1]; yy,xx=np.mgrid[y0:y0+z.shape[0],x0:x0+z.shape[1]]
    t=np.percentile(z[(z<245)],80); m=(z>t)&(z<235); X=np.c_[xx[m],yy[m],np.ones(m.sum())]
    for _ in range(3):
        p,*_r=np.linalg.lstsq(X,z[m],rcond=None); res=np.abs(z-(p[0]*xx+p[1]*yy+p[2])); m=(res<8)&(z>t-25)&(z<240); X=np.c_[xx[m],yy[m],np.ones(m.sum())]
    Y,XX=np.mgrid[0:g.shape[0],0:g.shape[1]]; pap=p[0]*XX+p[1]*Y+p[2]
    r=cv2.GaussianBlur(g,(0,0),.4 if k in DOUX else .7)/pap.astype(np.float32)
    o=cv2.warpAffine(r,A[:2],(W,H),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    n,b=np.percentile(o,.3),.96; x=np.clip((o-n)/(b-n),0,1)
    med=np.median(x[x<.85]); gam=float(np.clip(np.log(.42)/np.log(med),.8 if k in DOUX else .6,1)); y=x**gam
    cv2.imwrite(f'{OUT}/fig{k}.png',(y*255).round().astype(np.uint8)); print(k,page,(W,H),'papier',round(float(np.median(pap))),'noir %.2f gamma %.2f médiane %.2f'%(n,gam,med))
