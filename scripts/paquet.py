# exécuté par construire.py : titre, css, images, navigation, manifeste
import cv2,glob
VER='0.12.0'
maj('title_page',lambda s:re.sub(r'<h1 class="title">.*?</div>','''<h1 class="title">Le Calcul simplifié<br/>par les procédés mécaniques et graphiques</h1>
  <p class="subtitle">Esquisse générale comprenant :</p><p class="subtitle">Calcul mécanique. — Calcul graphique.<br/>Calcul graphomécanique.<br/>Calcul nomographique. — Calcul nomomécanique.</p>
  <p class="subtitle">par</p><p class="author"><strong>Maurice d’Ocagne</strong></p><p class="subtitle">Membre de l’Institut<br/>Professeur à l’École Polytechnique</p>
  <p class="subtitle">Troisième édition<br/>avec une rédaction entièrement renouvelée et de nombreuses additions</p>
  <p class="publisher">Paris<br/>Gauthier-Villars et C<sup>ie</sup>, imprimeurs-libraires<br/>du Bureau des Longitudes, de l’École Polytechnique<br/>Quai des Grands-Augustins, 55</p>
  <p class="date">1928</p>
  <div class="rights">Édition numérique annotée, version %s, décembre 2026. Numérisation : Bibliothèque nationale de France, Gallica.</div>'''.replace(' :',NB+':')%VER,s,flags=re.S))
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
#fig-68 img { width:80%; } #fig-69 img { width:65%; }
''')
# images : restaurations retenues, puis attributs width/height au bon rapport
for f in glob.glob(SRC+'/figures/*.png'): shutil.copy(f,E+'/media/')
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
open(E+'/nav.xhtml','w').write(n)
c=open(E+'/toc.ncx').read(); NP=lambda x:f'<navPoint id="{x[0]}"><navLabel><text>{x[2]}</text></navLabel><content src="text/{x[0]}.xhtml#{x[1]}"/></navPoint>'
m=re.search(r'<navPoint id="[^"]+"><navLabel><text>I. — Machine arithmétique de Tchebichef</text></navLabel><content [^>]*/></navPoint>',c); assert m
c=c.replace(m[0]+'</navPoint>',m[0]+''.join(map(NP,NEUF))+'</navPoint>'+''.join(map(NP,FINL)))
m=re.search(r'<navPoint id="index-parcours">.*?</navPoint>',c); c=c.replace(m[0],m[0]+'<navPoint id="chronologie"><navLabel><text>Chronologie</text></navLabel><content src="text/chronologie.xhtml"/></navPoint>')
assert 'index-noms' in c; open(E+'/toc.ncx','w').write(c)
# manifeste et épine
o=open(E+'/content.opf').read(); ids=[x[0] for x in NEUF+FINL]+['chronologie']
o=o.replace('</manifest>',''.join(f'<item id="{i}" href="text/{i}.xhtml" media-type="application/xhtml+xml"/>' for i in ids)+''.join(f'<item id="fig{k}_png" href="media/fig{k}.png" media-type="image/png"/>' for k in(67,68,69))+'</manifest>')
o=o.replace('<itemref idref="annexe1"/>','<itemref idref="annexe1"/>'+''.join(f'<itemref idref="{i}"/>' for i in ids[:-1])).replace('<itemref idref="index-parcours"/>','<itemref idref="index-parcours"/><itemref idref="chronologie"/>')
o=re.sub(r'(dcterms:modified">)[^<]+',r'\g<1>'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),o)
o=o.replace('</metadata>',f'<opf:meta property="schema:version">{VER}</opf:meta></metadata>')
open(E+'/content.opf','w').write(o)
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
