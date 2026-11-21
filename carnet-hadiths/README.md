# Carnet de hadiths — données pour la rubrique « Hadiths » du site

Ce dossier contient **tout le carnet de hadiths de Clara** (24 thèmes, 102 fiches), repris du document Claude Docs « Mon carnet de hadiths » (état du 21/11/2026), pour en faire une rubrique du site « Un Coran Arab ».

**Avant de toucher à quoi que ce soit : lire `REGLES.md`.** Il contient toutes les règles de Clara et la méthode pour ajouter un hadith.

À partir de maintenant, **ces fichiers sont le carnet** : les nouveaux hadiths s'ajoutent ici (une fiche JSON de plus, sa ligne dans `themes.json` et `index.json`), et le site les affiche. Le document Claude Docs reste comme archive.

## Ce que Clara attend de la rubrique
- Une rubrique bien séparée de la traduction du Coran (le site annonce une traduction « sans source externe » : la rubrique Hadiths doit se distinguer clairement).
- La navigation du carnet : **thèmes → liste des hadiths du thème → carte (résumé) → fiche complète**, avec retour facile à la carte et à la liste.
- Une recherche, et des filtres utiles (thème, compagnon, transmetteur, recueil, authenticité).
- Les couleurs et la mise en forme décrites dans `REGLES.md` (partie 8) : noms en vert, citations en italique, cases bleues / violettes / vertes / jaunes / orange.
- Les **arbres des chaînes dessinés automatiquement** (voir plus bas), avec les années de mort sous l'arbre.
- Les versets cités peuvent renvoyer à leur page de la traduction du site (ex. « Coran 2:185 »).
- Lisible sur téléphone. Un bouton pour imprimer une fiche serait apprécié.

## Les fichiers
```
carnet-hadiths/
  README.md          ce fichier
  REGLES.md          les règles de Clara + la méthode pour ajouter un hadith
  donnees/
    index.json       liste courte : [{num, theme, titre, copie_de}]
    themes.json      les 24 thèmes (dans l'ordre)
    fiches/1.1.json  une fiche par hadith (102 fichiers)
    pages.json       le « Mode d'emploi » du carnet (lexique, comment lire la phonétique…)
  outils/            petits scripts de vérification (compter les passages, chercher un homme dans le Taqrîb)
```

### `themes.json`
```json
{
  "num": 1,
  "titre": "La religion est-elle faite pour être facile ?",
  "epigraphe_et_intro": [blocs],      // verset en arabe (۞ … ۞), traduction, intro
  "reflexion_de_clara": [blocs],      // thèmes 13 et 18 seulement
  "ce_que_dit_le_coran": [blocs],     // phrase d'intro + un tableau par passage + « En résumé »
  "autres_parties": [],
  "liste": { "intro": [blocs], "hadiths": [{ "num", "hadith_html", "reference_html", "temoins_html" }] },
  "fiches": ["1.1", "1.2", ...]
}
```

### `fiches/<num>.json`
```json
{
  "num": "1.1", "theme": 1,
  "titre": "Le bédouin qui urine dans la mosquée", "titre_html": "…",
  "copie_de": null,            // ou "1.1" pour une ancienne copie (2.4, 14.6, 14.7, 15.8, 15.9, 15.10, 19.5)
  "note_haut": [blocs],         // ex. « Même fiche que la 1.1 (thème 1), reprise ici pour ce thème : … »
  "sections": [ { "titre": "Authenticité d'après moi", "blocs": [blocs] }, … 7 sections … ],
  "carte": { "titre_html": "…", "lignes": [ { "libelle": "Référence", "html": "…", "fond": "vert" } ] },
  "arbre": {
    "ancien_widget": ["6f77dc1b-1ed3"],    // id de l'ancien dessin dans Claude Docs (pour mémoire)
    "dates": { "transmetteurs": [{ "nom", "mort" }], "auteurs": [{ "nom", "mort" }] }   // années de mort en hégire
  },
  "origine": { "document": "…", "onglet": "…" }
}
```
Les 7 sections sont toujours, dans cet ordre : Authenticité d'après moi · Le texte · Le récit · La chaîne de transmission · Les versions · Une seule chaîne ou plusieurs ? · Ce que faisaient les compagnons (cette dernière contient aussi la règle d'aujourd'hui, le débat, l'essence et « Les versions changent-elles le sens ? »).

### Les blocs
Chaque bloc a un `type` :
- `p` : un paragraphe, `{ "type": "p", "html": "…" }` ;
- `titre` : un sous-titre, `{ "type": "titre", "niveau": 4, "html": "…" }` ;
- `liste` : `{ "type": "liste", "ordonnee": false, "items": ["html", …] }` ;
- `tableau` : `{ "type": "tableau", "lignes": [ [ { "html", "fond"?, "colspan"?, "rowspan"?, "entete"? } ] ] }` ;
- `arbre` : l'emplacement de l'arbre des chaînes, `{ "type": "arbre", "widget": "…", "legende": "Arbre des chaînes · 3 compagnons, 7 élèves" }`.

`fond` vaut `bleu`, `violet`, `vert`, `jaune`, `orange`, `gris` ou `rouge` (sens : `REGLES.md`, partie 8). Une case qui a plusieurs paragraphes les sépare par `<br><br>` ; un simple retour à la ligne est un `<br>`.

### Le HTML dans les textes
Seulement : `<em>` (italique : citations), `<strong>`, `<br>`, `<ul>/<ol>/<li>`, `<span class="nom">` (noms en **vert**), `<a href="…">`.

Liens internes (à transformer en liens du site) :
- `carte:1.1` → la carte du hadith 1.1 ;
- `fiche:1.1` → la fiche complète ;
- `versions:1.1`, `authenticite:1.1`, `texte:1.1`, `recit:1.1`, `chaine:1.1` → une section de la fiche ;
- `fiche:1.1#<titre>` → une autre partie de la fiche ;
- `theme:1` → le thème ; `liste:1` → la liste des hadiths du thème ; `coran:1` → « Ce que dit le Coran » du thème ; `reflexion:13` → « La réflexion de Clara » ;
- `sommaire` → la page d'accueil de la rubrique.

## Les arbres des chaînes
Dans le document, chaque arbre était un dessin fait à la main. Sur le site, il vaut mieux les **dessiner automatiquement** à partir des données de la fiche :
- les chemins sont dans « Le récit » (3e colonne, « Les chaînes qui rapportent ce passage » : `Compagnon → élève → …`) et dans « La chaîne de transmission » (chaîne complète du texte de référence, et de la version officielle si elle est différente) ;
- le chemin du texte de référence en bleu, la version officielle en violet ; bordure pointillée pour une chaîne coupée ou faible (c'est dit dans les fiches : « chaîne coupée », « faible ») ;
- sous l'arbre : `arbre.dates` (les années de mort en hégire). Pas de dates enregistrées pour 1.3, 1.4, 1.6, 3.1, 15.1 et 18.5 (elles se trouvent dans le texte de la fiche, partie « 2. La chaîne », ou dans l'ancien dessin).

## Vérification faite
Les 22 014 morceaux de texte du document (cases, paragraphes, titres) ont été comparés aux données : **tous sont présents**. Les seules différences sont voulues :
- les boutons de navigation du document (« ↩ Retour à la carte », « ↑ Retour au sommaire ») et les phrases « Les thèmes … sont sur l'onglet suivant » ont été retirés ;
- dans les 7 anciennes copies, « (thème 1, dans cet onglet) » est devenu « (thème 1) » ;
- les titres de colonnes des listes (N°, Hadith, Référence, Témoins directs) ne sont pas répétés dans les données.
