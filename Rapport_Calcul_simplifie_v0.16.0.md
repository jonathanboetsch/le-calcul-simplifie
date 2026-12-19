# Rapport v0.16.0 (19 décembre 2026) : charte visuelle et collation

## Charte (`sources/charte.css`, chargée en dernier dans toutes les pages)
- Liens : couleur du texte, donc lisibles le jour et la nuit. Le bleu marine venait de la feuille par défaut de KOReader (`a[href] { color: navy }`).
- Une seule couleur ajoutée, le rouge brique #b85c43 (contraste 4,5 sur blanc, 4,6 sur noir), réservée à l'éditeur numérique.
- Cadres, barre épaisse et police imposée supprimés. Titres modernes à gauche, titres de 1928 centrés.
- Appels de note uniformes (petits, en exposant, non soulignés) ; numéro de page du PDF en gris.
- Correction : les fiches des premiers chapitres (feuille de style distincte) ne recevaient pas la couleur depuis la v0.15.0.
- Correction : 109 liens du répertoire visaient des points situés dans des notes, d'où des notes parasites dans KOReader. Plus aucun lien de ce type hors appels.

## Contrôles
EPUBCheck 0 erreur ; aucun lien cassé ; texte de 1928 inchangé. Rendu jour et nuit vérifié dans un navigateur imitant les réglages de KOReader, pas dans KOReader.

## Collation
Voir `collation/REGISTRE.md` : 18 pages, 0 faute.
