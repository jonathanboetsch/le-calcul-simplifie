"""couverture.py SORTIE.jpg : couverture typographique, sans élément du fac-similé."""
import sys
from PIL import Image,ImageDraw,ImageFont
W,H=1200,1800; im=Image.new('RGB',(W,H),'#f5f1e6'); d=ImageDraw.Draw(im); N='#2a281f'; B='#b85c43'
import glob
P=glob.glob('/usr/share/fonts/**/LiberationSerif-%s.ttf'%'Regular',recursive=True)[0]
F=lambda t,g=False:ImageFont.truetype(P.replace('Regular','Bold') if g else P,t)
d.rectangle((62,62,W-62,H-62),outline=N,width=3)
def c(y,t,s,g=False,f=N): d.text((W/2,y),t,font=F(s,g),fill=f,anchor='mm')
c(235,'MAURICE D’OCAGNE',52); d.line((355,333,845,333),fill=N,width=2)
c(465,'Le Calcul',122,True); c(590,'simplifié',122,True)
c(735,'par les procédés mécaniques',54); c(800,'et graphiques',54); c(930,'Esquisse générale',50)
d.line((355,1035,845,1035),fill=N,width=2)
c(1130,'D’après la troisième édition, 1928',46)
c(1400,'Édition numérique annotée',46,False,B); c(1465,'Texte intégral',40,False,B)
c(1610,'Jonathan Boetsch',44); c(1668,'2026',38)
im.save(sys.argv[1],quality=93)
