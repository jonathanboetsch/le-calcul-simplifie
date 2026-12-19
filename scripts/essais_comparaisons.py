import sys; sys.path.insert(0,'essais')
from cand import *
P={34:(.50,.93,1.15),46:(.50,.92,1.2),54:(.42,.93,1.15),57:(.40,.95,1.1),9:(.48,.90,1.2),39:(.50,.91,1.2),41:(.48,.91,1.2),59:(.45,.92,1.2),60:(.42,.92,1.2),23:(.40,.95,1.1),44:(.50,.94,1.1),48:(.48,.93,1.1)}
def jux(f,box=None,z=1.0):
    n,b,g=P[f]; a,c,raw=cand(f,n,b,g); cv2.imwrite(f'essais/d{f}.png',c)
    A=cv2.resize(a,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_CUBIC)
    L=[raw,A,c]
    if box: x0,y0,x1,y1=box; h,w=c.shape; L=[q[int(y0*h):int(y1*h),int(x0*w):int(x1*w)] for q in L]
    L=[cv2.resize(q,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC) for q in L]
    h,w=L[0].shape
    return (np.hstack if w<h*1.6 else np.vstack)([np.pad(q,4,constant_values=90) for q in L])
for name,f,box,z in [('a',46,(.6,0,1,.75),1.7),('b',34,None,1),('c',57,(.5,0,1,1),1.6),('d',39,None,1),('e',9,(0,0,1,.6),.9),('f',48,(0,.3,.6,.55),1),('g',44,(0,0,.45,.45),1),('h',23,None,.8)]:
    cv2.imwrite(f'essais/z{name}.png',jux(f,box,z))
for f in (54,59,60,41): jux(f)
