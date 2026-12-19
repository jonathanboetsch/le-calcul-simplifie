"""construire.py RACINE_PROJET : v0.11.3 -> v0.12.0. Idempotent : repart du commit initial de EPUB."""
import re,sys,os,subprocess,shutil,html,unicodedata,datetime
R=sys.argv[1]; sys.path.insert(0,R+'/scripts'); import carte
E=R+'/epub/EPUB'; TX=E+'/text'; SRC=R+'/sources'
subprocess.run(['git','-C',R,'checkout','-q','base-v0.11.3','--','epub'],check=True)
NB='\u00a0'; NN='\u202f'
DOC='''<?xml version='1.0' encoding='UTF-8'?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="fr" xml:lang="fr"><head><meta charset="utf-8"/><title>%s</title><link rel="stylesheet" href="../styles/calcul.css" type="text/css"/></head><body epub:type="backmatter">
%s
</body></html>'''
def typo(s):
    """espaces insécables, hors balises (texte source saisi avec des espaces simples)"""
    def t(x):
        x=re.sub(r' ([;!?%])',NN+r'\1',x); x=re.sub(r' :',NB+':',x); x=x.replace('« ','«'+NB).replace(' »',NB+'»')
        x=re.sub(r'(?<=\d) (?=\d{3}(?!\d))',NB,x); x=re.sub(r'\b(p\.|t\.|n°|an|M\.|vol\.|fasc\.|fig\.|Fig\.|page|figure|pages|rang|Pas|base|Ph\.) (?=[\dIVXA-Z<])',r'\1'+NB,x)
        x=re.sub(r'(?:^|(?<=[^ ])) ([=+×−≈]) ',NB+r'\1 ',x); x=re.sub(r'([=≈]) (?=[−\d])',r'\1'+NB,x); return x
    return ''.join(p if p.startswith('<') else t(p) for p in re.split(r'(<[^>]+>)',s))
def ecrire(n,titre,corps): open(f'{TX}/{n}.xhtml','w').write(DOC%(titre,corps))
def saut(p,extra=''): return f'<span epub:type="pagebreak" role="doc-pagebreak" id="page-{p}" class="folio marge-pdf" title="{p}" aria-label="Page imprimée {p}, page PDF {p+20}{extra}">{p+20}</span>'
# ---------- notes ----------
notes=[l.rstrip('\n').split('|',1) for l in open(SRC+'/notes.txt')]; NUM={k:317+i for i,(k,_) in enumerate(notes)}; NT=dict(notes)
def bloc_notes(ks):
    return '<section class="notes"><h3>Notes de l’auteur</h3>\n'+'\n'.join(f'<aside epub:type="footnote" role="doc-footnote" id="note-{k}"><p><a href="#appel-{k}" role="doc-backlink" class="footnote-back" aria-label="Retour à l’appel de note {NUM[k]}">{NUM[k]}</a>. {typo(NT[k])}</p></aside>' for k in ks)+'\n</section>'
# ---------- fiches ----------
F={}
for b in open(SRC+'/fiches.txt').read().split('\n#'):
    b=b.lstrip('#'); tete,corps=b.split('\n',1); i,k,t=tete.split('|')
    F[i]=(k,t,f'<aside epub:type="sidebar" role="complementary" class="fiche" id="fiche-{i}" aria-labelledby="fiche-{i}-titre"><p class="fiche-label">{"Fiche explicative" if k=="E" else "Note critique"} — éditeur numérique</p><p class="fiche-titre" id="fiche-{i}-titre"><strong>{typo(t)}</strong></p>{typo(corps.strip())}</aside>')
def ancre(p):
    f,i=PAGES[str(p)]; return f'{f}.xhtml#{i}'
PAGES,_,_,_=carte.lire(TX)
FICH={**{p:'annexe-scheutz' for p in range(183,188)},**{p:'annexe-logarithmes' for p in range(188,191)}}
FICH.update({191:'repertoire-bibliographique',192:'repertoire-bibliographique',193:'repertoire-bibliographique',194:'note-additionnelle'})
for p in range(195,202): FICH[p]='index-noms'
for p in (203,204,205): FICH[p]='table-matieres-1928'
for p,f in FICH.items(): PAGES[str(p)]=(f,f'page-{p}')
def jetons(s):
    d=lambda k,n:'Δ'+(f'<sup>{k}</sup>' if k!='1' else '')+f'<em>u</em><sub>{n}</sub>'
    s=re.sub(r'\[\[D(\d):(\d)\]\]',lambda m:d(m[1],m[2]),s); s=re.sub(r'\[\[u(\d)\]\]',r'<em>u</em><sub>\1</sub>',s)
    s=re.sub(r'\[\[p(\d+)\]\]',lambda m:saut(int(m[1])),s)
    s=re.sub(r' \[\[n([\d-]+)\]\]',lambda m:NB+f'<a epub:type="noteref" role="doc-noteref" id="appel-{m[1]}" href="#note-{m[1]}"><sup>{NUM[m[1]]}</sup></a>',s)
    s=re.sub(r'\[\[r(\d+)\|(.*?)\]\]',lambda m:f'<a href="{ancre(m[1])}">{m[2]}</a>',s)
    s=re.sub(r'\[\[m([\d-]+)\|(.*?)\]\]',lambda m:f'<a href="p4-calcul-nomographique.xhtml#note-{m[1]}">{m[2]}</a>',s)
    s=re.sub(r'\[\[F(\d+)\|(.*?)\]\]',r'<a href="#fig-\1">\2</a>',s); s=re.sub(r'\[\[b(\d+)\]\]',r'<a class="bib" href="#bib-\1"><b>\1</b></a>',s)
    return re.sub(r'\[\[FICHE:(.*?)\]\]',lambda m:F[m[1]][2],s)
a2=jetons(typo(open(SRC+'/annexe2.txt').read())); a3=jetons(typo(open(SRC+'/annexe3.txt').read()))
ecrire('annexe-scheutz','Note sur la machine à différences Scheutz',f'<section>{a2}{bloc_notes(["182-1"])}</section>')
ecrire('annexe-logarithmes','Résumé de l’histoire des logarithmes',f'<section>{a3}{bloc_notes([k for k,_ in notes if k[:3] in("187","188","189","190")])}</section>')
# ---------- renvois gras -> répertoire ----------
REN={}   # n° -> [(page, fichier, ancre)]
CORR={('p2-calcul-graphique','10'):'19',('p3-calcul-graphomecanique','39'):'29'}
for f in carte.ORD[:14]:
    s=open(f'{TX}/{f}.xhtml').read(); P,N,_,_=carte.lire(TX); npage={v[1]:k[0] for k,v in N.items() if v[0]==f}; etat={'p':None,'n':0}; cont=[0]
    def rempl(m):
        if m[1]: etat['p']=re.search(r'title="([^"]+)"',m[1])[1]; return m[0]
        if m[2]: etat['note']=npage.get(m[3]); return m[0]
        if m[0]=='</aside>': etat['note']=None; return m[0]
        n=m[5]; cible=CORR.get((f,n),n); av=s[max(0,m.start()-60):m.start()]; 
        if f.startswith('p4') and re.search(r'Clark\W*\($',av) and n=='37': cible='38'
        if f.startswith('p4') and re.search(r'Gercevanoff\W*\($',av) and n=='38': cible='37'
        pg=etat.get('note') or etat['p']; cont[0]+=1; i=f'rb-{f[:5]}-{cont[0]}'
        REN.setdefault(int(cible),[]).append((pg,f,i))
        t=f' title="Renvoi imprimé {n} ; voir n° {cible}"' if cible!=n else ''
        return f'<a class="bib" id="{i}" href="repertoire-bibliographique.xhtml#bib-{cible}"{t}>{m[0]}</a>'
    s=re.sub(r'(<span\b[^>]*role="doc-pagebreak"[^>]*>)|(<aside\b[^>]*\bid="([^"]+)"[^>]*>)|</aside>|<(b class="bib"|strong)>([1-9]|[12]\d|3\d)</(?:b|strong)>',rempl,s)
    open(f'{TX}/{f}.xhtml','w').write(s)
# ---------- répertoire ----------
o=['<section>',saut(191),f'<h1 id="repertoire">Répertoire bibliographique{NB}<a epub:type="noteref" role="doc-noteref" id="appel-191-1" href="#note-191-1"><sup>{NUM["191-1"]}</sup></a>.</h1>']
for l in open(SRC+'/repertoire.txt'):
    k,t=l.rstrip('\n').split('|',1); t=jetons(typo(t))
    if k in('H2','H3'): o.append(f'<{k.lower()}>{t}</{k.lower()}>')
    elif k=='P': o.append(f'<p class="suite rappel">{t}</p>')
    else:
        r=''
        if int(k) in REN:
            vus=[]; 
            for pg,f,i in REN[int(k)]:
                if pg not in [v[0] for v in vus]: vus.append((pg,f,i))
            vus.sort(key=lambda v:int(v[0]) if v[0].isdigit() else 0)
            r=f'<span class="renvois">Renvois (éd. num.){NB}: '+', '.join(f'<a href="{f}.xhtml#{i}">p.{NB}{pg}</a>' for pg,f,i in vus)+'.</span>'
        saut_,t2=(re.match(r'(<span epub:type="pagebreak".*?</span>) (.*)',t).groups() if t.startswith('<span epub:type="pagebreak"') else ('',t))
        o.append(f'<p class="biblio" id="bib-{k}">{saut_}<b>{k}.</b> {t2}{r}</p>')
o.append(bloc_notes(['191-1'])+'</section>'); ecrire('repertoire-bibliographique','Répertoire bibliographique','\n'.join(o))
# ---------- note additionnelle ----------
ecrire('note-additionnelle','Note additionnelle',f'<section>{saut(194)}\n<h1 id="note-add">Note additionnelle.</h1>\n<p>{typo("Le présent ouvrage était en cours d’impression lorsque nous avons reçu du professeur Erik J. Warburg, de Copenhague, un intéressant nomogramme à points alignés, dit « hématologique », destiné à certaines études de biochimie, qui serait à citer immédiatement après les importantes recherches du professeur Henderson")} (<a href="{ancre(137)}">p.{NB}137</a>).</p></section>')
# ---------- index des noms ----------
P,N,C,T=carte.lire(TX); P.update(PAGES)
nz=lambda s:re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('œ','oe'))
ALIAS={'Alkalçady':'alkalcadi','Bouniakowsky':'bouniakovsky','Bournissien':'bournisien','Brodetsky':'brodetzky','Goldmann':'goldman','Gutteriezdel Arroyo':'delarroyo','Torrès Quevedo':'torres','Elliopp-Fischer':'elliottfischer','Marburg (Ed.)':'warburg','Gercevanoff':'gercevanof','Hoppikofer':'hoppikof','Morin':'maisonmorin','Beghin (A.)':'beghin','Beghin (M.)':'beghin','Bertrand':'bertrand','Azevedo (d’)':'azevedo','Thomson (W. — Lord Kelvin)':'thomson','Grant (G. B.)':'grant','Mehmke':'mehmke','Kraïtchik':'kraitchik'}
tp={p:nz(C[p]) for p in C}; tn={k:nz(T[k]) for k in T}
tr=lambda p:(p if p not in PAGES else p)
OBS=[]; ok=tot=0; ent=[]; lettre=None
def lienpage(p,txt): return f'<a href="{P[p][0]}.xhtml#{P[p][1]}">{txt}</a>' if p in P else txt
for l in open(SRC+'/index.txt'):
    l=l.rstrip('\n')
    if l[0]=='@': ent.append(('P',l[1:])); continue
    n,r=l.split('|'); cle=ALIAS.get(n) or nz(re.sub(r'\(.*','',re.sub('<.*?>','',n)))
    i0=nz(n.replace('(',''))[0].upper()
    if i0!=lettre: lettre=i0; ent.append(('L',i0))
    if '<em>' in r: ent.append(('E',n,r.replace('<span class="pc">Thomson</span>','<a href="#nom-thomson2"><span class="pc">Thomson</span></a>'))); continue
    fautes=[]
    def rp(m):
        global ok,tot
        pg=m[1]; tot+=1
        if m[3]: k=(m[2],int(m[3]))
        elif m[4]: k=(pg,int(m[4]))
        else: k=None
        hit=(cle in tn.get(k,'')) if k else (cle in tp.get(pg,''))
        if not k and not hit and any(a==pg and cle in tn[(a,b)] for a,b in tn): hit=True   # nom en note de la page indiquée
        if n=='Chasles' or (n.startswith('Thomson (W') and 'kelvin' in tp.get(pg,'')) or (n in('Tchebichef',) and pg!='170'): hit=True
        if hit: ok+=1
        else: fautes.append(m[0])
        x=m[0]
        if m[3]:
            return lienpage(pg,pg)+f' [{lienpage(m[2],m[2])} '+(f'<a href="{N[k][0]}.xhtml#{N[k][1]}">({m[3]})</a>' if k in N else f'({m[3]})')+(']' if x.endswith(']') else '')
        if m[4]: return lienpage(pg,pg)+' '+(f'<a href="{N[k][0]}.xhtml#{N[k][1]}">({m[4]})</a>' if k in N else f'({m[4]})')
        return lienpage(pg,pg)
    r2=re.sub(r'(\d+|VI)(?: ?,? ?\[(\d+) \((\d+)\)\]?| ?\((\d+)\))?',rp,r).replace(' (',NB+'(')
    if fautes:
        ou=[]
        for p in C:
            b=[k[1] for k in tn if k[0]==p and cle in tn[k]]
            if cle in tp[p]: ou.append((p,None))
            ou+=[(p,q) for q in b]
        cites=set(re.findall(r'\d+',re.sub(r'\(.*?\)','',r)))-{re.match(r'\d+',x)[0] for x in fautes}
        OBS.append((n,fautes,[o_ for o_ in ou if o_[0] not in cites]))
    ent.append(('E',n,r2+(f'{NB}<a class="edit" href="#obs-index" title="Renvoi discuté par l’éditeur numérique">†</a>' if fautes else '')))
print('index : renvois vérifiés',ok,'/',tot,'; entrées discutées',len(OBS))
for x in OBS: print('  ',x)
CUR={'Bec':'9','Buache':'106 [105 (4)]','Burdon':'152','Burroughs':'65 au lieu de 63','Cabrol':'24 au lieu de 21','Clark':'134 (5)','Clouth':'156','Corona':'seule la p. 65 a été retrouvée','Ducarla':'106 [105 (4)]','Dupain-Triel':'106 [105 (4)]','Elliopp-Fischer':'42, sous la forme Elliott-Fischer','Halley':'106 [105 (4)]','Herrgott':'151 (1)','Humboldt':'106 [105 (4)]','Klipstein':'74 (2)','Lalanne':'148 (2), et non 143 (2)','Lill':'86 et 87','Lucas (Edouard)':'12 (2)','Marey':'106 [105 (4)]','Moinot':'153 (4)','Morin':'154 (2), chiffres séparés par accident','Piobert':'106 [105 (4)]','Pott':'37 (2)','Scatizzi':'101','Segner':'88 et 93','Skutsch':'167 (7)','Tchebichef':'171 au lieu de 170','Verea':'68','Vogler':'59 (2) et 107 (1) ; le livre n’a pas de page 207','Werkmeister':'110 [109 (2)]','Würth-Micha':'153 (4)'}
assert set(CUR)=={o[0] for o in OBS},set(CUR)^{o[0] for o in OBS}
def liens_obs(t):
    def f(m):
        p,q=m[1],m[2]
        if q and (p,int(q)) in N: k=N[(p,int(q))]; return f'<a href="{k[0]}.xhtml#{k[1]}">{p}{NB}({q})</a>'
        return lienpage(p,p) if p in P else m[0]
    return re.sub(r'\b(\d+)(?: \((\d+)\))?',f,t.replace('p. ','p.'+NB))
def ident(n): return 'nom-'+(nz(re.sub('<.*?>','',n)) or 'x')
vu=set(); L=['<section class="index-noms">',saut(195),'<h1 id="index-noms">Index des noms cités.</h1>','<p class="rappel">(Pour les noms cités dans les renvois en bas de page, l’indication est suivie du numéro du renvoi, si la citation est faite dans une partie de renvoi rejetée du bas d’une page au bas de la suivante, le numéro de cette seconde page est suivi, entre crochets, de la référence relative au début du renvoi.)</p>']
lets=[e[1] for e in ent if e[0]=='L']; L.append('<p class="alphabet">'+' '.join(f'<a href="#lettre-{x}">{x}</a>' for x in lets)+'</p>')
for e in ent:
    if e[0]=='P':
        if e[1]!='195': L.append(saut(int(e[1])))
    elif e[0]=='L': L.append(f'<h2 id="lettre-{e[1]}">{e[1]}</h2>')
    else:
        i=ident(e[1])
        if e[1].startswith('Thomson (W'): i='nom-thomson2'
        while i in vu: i+='b'
        vu.add(i); L.append(f'<p class="nom" id="{i}"><span class="pc">{typo(e[1])}</span>. — {e[2]}</p>')
L.append('<section id="obs-index" class="index-editorial"><h2>Concordance critique de l’index</h2><p class="suite">Section de l’éditeur numérique. Chaque renvoi imprimé a été comparé au texte. Les entrées marquées † ne mènent pas au nom annoncé ; la leçon de 1928 est conservée dans l’index, et le renvoi utile est donné ici.</p><ul>')
for n,f,_ in OBS: L.append(f'<li><a href="#{ident(n) if not n.startswith("Thomson") else "nom-thomson2"}">{n}</a>, imprimé {typo(", ".join(f))}{NN}: {liens_obs(CUR[n])}.</li>'.replace(NN+':',NB+':'))
L.append('</ul><p class="suite">Autres singularités conservées : « Marburg (Ed.) » désigne le professeur Erik J. Warburg de la <a href="note-additionnelle.xhtml#note-add">note additionnelle</a> ; « Gutteriezdel Arroyo » est Gutierrez del Arroyo ; l’ordre Bassantin, Baum, Batailler et quelques ponctuations ou crochets manquants sont ceux du livre. Les variantes d’orthographe entre l’index et le texte (Alkalçady et Alkalçadi, Goldmann et Goldman, Brodetsky et Brodetzky) ne sont pas unifiées.</p></section></section>'.replace('« ','«'+NB).replace(' »',NB+'»').replace(' ;',NN+';'))
ecrire('index-noms','Index des noms cités','\n'.join(L))
# ---------- table des matières de 1928 ----------
TM='''0|Avertissement de la troisième édition|V
0s|Introduction|1
1|Utilité générale de la simplification du calcul|1
1|Quelques mots sur les calculateurs prodiges|3
1|Rôle des tables dans le calcul numérique|6
1|Classification générale de tous les procédés mécaniques et graphiques de calcul|18
H|I. — Calcul mécanique.|
0s|Les instruments arithmétiques|21
0s|Les machines arithmétiques|29
b|Machines à opérations simples|29
1|Schéma général des machines arithmétiques|29
1|Appropriation aux diverses opérations arithmétiques|31
t|Machines sans entraîneur :|
1|Totalisateur multiaxial à actionneurs simples|33
1|Totalisateur uniaxial à actionneurs simples|37
1|Actionneurs à touches|39
t|Machines avec entraîneur :|
1|Pignon à dents d’inégale longueur|45
1|Pignon à nombre variable de dents|53
1|Actionneurs à course variable|59
1|Machines à multiplication directe|67
b|Machines à opérations complexes|74
1|Machines à différences|74
1|Machines arithmétiques générales|78
1|Machines arithmologiques|81
S|204|
H|II. — Calcul graphique.|
0s|Arithmétique et algèbre graphiques|84
0s|Statique graphique|88
0s|Intégration graphique|91
H|III. — Calcul graphomécanique.|
b|Généralités|93
b|Intégromètres|95
b|Intégraphes|98
H|IV. — Calcul nomographique.|
b|Généralités|102
1|Coup d’œil sur l’histoire de la nomographie|104
1|Structure générale des nomogrammes|110
b|Nomogrammes à lignes concourantes|113
1|Abaques cartésiens|113
1|Abaques anamorphosés|116
1|Abaques hexagonaux|119
1|Abaques dissociés pour variables multiples|121
b|Nomogrammes à points alignés|125
b|Nomogrammes à systèmes cotés mobiles|137
H|V. — Calcul nomomécanique.|
0s|Instruments logarithmiques|139
1|Les échelles logarithmiques. Instruments à index (règles, cercles, hélices)|140
1|Les échelles juxtaposées. Règles à calcul|146
1|Grilles, cylindres, cercles, tambours à calcul|154
0s|Machines algébriques|156
1r|Aperçu des principes généraux|158
1r|Machines à résoudre les équations|163
0s|Résumé et Conclusions|168
S|205|
t|<span class="pc">Notes annexes</span> :|
1r|I. Description et mode d’emploi de la machine arithmétique à mouvement continu de Tchebichef|171
1r|II. Note sur la machine à différences Scheutz|182
1r|III. Résumé de l’histoire des logarithmes|187
1r|Répertoire bibliographique|191
1r|Note additionnelle|194
1r|Index des noms cités|195'''
CIB={'182':'annexe-scheutz.xhtml#note-scheutz','187':'annexe-logarithmes.xhtml#histoire-logarithmes'}
o=['<section class="tdm1928">',saut(203),'<h1 id="table-matieres-1928">Table des matières.</h1>']
for l in TM.split('\n'):
    k,t,p=l.split('|'); t=typo(t)
    if k=='S': o.append(saut(int(t)))
    elif k=='H': o.append(f'<h2>{t}</h2>')
    elif k=='t': o.append(f'<p class="tdm1">{t}</p>')
    else:
        m={'0s':f'<span class="pc">{t}</span>','b':f'<b>{t}</b>','1':f'<em>{t}</em>'}.get(k,t)
        o.append(f'<p class="tdm{"1" if k[0]=="1" else "0"}"><a href="{CIB.get(p) or ancre(p)}">{m}</a>, {p}</p>')
o.append('<p class="fin"><span class="pc">Fin de la table des matières</span>.</p></section>'); ecrire('table-matieres-1928','Table des matières de l’édition de 1928','\n'.join(o))
# ---------- chronologie ----------
CAT={'M':'mécanique','G':'graphique','I':'graphomécanique','N':'nomographique','L':'logarithmes et règles','A':'machines algébriques'}
ch=[l.rstrip('\n').split('|') for l in open(SRC+'/chronologie.txt')]
ch+=[['1614','Néper publie sa première table de logarithmes.','188','L'],['1624','Tables décimales de Briggs.','188','L'],['1628','Tables complétées par Vlacq.','188','L'],['1795','Édition stéréotypée des tables de Callet, chez Didot.','189','L']]
ch.sort(key=lambda x:int(x[0])); o=['<section id="chronologie" class="index-editorial"><h1>Chronologie du calcul simplifié</h1><p class="ouverture">Dates données par d’Ocagne dans le texte ou les notes annexes, avec lien vers la page. Elles reflètent l’état des connaissances de 1928 et n’ont pas été corrigées d’après l’historiographie récente.</p>']
siecle=None
for a,t,p,c in ch:
    s=(int(a)-1)//100+1
    if s!=siecle:
        if siecle: o.append('</ul>')
        siecle=s; o.append(f'<h2>{ {17:"XVII",18:"XVIII",19:"XIX"}[s]}<sup>e</sup>{NB}siècle</h2><ul>')
    o.append(f'<li><b>{a}</b>. {typo(t)} <a href="{ancre(p)}">p.{NB}{p}</a> ({CAT[c]})</li>')
o.append('</ul></section>'); ecrire('chronologie','Chronologie',''.join(o))
# ---------- outils existants ----------
def maj(n,f): s=open(f'{TX}/{n}.xhtml').read(); t=f(s); assert t!=s,n; open(f'{TX}/{n}.xhtml','w').write(t)
def mj_par(s):
    o=[]
    for l in open(SRC+'/parcours_plus.txt'):
        a,b=l.rstrip('\n').split('|')
        if a=='H2': o.append(('</ul>' if o else '')+f'<h2>{b}</h2><ul>')
        else: h=ancre(a[1:]) if re.fullmatch(r'p\d+',a) else a; o.append(f'<li><a href="{h}">{typo(b)}</a></li>')
    return s.replace('</section></body>',''.join(o)+'</ul></section></body>')
maj('parcours-thematiques',mj_par)
def mj_fic(s):
    pg={'scheutz-calcul':203,'critique-scheutz':206,'derive':207,'progressions':207,'critique-neper':208,'prony':210}
    fi=lambda i:('annexe-scheutz' if i in('scheutz-calcul','critique-scheutz','derive') else 'annexe-logarithmes')
    li=lambda k:''.join(f'<li><a href="{fi(i)}.xhtml#fiche-{i}">{typo(F[i][1])} (PDF{NB}{pg[i]})</a></li>' for i in F if F[i][0]==k)
    s=s.replace('</ul><h2>Notes critiques</h2>',li('E')+'</ul><h2>Notes critiques</h2>'); return s.replace('</ul></section>',li('C')+f'<li><a href="index-noms.xhtml#obs-index">Concordance critique de l’index des noms (PDF{NB}221)</a></li></ul></section>')
maj('table-fiches',mj_fic)
FIGS=[(67,'Machine Scheutz développée sur un plan'),(68,'Additionneur Scheutz au repos'),(69,'Additionneur Scheutz armé')]
lf=lambda:''.join(f'<li><a href="annexe-scheutz.xhtml#fig-{n}">Fig.{NB}{n} — {t}</a></li>' for n,t in FIGS)
maj('table-illustrations',lambda s:s.replace('Les 66 figures','Les 69 figures').replace('présentes dans cette livraison','du livre').replace('</ul></section>','</ul><h2>Deuxième note annexe</h2><ul>'+lf()+'</ul></section>'))
maj('index-machines',lambda s:re.sub(r'(<strong>Scheutz</strong><ul>.*?)(</ul></li>)',lambda m:m[1]+lf()+m[2],s,count=1))
maj('title_page',lambda s:s.replace('Troisième édition (1928) — pages V à 182 (partielle)','Troisième édition (1928) — texte intégral, édition numérique annotée'))
maj('cover',lambda s:re.sub(r'Édition numérique de travail.*?"','Édition numérique annotée, texte intégral."',s))
shutil.copy(SRC+'/ch005.xhtml',TX+'/ch005.xhtml')
exec(open(R+'/scripts/paquet.py').read())
