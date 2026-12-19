"""Recalage d'une figure existante sur la page native du fac-similé, puis
aplanissement du fond (division par le papier estimé). Aucun seuillage, aucun
trait ajouté : sortie = fonction monotone locale des pixels du scan.
usage : restaurer_figures.py PAGES_NATIVES MEDIA SORTIE fig[:page[:echelle]] ..."""
import sys,cv2,numpy as np,os
def page(d,n): return cv2.imread(f'{d}/{n}.png')
def papier(g,k):
    m=cv2.morphologyEx(cv2.GaussianBlur(g,(3,3),0),cv2.MORPH_CLOSE,np.ones((k,k),np.uint8))
    return cv2.GaussianBlur(m,(0,0),k/2)
def niveaux(r,noir,blanc,gamma=1.0):
    x=np.clip((r-noir)/(blanc-noir),0,1)**gamma
    return (x*255).round().astype(np.uint8)
def recaler(anc,g):
    """similitude ancien -> natif, par SIFT"""
    s=cv2.SIFT_create(6000); best=None
    for f in (1.0,.5,.35):
        a=cv2.resize(anc,None,fx=f,fy=f,interpolation=cv2.INTER_AREA) if f<1 else anc
        k1,d1=s.detectAndCompute(a,None); k2,d2=s.detectAndCompute(g,None)
        if d1 is None: continue
        m=[p[0] for p in cv2.BFMatcher().knnMatch(d1,d2,k=2) if len(p)==2 and p[0].distance<.8*p[1].distance]
        if len(m)<6: continue
        A=np.float32([k1[q.queryIdx].pt for q in m])/f; B=np.float32([k2[q.trainIdx].pt for q in m])
        M,inl=cv2.estimateAffinePartial2D(A,B,ransacReprojThreshold=2.0)
        if M is not None and (best is None or inl.sum()>best[1]): best=(M,int(inl.sum()))
    return best
def restaurer(anc,nat,ech=None,noir=.25,blanc=.93,gamma=1.0,k=31):
    g=cv2.cvtColor(nat,cv2.COLOR_BGR2GRAY)
    b=recaler(anc,g)
    if b is None: return None
    M,n=b; e=np.hypot(M[0,0],M[1,0])          # px natifs par px ancien
    r=g.astype(np.float32)/papier(g,k).astype(np.float32)
    ech=ech or 2.0; f=1/(e*ech)               # taille de sortie
    W,H=int(round(anc.shape[1]*e*ech)),int(round(anc.shape[0]*e*ech))
    S=np.float64([[f*e*1/e,0,0],[0,f*e*1/e,0],[0,0,1]])
    M3=np.vstack([M,[0,0,1]])@S
    o=cv2.warpAffine(r,M3[:2],(W,H),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    return niveaux(o,noir,blanc,gamma),n,1/e,M
