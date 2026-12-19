"""valider.py ANCIEN.epub NOUVEAU.epub DOSSIER_CAPTURES : EPUBCheck, liens, notes, non-régression, rendu 320/390."""
import sys,zipfile,re,posixpath,collections,os,tempfile,difflib
from lxml import etree
old,new,cap=sys.argv[1:4]; X='{http://www.w3.org/1999/xhtml}'; EP='{http://www.idpf.org/2007/ops}type'
def charge(p):
    z=zipfile.ZipFile(p); assert z.testzip() is None; i=z.infolist()[0]; assert i.filename=='mimetype' and i.compress_type==0
    return z,{n:etree.fromstring(z.read(n)) for n in z.namelist() if n.endswith(('.xhtml','.ncx'))}
def stats(D):
    ids={n:set() for n in D}; dup=[]; c=collections.Counter()
    for n,t in D.items():
        for e in t.iter():
            if not isinstance(e.tag,str): continue
            if e.get('id'):
                if e.get('id') in ids[n]: dup.append((n,e.get('id')))
                ids[n].add(e.get('id'))
            r=e.get('role') or ''; k=e.get('class') or ''
            if e.get(EP)=='noteref': c['appels']+=1
            if r=='doc-backlink': c['retours']+=1
            if e.tag==X+'figure': c['figures']+=1
            if e.tag==X+'aside' and 'fiche' in k.split(): c['encarts']+=1
            if r=='doc-pagebreak': c['repères']+=1
    return ids,dup,c
z0,D0=charge(old); z1,D1=charge(new)
for z,D,l in((z0,D0,'ancien'),(z1,D1,'nouveau')):
    ids,dup,c=stats(D); N=set(z.namelist()); casse=[];nl=0
    for n,t in D.items():
        for e in t.iter():
            for a in('href','src'):
                h=e.get(a) if isinstance(e.tag,str) else None
                if not h or re.match(r'https?:|mailto:',h): continue
                nl+=1; f,_,q=h.partition('#'); f=posixpath.normpath(posixpath.join(posixpath.dirname(n),f)) if f else n
                if f not in N or (q and q not in ids.get(f,())): casse.append((n,h))
    print(l,dict(c),'liens',nl,'cassés',casse[:5],'ids doubles',dup[:5])
# notes : réciprocité
bad=0
for n,t in D1.items():
    M={e.get('id'):e for e in t.iter() if isinstance(e.tag,str) and e.get('id')}
    for e in t.iter(X+'a'):
        if e.get(EP)=='noteref':
            a=M.get(e.get('href')[1:]); bad+= a is None or not any(x.get('href')=='#'+e.get('id') for x in a.iter(X+'a'))
print('notes non réciproques',bad)
# non-régression du texte
tx=lambda t:re.sub(r'[ \n\t]+',' ',''.join(t.find(X+'body').itertext()))
for n in D0:
    if not n.endswith('.xhtml'): continue
    a,b=tx(D0[n]),tx(D1[n])
    if a!=b: print('modifié :',n,len(a),'->',len(b))
# typographie
s=''.join(tx(D1[n]) for n in D1 if n.endswith('.xhtml') and 'nav' not in n)
print('espaces sécables avant ponctuation',re.findall(r'.{12} [;:!?»%].{5}',s)[:8],'après «',len(re.findall('« ',s)),'apostrophes droites',re.findall(r".{10}'.{6}",s)[:5],'doubles',len(re.findall(r'\[\[|\]\]',s)))
from epubcheck import EpubCheck
r=EpubCheck(new); k=r.checker; print('EPUBCheck',k.checkerVersion,'fatal',k.nFatal,'err',k.nError,'av',k.nWarning)
# rendu
from playwright.sync_api import sync_playwright
d=tempfile.mkdtemp(); z1.extractall(d); os.makedirs(cap,exist_ok=True); pb=0
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (320,390):
        pg=b.new_page(viewport={'width':w,'height':800})
        for n in D1:
            if not n.endswith('.xhtml'): continue
            pg.goto('file://'+d+'/'+n); sw=pg.evaluate('document.documentElement.scrollWidth'); ko=pg.evaluate('[...document.images].filter(i=>!i.complete||!i.naturalWidth||i.getBoundingClientRect().right>innerWidth+1||Math.abs(i.width/i.height/(i.naturalWidth/i.naturalHeight)-1)>.02).length')
            if sw>w or ko: pb+=1; print('RENDU',w,n,sw,ko)
            if w==390: pg.screenshot(path=f'{cap}/{os.path.basename(n)[:-6]}.png',full_page=True)
    b.close()
print('anomalies de rendu',pb)
