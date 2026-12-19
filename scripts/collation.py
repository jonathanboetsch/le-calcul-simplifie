"""collation.py : compare collation/pNNN.txt (lecture aveugle de l'image, NNN = page PDF) au texte de l'EPUB. Notation : _ indice, ^ exposant."""
import re,html,glob,difflib,os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B={}
for f in glob.glob(R+'/epub/EPUB/text/*.xhtml'):
    s=open(f).read(); s=s[s.index('<body'):]
    if 'doc-pagebreak' not in s: continue
    nt={m[1]:m[2] for m in re.finditer(r'<aside[^>]*footnote[^>]*?id="([^"]+)"[^>]*>(.*?)</aside>',s,re.S)}
    s=re.sub(r'<aside.*?</aside>|<figcaption.*?</figcaption>|<p class="renvoi-ed">.*?</p>|<span class="(?:ed-num|renvois)">.*?</span>|<section class="notes">\s*<h3>.*?</h3>',lambda m:' Fig. '+re.search(r'\d+',re.sub('<[^>]+>','',m[0]))[0]+'. ' if m[0].startswith('<figc') else ' ',s,flags=re.S)
    cur=None
    for x in re.split(r'(<span\b[^>]*doc-pagebreak[^>]*>\d+</span>)',s):
        if 'doc-pagebreak' in x[:300]: cur=int(re.search(r'>(\d+)</span>',x)[1]); B[cur]=['','']; continue
        if cur:
            def ap(m):
                h=re.search(r'href="#([^"]+)"',m[0]); B[cur][1]+=' '+re.sub(r'<a\b[^>]*doc-backlink[^>]*>.*?</a>\.?','',nt.get(h[1],''),flags=re.S); return ''
            B[cur][0]+=re.sub(r'<a\b[^>]*noteref[^>]*>.*?</a>',ap,x,flags=re.S)
def plat(s):
    s=re.sub(r'<sub>','_',s); s=re.sub(r'<sup>','^',s); s=re.sub(r'</su[bp]>|</?(?:em|i|b|strong|a|span)\b[^>]*>','',s); return html.unescape(re.sub('<[^>]+>',' ',s))
def mots(s):
    s=s.replace('’',"'").replace('′',"'").replace('…','...').replace('µ','μ').replace('–','−').replace('—','−')
    s=re.sub(r'\[\d+ · suite[^\]]*\]',' ',s); s=re.sub(r'\s+([_^])',r'\1',s)
    s=re.sub(r'([=+−(),;:.]|\.\.\.)',r' \1 ',s); s=re.sub(r'\. +\. +\.','...',s)
    return s.split()
T=0
for f in sorted(glob.glob(R+'/collation/p*.txt')):
    p=int(re.search(r'p(\d+)',os.path.basename(f))[1]); t=open(f).read(); S=re.findall(r'^SUITE (.*)$',t,re.M); a=mots(re.sub(r'^SUITE .*$','',t,flags=re.M).replace('NOTES',' ')); b=mots(plat(B[p][0]+' '+B[p][1]))
    # les mots formés de symboles collés ou séparés sont comparés sans espaces
    sm=difflib.SequenceMatcher(None,a,b,False); E=[]
    for o,i,j,k,l in sm.get_opcodes():
        if o!='equal' and ''.join(a[i:j])!=''.join(b[k:l]): E.append((' '.join(a[max(0,i-3):i]),' '.join(a[i:j]),' '.join(b[k:l]),' '.join(a[j:j+3])))
    for x in S:  # fin d'une note commencée page précédente
        if ''.join(mots(x)) not in ''.join(mots(plat(B[p-1][1]))): E.append(('note continuée',x,'introuvable telle quelle',''))
    print(f'== PDF {p} : {len(a)} éléments, {len(E)} écarts'); T+=len(E)
    for e in E: print('   …%s [image: %s | EPUB: %s] %s…'%e)
print('total',T)
