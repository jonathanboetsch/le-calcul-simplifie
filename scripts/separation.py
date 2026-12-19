# exécuté par paquet.py juste avant le zip : sépare le livre de 1928 des ajouts de l'éditeur numérique
AJ=['postface','abaques-recalcules','ateliers','notices','glossaire','concordance-index','table-fiches','table-illustrations','index-machines','parcours-thematiques','chronologie','ch005']
BAND=f'<p class="bandeau-ed">Complément de l’éditeur numérique, 2026</p>'
# 1. index des noms : la concordance devient une page à part ; les signes ajoutés sont étiquetés
f_=TX+'/index-noms.xhtml'; s=open(f_).read(); i=s.index('<section id="obs-index"'); j=s.index('</section>',i)+10
conc=s[i:j]; s=s[:i]+s[j:]
DAG=re.compile(r'\s*<a class="edit" href="#obs-index"[^>]*>†</a>'); nb=len(DAG.findall(s))
def nom(m):
    t=m[0]; L=[]
    k=re.search(r' <a href="(notices\.xhtml#bio-[^"]+)">Notice</a>\.',t)
    if k: L.append(f'<a href="{k[1]}">notice</a>'); t=t.replace(k[0],'')
    if DAG.search(t): L.append('<a href="concordance-index.xhtml#obs-index">renvoi discuté</a>'); t=DAG.sub('',t)
    return t[:-4]+f' <span class="ed-num">[Éd.{NB}num.{NB}: {", ".join(L)}]</span></p>' if L else t
s=re.sub(r'<p class="nom".*?</p>',nom,s,flags=re.S); assert '†' not in s and 'Notice</a>' not in s and nb>25
open(f_,'w').write(s)
a='Les entrées marquées † ne mènent pas'; assert a in conc
conc=conc.replace(a,'Les entrées suivies de «'+NN+'renvoi discuté'+NN+'» ne mènent pas').replace('Section de l’éditeur numérique. ','').replace('<h2>Concordance critique de l’index</h2>','<h1>Concordance critique de l’index des noms</h1>').replace('href="#','href="index-noms.xhtml#')
ecrire('concordance-index','Concordance critique de l’index des noms',conc)
for n_ in('ch005','table-fiches'):
    f_=f'{TX}/{n_}.xhtml'; s=open(f_).read(); assert 'index-noms.xhtml#obs-index' in s; open(f_,'w').write(s.replace('index-noms.xhtml#obs-index','concordance-index.xhtml#obs-index'))
# 2. répertoire : renvois entre crochets et étiquetés (la couleur vient du CSS)
f_=TX+'/repertoire-bibliographique.xhtml'; s=open(f_).read(); s,k=re.subn(r'<span class="renvois">Renvois \(éd\. num\.\)(.*?)</span>',lambda m:f'<span class="renvois">[Éd.{NB}num.{NB}: cité'+re.sub(r'^\s*:','',m[1]).rstrip('.')+']</span>',s); assert k==s.count('class="renvois"')>30; open(f_,'w').write(s)
ecrire('mentions','Mentions','<section class="editeur">'+texte('mentions').replace('[[VER]]',VER)+'</section>')
f_=TX+'/mentions.xhtml'; s=open(f_).read().replace('epub:type="backmatter"','epub:type="frontmatter"'); open(f_,'w').write(s)
# 3. bandeau et classe sur chaque page ajoutée
for n_ in AJ+['preface','mentions']:
    f_=f'{TX}/{n_}.xhtml'; s=open(f_).read(); i=s.index('<body'); i=s.index('>',i)+1
    b=s.rindex('</body>'); s=s[:i]+'\n<div class="ajout">'+BAND+s[i:b]+'</div>\n'+s[b:]
    if 'calcul.css' not in s: s=s.replace('</head>','<link rel="stylesheet" type="text/css" href="../styles/calcul.css"/></head>')
    open(f_,'w').write(s)
# 3 bis. légendes descriptives ajoutées aux figures 1 à 13 : seul « Fig. n » est de 1928
tot=0
for n_ in('ch004','ch006','ch007'):
    f_=f'{TX}/{n_}.xhtml'; s=open(f_).read()
    s,k=re.subn(r'(<figcaption>\s*Fig\.\s*\d+\.) — (.*?)\s*(?:<span class="editorial">)?\(légende de l’éditeur\)(?:</span>)?\.?\s*</figcaption>',lambda m:f'{m[1]} <span class="ed-num">[Éd.{NB}num.{NB}: {m[2].rstrip(". ")}]</span></figcaption>',s,flags=re.S); tot+=k; open(f_,'w').write(s)
assert tot==13,tot
# 4. page de séparation
TIT=dict(zip(AJ,['Postface. 1928, à la veille de l’ordinateur','Abaques recalculés','Ateliers','Notices biographiques','Glossaire','Concordance critique de l’index','Table des fiches explicatives et critiques','Table des illustrations','Index illustré des machines et instruments','Parcours thématiques','Chronologie','Note de l’éditeur numérique']))
GR=[('À lire',AJ[:3]),('Pour consulter',AJ[3:11]),('Sur cette édition',AJ[11:])]
som=''.join(f'<h2>{g}</h2><ul>'+''.join(f'<li><a href="{x}.xhtml">{TIT[x]}</a></li>' for x in l)+'</ul>' for g,l in GR)
ecrire('complements','Compléments de l’éditeur numérique','<section class="seuil" id="complements"><p class="fin-livre">Fin du livre de Maurice d’Ocagne</p><p>Paris, Gauthier-Villars, 1928</p><p class="ornement">* * *</p><h1>Compléments de l’éditeur numérique</h1><p>2026</p><div class="ajout editeur"><p>'+typo('Rien de ce qui suit n’est de Maurice d’Ocagne. Ces pages modernes ont été ajoutées pour aider à lire et à consulter son livre.')+'</p><p>'+typo('Dans tout le volume, ce qui vient de l’éditeur numérique porte une étiquette en rouge brique : « Complément de l’éditeur », « Fiche explicative », « Note critique » ou « Éd. num. ». Le mot suffit sur un écran en noir et blanc. Les titres des compléments sont alignés à gauche ; ceux du livre sont centrés.')+'</p>'+som+'</div></section>')
# 5. sommaire : un seul chapitre regroupe les ajouts
lk=lambda x:f'<li><a href="text/{x}.xhtml">{TIT[x]}</a></li>'
n=open(E+'/nav.xhtml').read(); i=n.index('<li><a href="text/postface.xhtml">'); j=n.index('</ol></nav>',i)
n=n[:i]+'<li><a href="text/complements.xhtml">COMPLÉMENTS DE L’ÉDITEUR NUMÉRIQUE (2026)</a><ol>'+''.join(map(lk,AJ))+'</ol></li>'+n[j:]
open(E+'/nav.xhtml','w').write(n)
c=open(E+'/toc.ncx').read(); i=c.index('<navPoint id="np-postface">'); j=c.index('</navMap>')
pt=lambda i,t,k='':f'<navPoint id="np-{i}"><navLabel><text>{t}</text></navLabel><content src="text/{i}.xhtml"/>{k}</navPoint>'
c=c[:i]+pt('complements','COMPLÉMENTS DE L’ÉDITEUR NUMÉRIQUE (2026)',''.join(pt(x,TIT[x]) for x in AJ))+c[j:]; open(E+'/toc.ncx','w').write(c)
# 6. manifeste et épine
o=open(E+'/content.opf').read()
o=o.replace('</manifest>',''.join(f'<item id="{i}" href="text/{i}.xhtml" media-type="application/xhtml+xml"/>' for i in('complements','concordance-index'))+'</manifest>')
for a,b in(('<itemref idref="postface"/>','<itemref idref="complements"/><itemref idref="postface"/>'),('<itemref idref="glossaire"/>','<itemref idref="glossaire"/><itemref idref="concordance-index"/>')): assert o.count(a)==1; o=o.replace(a,b)
open(E+'/content.opf','w').write(o)
# 7. KOReader affiche en bas de page toute note visée par un lien : hors appels de note, viser l'appel et non la note
RET={}
for f_ in glob.glob(TX+'/*.xhtml'):
    for m in re.finditer(r'<aside\b([^>]*)>(.*?)</aside>',open(f_).read(),re.S):
        if 'footnote' not in m[1]: continue
        i=re.search(r'\bid="([^"]+)"',m[1])[1]
        for a in re.findall(r'<a\b[^>]*>',m[2]):
            if 'doc-backlink' in a:
                for k_ in [i]+re.findall(r'\bid="([^"]+)"',m[2]): RET[(os.path.basename(f_),k_)]=re.search(r'href="#([^"]+)"',a)[1]
                break
NL={}
for f_ in glob.glob(TX+'/*.xhtml'):
    b_=os.path.basename(f_); s=open(f_).read()
    def vers(m):
        t=m[0]
        if 'noteref' in t or 'doc-backlink' in t: return t
        h=re.search(r'href="([^"#]*)#([^"]+)"',t)
        if not h or (h[1] or b_,h[2]) not in RET: return t
        NL[b_]=NL.get(b_,0)+1; return t.replace(h[0],f'href="{h[1]}#{RET[(h[1] or b_,h[2])]}"')
    n_=re.sub(r'<a\b[^>]*>',vers,s)
    if n_!=s: open(f_,'w').write(n_)
print('notes',len(RET),'liens redirigés',NL)

# 8. charte unique chargée en dernier partout ; appels de note uniformes ; liens visibles dans la prose moderne
shutil.copy(SRC+'/charte.css',E+'/styles/charte.css')
for f_ in glob.glob(TX+'/*.xhtml')+[E+'/nav.xhtml']:
    s=open(f_).read(); pre='' if f_.endswith('nav.xhtml') else '../'
    def appel(m):
        t,c=m[1],m[2]; t=re.sub(r' class="[^"]*"','',t); t=t.replace('<a ','<a class="appel" ',1)
        return t+(c if '<sup' in c else f'<sup>{c}</sup>')+'</a>'
    s=re.sub(r'(<a\b[^>]*epub:type="noteref"[^>]*>)(.*?)</a>',appel,s,flags=re.S)
    if '<body' in s and os.path.basename(f_)[:-6] in('preface','mentions','postface','abaques-recalcules','ateliers','ch005','complements'):
        s=re.sub(r'<a (?=href=)(?![^>]*class=)',r'<a class="lien" ',s)
    s=s.replace('</head>',f'<link rel="stylesheet" type="text/css" href="{pre}styles/charte.css"/></head>',1); assert 'charte.css' in s,f_
    open(f_,'w').write(s)
o=open(E+'/content.opf').read(); o=o.replace('</manifest>','<item id="charte_css" href="styles/charte.css" media-type="text/css"/></manifest>'); open(E+'/content.opf','w').write(o)

# 9. mentions légales : métadonnées, sommaire, épine, texte de la couverture
o=open(E+'/content.opf').read()
def un(a,b):
    global o
    o,k=re.subn(a,b,o,flags=re.S); assert k==1,(a,k)
un(r'<dc:publisher>.*?</dc:publisher>','<dc:publisher>Jonathan Boetsch</dc:publisher><dc:contributor id="editeur-num">Jonathan Boetsch</dc:contributor><meta refines="#editeur-num" property="role" scheme="marc:relators">edt</meta>')
un(r'<dc:date id="epub-date">.*?</dc:date>','<dc:date id="epub-date">2026-12-19</dc:date>')
un(r'<dc:rights>.*?</dc:rights>','<dc:rights>Texte de Maurice d’Ocagne (1862-1938) : domaine public en France. Reproductions historiques : source gallica.bnf.fr / Bibliothèque nationale de France, conditions Gallica. Contributions modernes originales : Jonathan Boetsch, 2026, CC BY-SA 4.0 ; scripts originaux : MIT ; métadonnées bibliographiques originales : CC0 1.0, dans la mesure des droits détenus. Contenus de tiers exclus.</dc:rights>')
un(r'<dc:source>.*?</dc:source>','<dc:source>Maurice d’Ocagne, Le Calcul simplifié, 3e édition, Paris, Gauthier-Villars et Cie, 1928. Source gallica.bnf.fr / Bibliothèque nationale de France.</dc:source>')
un(r'</manifest>','<item id="mentions" href="text/mentions.xhtml" media-type="application/xhtml+xml"/></manifest>')
un(r'<itemref idref="preface"/>','<itemref idref="mentions"/><itemref idref="preface"/>')
open(E+'/content.opf','w').write(o)
n=open(E+'/nav.xhtml').read(); a='<li><a href="text/preface.xhtml">'; assert n.count(a)==1
open(E+'/nav.xhtml','w').write(n.replace(a,'<li><a href="text/mentions.xhtml">Mentions</a></li>'+a))
c=open(E+'/toc.ncx').read(); a='<navPoint id="np-preface">'; assert c.count(a)==1
open(E+'/toc.ncx','w').write(c.replace(a,pt('mentions','Mentions')+a))
f_=TX+'/cover.xhtml'; s=open(f_).read(); s,k=re.subn(r'alt="[^"]*"','alt="Maurice d’Ocagne, Le Calcul simplifié par les procédés mécaniques et graphiques. Esquisse générale. D’après la troisième édition, 1928. Édition numérique annotée, texte intégral. Jonathan Boetsch, 2026."',s); assert k==1; open(f_,'w').write(s)
