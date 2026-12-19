"""carte.py : pages, appels et notes de l'EPUB ; texte par page (corps / notes)."""
import re,glob,os
ORD=['ch001','ch002','ch003','ch004','ch006','ch007','p1-calcul-mecanique-p053-073','p1-calcul-mecanique-p074-083','p2-calcul-graphique','p3-calcul-graphomecanique','p4-calcul-nomographique','p5-calcul-nomomecanique','p6-resume-conclusions','annexe-tchebichef','annexe-scheutz','annexe-logarithmes','repertoire-bibliographique','note-additionnelle']
def lire(d):
    pages={}; notes={}; corps={}; tn={}; cur=None
    for f in ORD:
        p=f'{d}/{f}.xhtml'
        if not os.path.exists(p): continue
        s=open(p).read(); s=s[s.index('<body'):]
        N={}
        for m in re.finditer(r'<aside[^>]*\bid="([^"]+)"[^>]*>(.*?)</aside>',s,re.S):
            if 'footnote' in m[0][:200]: N[m[1]]=m[2]
        b=re.sub(r'<aside.*?</aside>','',s,flags=re.S)
        for m in re.finditer(r'<span\b[^>]*role="doc-pagebreak"[^>]*>\d+</span>|<a\b[^>]*noteref[^>]*>.*?</a>|[^<]+|<[^>]*>',b,re.S):
            t=m[0]
            if 'doc-pagebreak' in t:
                cur=re.search(r'title="([^"]+)"',t)[1]; pages[cur]=(f,re.search(r'\bid="([^"]+)"',t)[1]); corps.setdefault(cur,'')
            elif 'noteref' in t[:200]:
                h=re.search(r'href="#([^"]+)"',t)[1]; k=sum(1 for x in notes if x[0]==cur)+1
                notes[(cur,k)]=(f,h); tn[(cur,k)]=re.sub(r'<[^>]+>','',N.get(h,''))
            elif not t.startswith('<') and cur: corps[cur]+=t
            elif cur: corps[cur]+=' ' if t.startswith(('</p','</h','</li','<br')) else ''
    return pages,notes,corps,tn
