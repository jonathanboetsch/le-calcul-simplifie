"""localiser_figures.py NATIF MEDIA SORTIE.json : page native et similitude de chaque figure."""
import sys,json,cv2,numpy as np,re
sys.path.insert(0,__file__.rsplit('/',1)[0]); import restaurer_figures as R
nat,media,out=sys.argv[1:4]
pg={4:43,5:46,6:48,7:53,8:54,9:55,10:62,11:65,12:66,13:70,14:74,15:75,16:77,17:77,18:79,19:80,20:83,21:85,22:89,23:90,24:92,25:96,26:101,27:102,28:105,29:107,30:115,31:115,32:120,33:120,34:133,35:134,36:135,37:136,38:138,39:141,40:141,41:141,42:143,43:144,44:147,45:148,46:149,47:150,48:153,49:161,50:162,51:163,52:163,53:164,54:165,55:166,56:168,57:171,58:177,59:179,60:182,61:184,62:185,63:191,64:192,65:194,66:196}
res={}
for f,p in pg.items():
    a=cv2.imread(f'{media}/fig{f}.png',0); best=None
    for q in (p,p+1,p-1,p+2,p-2):
        g=cv2.imread(f'{nat}/{q}.png',0)
        if g is None: continue
        for rot in ((None,0,2) if f in(17,25,32,57) else (None,)):
            im=cv2.rotate(g,rot) if rot is not None else g
            b=R.recaler(a,im)
            if b and (best is None or b[1]>best[0]): best=(b[1],q,rot,b[0].tolist())
        if best and best[0]>60: break
    res[f]=best; M=np.array(best[3]); print(f,'page',best[1],'inl',best[0],'agr.',round(1/np.hypot(M[0,0],M[1,0]),2),'rot',best[2],flush=True)
json.dump(res,open(out,'w'))
