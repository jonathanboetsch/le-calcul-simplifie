# exécuté par construire.py : titre, css, images, navigation, manifeste
import cv2,glob
VER='0.17.1'
maj('title_page',lambda s:re.sub(r'<h1 class="title">.*?</div>','''<h1 class="title">Le Calcul simplifié<br/>par les procédés mécaniques et graphiques</h1>
  <p class="subtitle">Esquisse générale comprenant :</p><p class="subtitle">Calcul mécanique. — Calcul graphique.<br/>Calcul graphomécanique.<br/>Calcul nomographique. — Calcul nomomécanique.</p>
  <p class="subtitle">par</p><p class="author"><strong>Maurice d’Ocagne</strong></p><p class="subtitle">Membre de l’Institut<br/>Professeur à l’École Polytechnique</p>
  <p class="subtitle">Troisième édition<br/>avec une rédaction entièrement renouvelée et de nombreuses additions</p>
  <p class="publisher">Paris<br/>Gauthier-Villars et C<sup>ie</sup>, imprimeurs-libraires<br/>du Bureau des Longitudes, de l’École Polytechnique<br/>Quai des Grands-Augustins, 55</p>
  <p class="date">1928</p>
  <div class="rights">Édition numérique annotée, établie par Jonathan Boetsch, 2026. Version %s.<br/>Images : source gallica.bnf.fr / Bibliothèque nationale de France.<br/><a href="mentions.xhtml">Mentions</a></div>'''.replace(' :',NB+':')%VER,s,flags=re.S))
open(E+'/styles/calcul.css','a').write('''
/* v0.12 : répertoire, index, table de 1928 */
.biblio { text-indent:-1.6em; margin:.45em 0 .45em 1.6em; }
.renvois { display:block; text-indent:0; font-size:.82em; }
.rappel { text-indent:0; margin:.8em 0; }
a.bib { text-decoration:none; }
.index-noms h2 { font-variant:normal; margin:1.1em 0 .4em; text-align:left; }
.nom { text-indent:-1em; margin:.2em 0 .2em 1em; }
.alphabet { text-indent:0; text-align:center; line-height:2; margin:1em 0; }
.alphabet a { padding:0 .3em; }
.tdm0, .tdm1 { text-indent:-1em; margin:.3em 0 .3em 1em; }
.tdm1 { margin-left:2.4em; }
.fin { text-align:center; text-indent:0; margin:2em 0; }
.notes h3 { text-align:left; }
aside.fiche ul { margin:.5em 0; padding-left:1.2em; }
.renvoi-ed { text-indent:0; text-align:center; font-size:.82em; margin:-.6em 0 1.2em; }
.editeur ul { padding-left:1.2em; } .editeur li { margin:.35em 0; } .editeur h2 + p { text-indent:0; }
.editeur table { margin:1em auto; border-collapse:collapse; font-size:.9em; } .editeur th, .editeur td { border-bottom:1px solid; padding:.3em .4em; text-align:left; }
.editeur figure img { width:100%; }
.editeur dt { margin-top:.8em; font-weight:bold; } .editeur dd { margin:.1em 0 0 1.2em; } dfn { font-style:normal; }
.signature { text-indent:0; font-size:.88em; font-style:italic; margin-top:1.5em; }
.sources { font-size:.88em; padding-left:1.8em; overflow-wrap:anywhere; }
.editeur pre { font-size:.72em; line-height:1.35; text-align:left; white-space:pre-wrap; overflow-wrap:anywhere; border-left:2px solid; padding:.2em 0 .2em .7em; margin:.7em 0; }
.resultat { text-indent:0; margin:.6em 0 0; font-size:.88em; } #fig-atelier-neper img { width:60%; }
.notices p { text-indent:0; margin:.8em 0; }
#fig-68 img { width:80%; } #fig-69 img { width:65%; }
''')
# ---------- v0.13 : appareil critique ----------
def ext(t):
    t=re.sub(r'\[\[x:(.*?)\|(.*?)\]\]',r'<a href="\1">\2</a>',t)
    pre=lambda m:f'{NB}<a class="src" href="postface.xhtml#src-{m[1]}" aria-label="Source {m[1]}"><sup>[{m[1]}]</sup></a>'
    return re.sub(r' \[\[s(\d+)\]\]',pre,t)
def texte(n): return jetons(ext(typo(open(f'{SRC}/{n}.txt').read())))
SOURCES='<ol class="sources">'+''.join(f'<li id="src-{k}">{typo(v)}</li>' for k,v in (l.rstrip('\n').split('|',1) for l in open(SRC+'/sources.txt')))+'</ol>'
ecrire('preface','Préface de l’édition numérique','<section epub:type="preface" class="editeur">'+texte('preface')+'</section>')
f_=TX+'/preface.xhtml'; t_=open(f_).read().replace('epub:type="backmatter"','epub:type="frontmatter"'); open(f_,'w').write(t_)
ecrire('postface','Postface','<section epub:type="afterword" class="editeur">'+texte('postface').replace('[[SOURCES]]',SOURCES)+'</section>')
ecrire('abaques-recalcules','Abaques recalculés','<section class="editeur">'+texte('abaques')+'</section>')
G=[l.rstrip('\n').split('|') for l in open(SRC+'/glossaire.txt')]
idg=lambda t:'g-'+re.sub('[^a-z0-9]+','-',''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))).strip('-')
ecrire('glossaire','Glossaire','<section epub:type="glossary" id="glossaire" class="editeur"><h1>Glossaire</h1><p class="ouverture">Les mots forgés ou précisés par d’Ocagne, expliqués en termes simples par l’éditeur numérique. Le lien mène à la page où l’auteur définit ou emploie le mot.</p><dl>'+''.join(f'<dt id="{idg(t)}"><dfn>{t}</dfn></dt><dd>{typo(d)} <a href="{ancre(p)}">P.{NB}{p}</a>.</dd>' for t,d,p in G)+'</dl></section>')
# ---------- v0.14 : ateliers et notices ----------
import html as H_, urllib.parse as U_
def code(m):
    q=lambda e:H_.escape(open(f'{SRC}/ateliers/{m[1]}.{e}').read().rstrip())
    return f'<pre><code>{q("py")}</code></pre><p class="resultat">Résultat{NB}:</p><pre><samp>{q("out")}</samp></pre>'
ecrire('ateliers','Ateliers','<section class="editeur">'+re.sub(r'\[\[CODE:(\w+)\]\]',code,texte('ateliers'))+'</section>')
NOT=[l.rstrip('\n').split('|') for l in open(SRC+'/notices.txt')]
def notice(x):
    nom,dates,t,p,i,w=x; d=''
    if dates:
        d=dates.replace('-','–')
        if w:
            u=w if w.startswith('http') else f'https://{w[:2]}.wikipedia.org/wiki/{U_.quote(w[3:],safe="_(),")}'
            d=f'<a href="{u}">{d}</a>'
        d=f' ({d})'
    return f'<p id="bio-{i}"><strong>{nom}</strong>{d}. {typo(t)} <a href="{ancre(p)}">P.{NB}{p}</a>{NB}· <a href="index-noms.xhtml#nom-{i}">index</a>.</p>'
ecrire('notices','Notices biographiques','<section class="editeur notices"><h1 id="notices">Notices biographiques</h1><p class="ouverture">'+typo('Les principaux inventeurs et savants du livre, en quelques lignes. Les faits viennent du texte de d’Ocagne. Les dates de vie, et la qualité des personnes quand le livre ne la donne pas, viennent de Wikipédia : le lien est sur les dates. Pour Carissan, Culmann, Genaille, Lallemand, Malassis et Massau, elles viennent d’études spécialisées, citées à la fin de la notice.')+'</p>'+''.join(map(notice,NOT))+'</section>')
def lien(s):
    for x in NOT:
        a=f'id="nom-{x[4]}"'; assert s.count(a)==1,x; i=s.index('</p>',s.index(a)); s=s[:i]+f' <a href="notices.xhtml#bio-{x[4]}">Notice</a>.'+s[i:]
    return s
maj('index-noms',lien)
maj('ch007',lambda s:s.replace('mutiaxial','muliaxial'))
for k in (35,37,48):
    def aj(s,k=k):
        i=s.index(f'id="fig{k}"'); j=s.index('</figure>',i)+9
        return s[:j]+f'\n<p class="renvoi-ed">Éditeur numérique{NB}: <a href="abaques-recalcules.xhtml#recalcul-{k}">figure recalculée et exemples</a>.</p>'+s[j:]
    maj('p4-calcul-nomographique',aj)
maj('p1-calcul-mecanique-p074-083',lambda s:re.sub(r'(<aside[^>]*id="fiche-babbage".*?)(</aside>)',lambda m:m[1]+f'<p>D’Ocagne croit toutes les pièces fabriquées{NN}; en réalité, seule une portion d’essai a été assemblée. Voir la <a href="postface.xhtml#postface">postface</a>.</p>'+m[2],s,count=1,flags=re.S))
# images : restaurations retenues, puis attributs width/height au bon rapport
for f in glob.glob(SRC+'/figures/*.png'): shutil.copy(f,E+'/media/')
ABQ=['abaque35','abaque37','abaque37bis','abaque48','superposition48']
for k in ABQ: shutil.copy(f'{SRC}/abaques/{k}.png',E+'/media/')
ATL=['atelier_neper','atelier_genaille']
for k in ATL: shutil.copy(f'{SRC}/ateliers/{k}.png',E+'/media/')
shutil.copy(SRC+'/cover.jpg',E+'/media/cover.jpg')
for f in glob.glob(TX+'/*.xhtml'):
    s=open(f).read()
    def dim(m):
        h,w=cv2.imread(E+'/media/'+m[1],0).shape; t=m[0]
        a=re.search(r' width="(\d+)"',t); W=int(a[1]) if a else max(w,2*w if w<800 else w)
        t=re.sub(r' (width|height)="\d+"','',t); return re.sub(r'\s*/>$',f' width="{W}" height="{round(W*h/w)}"/>',t)
    t=re.sub(r'<img\b[^>]*src="\.\./media/([^"]+\.png)"[^>]*/>',dim,s)
    if t!=s: open(f,'w').write(t)
# navigation
NEUF=[('annexe-scheutz','note-scheutz','II. — Machine à différences Scheutz'),('annexe-logarithmes','histoire-logarithmes','III. — Résumé de l’histoire des logarithmes')]
FINL=[('repertoire-bibliographique','repertoire','Répertoire bibliographique'),('note-additionnelle','note-add','Note additionnelle'),('index-noms','index-noms','Index des noms cités'),('table-matieres-1928','table-matieres-1928','Table des matières de 1928')]
n=open(E+'/nav.xhtml').read()
L_=lambda x:f'<li><a href="text/{x[0]}.xhtml#{x[1]}">{x[2]}</a></li>'
a='I. — Machine arithmétique de Tchebichef</a></li></ol></li>'; assert a in n
n=n.replace(a,a[:-len('</ol></li>')]+''.join(map(L_,NEUF))+'</ol></li>'+''.join(map(L_,FINL)))
a='Parcours thématiques</a></li>'; assert a in n
n=n.replace(a,a+'<li><a href="text/chronologie.xhtml">Chronologie</a></li>')
i=n.index('id="page-list"'); j=n.index('</ol>',i)
n=n[:j]+''.join(f'<li><a href="text/{FICH[p]}.xhtml#page-{p}">{p}</a></li>' for p in sorted(FICH))+n[j:]
n=n.replace('<a href="#toc" epub:type="toc">Table des matières</a>\n    </li>','<a href="#toc" epub:type="toc">Table des matières</a>\n    </li>\n    <li><a href="text/repertoire-bibliographique.xhtml" epub:type="bibliography">Répertoire bibliographique</a></li>\n    <li><a href="text/index-noms.xhtml" epub:type="index">Index des noms cités</a></li>')
a='<li id="toc-li-1">'; assert a in n
n=n.replace(a,'<li><a href="text/preface.xhtml">Préface de l’édition numérique</a></li>'+a,1)
a='<li><span>Outils de lecture de l’éditeur</span><ol>'; assert a in n
n=n.replace(a,'<li><a href="text/postface.xhtml">Postface. 1928, à la veille de l’ordinateur</a></li><li><a href="text/abaques-recalcules.xhtml">Abaques recalculés</a></li><li><a href="text/ateliers.xhtml">Ateliers</a></li>'+a+'<li><a href="text/notices.xhtml">Notices biographiques</a></li><li><a href="text/glossaire.xhtml">Glossaire</a></li>')
open(E+'/nav.xhtml','w').write(n)
c=open(E+'/toc.ncx').read(); NP=lambda x:f'<navPoint id="{x[0]}"><navLabel><text>{x[2]}</text></navLabel><content src="text/{x[0]}.xhtml#{x[1]}"/></navPoint>'
m=re.search(r'<navPoint id="[^"]+"><navLabel><text>I. — Machine arithmétique de Tchebichef</text></navLabel><content [^>]*/></navPoint>',c); assert m
c=c.replace(m[0]+'</navPoint>',m[0]+''.join(map(NP,NEUF))+'</navPoint>'+''.join(map(NP,FINL)))
m=re.search(r'<navPoint id="index-parcours">.*?</navPoint>',c); c=c.replace(m[0],m[0]+'<navPoint id="chronologie"><navLabel><text>Chronologie</text></navLabel><content src="text/chronologie.xhtml"/></navPoint>')
NQ=lambda i,t:f'<navPoint id="np-{i}"><navLabel><text>{t}</text></navLabel><content src="text/{i}.xhtml"/></navPoint>'
m=re.search(r'<navMap>\s*',c); c=c[:m.end()]+NQ('preface','Préface de l’édition numérique')+c[m.end():]
i=c.index('<navPoint',c.index('table-matieres-1928.xhtml')); c=c[:i]+NQ('postface','Postface. 1928, à la veille de l’ordinateur')+NQ('abaques-recalcules','Abaques recalculés')+NQ('ateliers','Ateliers')+NQ('notices','Notices biographiques')+NQ('glossaire','Glossaire')+c[i:]
assert 'index-noms' in c; open(E+'/toc.ncx','w').write(c)
# manifeste et épine
o=open(E+'/content.opf').read(); ids=[x[0] for x in NEUF+FINL]+['chronologie']; EDI=['preface','postface','abaques-recalcules','ateliers','notices','glossaire']
o=o.replace('</manifest>',''.join(f'<item id="{i}" href="text/{i}.xhtml" media-type="application/xhtml+xml"/>' for i in ids+EDI)+''.join(f'<item id="{k}_png" href="media/{k}.png" media-type="image/png"/>' for k in ABQ+ATL)+''.join(f'<item id="fig{k}_png" href="media/fig{k}.png" media-type="image/png"/>' for k in(67,68,69))+'</manifest>')
o=o.replace('<itemref idref="annexe1"/>','<itemref idref="annexe1"/>'+''.join(f'<itemref idref="{i}"/>' for i in ids[:-1])).replace('<itemref idref="index-parcours"/>','<itemref idref="index-parcours"/><itemref idref="chronologie"/>')
o=o.replace('<itemref idref="ch001_xhtml"/>','<itemref idref="preface"/><itemref idref="ch001_xhtml"/>').replace('<itemref idref="table-matieres-1928"/>','<itemref idref="table-matieres-1928"/><itemref idref="postface"/><itemref idref="abaques-recalcules"/><itemref idref="ateliers"/><itemref idref="notices"/><itemref idref="glossaire"/>')
assert o.count('idref="glossaire"')==1
o=re.sub(r'(dcterms:modified">)[^<]+',r'\g<1>'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),o)
o=o.replace('</metadata>',f'<opf:meta property="schema:version">{VER}</opf:meta></metadata>')
open(E+'/content.opf','w').write(o)
exec(open(R+'/scripts/separation.py').read())
# zip : mimetype en premier, non compressé
import zipfile
S=f'{R}/Calcul_simplifie_1928_v{VER}.epub'
with zipfile.ZipFile(S,'w') as z:
    z.write(R+'/epub/mimetype','mimetype',zipfile.ZIP_STORED)
    for d,_,fs in sorted(os.walk(R+'/epub')):
        for f in sorted(fs):
            p=os.path.join(d,f); q=os.path.relpath(p,R+'/epub')
            if q!='mimetype': z.write(p,q,zipfile.ZIP_DEFLATED)
print(S,os.path.getsize(S))
