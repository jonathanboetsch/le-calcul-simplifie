import sys,json,cv2,numpy as np
sys.path.insert(0,'projet/scripts'); import restaurer_figures as R
r=json.load(open('essais/recalage.json')); med='projet/epub/EPUB/media'
traits=[4,5,9,16,23,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54,55,56,57,58,59,60]
def cand(f,noir=.3,blanc=.94,gamma=1.0,k=25,ech=2.0):
    a=cv2.imread(f'{med}/fig{f}.png',0); n,p,rot,M=r[str(f)]; M=np.array(M); e=np.hypot(M[0,0],M[1,0])
    g=cv2.imread(f'nat/{p}.png',0); g=cv2.rotate(g,rot) if rot is not None else g
    t=g.astype(np.float32)/R.papier(g,k).astype(np.float32)
    s=1/(e*ech); W,H=round(a.shape[1]*e*ech),round(a.shape[0]*e*ech)
    S=np.array([[s,0,(s-1)/2],[0,s,(s-1)/2],[0,0,1]]); N=np.vstack([M,[0,0,1]])@S
    o=cv2.warpAffine(t,N[:2],(W,H),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    raw=cv2.warpAffine(g,N[:2],(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    return a,R.niveaux(o,noir,blanc,gamma),raw
if __name__=='__main__':
    for f in traits:
        a,c,raw=cand(f); cv2.imwrite(f'essais/c{f}.png',c); A=cv2.resize(a,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_AREA if a.shape[0]>c.shape[0] else cv2.INTER_CUBIC)
        b=np.full((c.shape[0],14),128,np.uint8)
        cv2.imwrite(f'essais/v{f}.png',np.hstack([raw,b,A,b,c]) if c.shape[1]<1000 or c.shape[0]>c.shape[1]*.6 else np.vstack([raw,b[:14].repeat(1,1) if 0 else np.full((14,c.shape[1]),128,np.uint8),A,np.full((14,c.shape[1]),128,np.uint8),c]))
