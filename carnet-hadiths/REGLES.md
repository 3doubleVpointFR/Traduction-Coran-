# Les règles du carnet de hadiths de Clara

À lire **avant tout travail** sur la rubrique Hadiths : ajouter un hadith, corriger une fiche, changer la mise en page.
Ces règles viennent de Clara (novembre 2026). Elles ont été appliquées aux 102 fiches de `donnees/fiches/`, qui servent de modèles : en cas de doute, regarder comment une fiche existante a été faite (1.1, 1.5 et 15.1 sont de bons modèles).

Phrase clé de Clara : **« je veux pas d'erreur »**.

---

## 1. Principes généraux

### 1.1 Des mots simples (règle n° 0)
Le carnet est grand public : « un enfant doit pouvoir le lire ». Phrases courtes, mots de tous les jours.
Un mot savant est remplacé, ou expliqué entre parenthèses la première fois :
- sahîh → authentique (sahîh) ; gharîb → « rare » ; mursal → chaîne coupée ;
- compilateur → auteur du recueil ; interrompue → coupée ; consensus → accord de tous ; juristes → savants ;
- successeur → élève des compagnons ; abrogé → annulé ; approbation tacite → accord silencieux ;
- i'tikâf → rester à la mosquée pour adorer Allah ; bête assommée → bête tuée par un coup.

### 1.2 Aucune erreur
- Tout vérifier dans les textes eux-mêmes (voir la partie 6 et `outils/`). Relire l'**arabe** : les traductions anglaises (sunnah.com) se trompent parfois de sujet ou de personne.
- Une date, un nom ou un nombre qu'aucune source ne donne : écrire **« ? »** (ou « date de mort non donnée »). Ne jamais deviner.
- Ne jamais écrire « aucune version », « nulle part », « n'existe pas » sans avoir cherché dans les textes **complets** (les six recueils, le Muwatta', ad-Dârimî, le Musnad d'Ahmad entier). Quand Clara demande « t'es sûr ? », refaire la recherche par un autre chemin (autres mots, autre livre), au lieu de répéter la première réponse.
- Ne jamais dire que tout le monde est d'accord (« accord de tous », ijmâ') si une source ne le dit pas.
- Chaque avis porte le **nom** du savant qui le donne ; un avis qu'on n'a pas pu vérifier est retiré ou signalé.
- Dire honnêtement quand on n'a rien trouvé, ou quand on n'a pas trouvé de jugement sur une chaîne.
- Ne pas juger les intentions des gens.

### 1.3 Le Coran
- Un verset s'explique **seulement par d'autres versets** (références données), jamais par un hadith ou un commentaire. Le contexte d'un verset se dit avec les mots des versets autour.
- Les versets sont **traduits par Claude, mot à mot depuis l'arabe, sans crochets [ ]** (règle du 21/11/2026 : plus de mots ajoutés entre crochets). Arabe : texte Tanzil « simple », extrait exact, entre ﴿ ﴾. Dans « Ce que dit le Coran », le verset est en français seulement.
- Le site « Un Coran Arab » a sa propre traduction : un verset cité peut renvoyer à sa page sur le site.

### 1.4 La typographie
- **Noms en vert** : personnes (compagnons, transmetteurs, savants, prophètes), et livres cités. Dans les données : `<span class="nom">…</span>`.
- **Citations en italique**, entre guillemets français : *« … »*.
- Accents longs : **â î û ô** (jamais á í ú ó). Écrire les caractères tels quels.
- Toujours « le Prophète ﷺ ».
- Phonétique à la française : â, î, oû longues ; ou = « ou » ; ' = 'ayn ; kh, gh, dh (ذ), th (ث), ch (ش), q ; ض → d, ظ → z, ص → s, ط → t ; aucune lettre pointée ; formes de pause en fin de phrase **et aux virgules** (adhbah, armî, fi-l-masjid,) ; trait d'union pour éviter une fausse lecture (fa-ghannat-hâ). Chercher « sh » dans toute phonétique : on écrit « ch ».

### 1.5 Les thèmes
- Un thème pose **UNE seule question** (ex. « Que faire quand on doute ? »). Autant de thèmes qu'il faut.
- Un même hadith peut aller dans plusieurs thèmes (« tu peux faire un doublon, c'est pas grave »). Sur le site, pas besoin de copie : une fiche peut simplement apparaître dans deux thèmes. Dans les données actuelles, les anciennes copies ont `copie_de` (2.4 = 1.1, 14.6 = 13.3, 14.7 = 13.5, 15.8 = 1.2, 15.9 = 3.2, 15.10 = 12.2, 19.5 = 7.3) et une phrase d'accroche propre au nouveau thème (`note_haut`). Une correction faite dans une fiche doit être faite aussi dans sa copie, tant que les copies existent.

---

## 2. Le choix du texte de référence (règle 2)

- Le **texte de référence** est la formulation confirmée par le plus de **témoins directs** : des compagnons qui ont entendu ou vu à la source, chacun de son côté. Ce qui compte, c'est combien de personnes ont reçu le hadith à la source, pas combien l'ont transmis ensuite.
- al-Bukhârî et Muslim ne comptent pas plus que les autres recueils.
- Quand un seul compagnon raconte, on compte ses élèves (et les élèves de l'élève quand tout passe par lui).
- Les détails rapportés par un seul témoin vont dans le récit et dans le tableau des versions, avec leur source.
- Appliquer cette règle sans demander à Clara (« fais comme la règle que j'ai dit, ne me demande pas »).

**Version officielle** : si le texte de référence est dans al-Bukhârî ou Muslim, c'est aussi la version officielle (« Pareils / Pareilles »). Sinon, c'est la première version d'al-Bukhârî dans l'ordre du livre, sinon celle de Muslim ; si le hadith n'est dans aucun des deux, il n'y a pas d'autre version officielle (« Pareils »). La carte dit si le grand recueil a pris le même texte, et sinon ce qui change (« Manipulation ? »).

---

## 3. Une fiche, section par section

Ordre des sections (titres exacts) : **Authenticité d'après moi · Le texte · Le récit · La chaîne de transmission · Les versions · Une seule chaîne ou plusieurs ? · Ce que faisaient les compagnons**.

### 3.1 Authenticité d'après moi
Phrase d'ouverture : les **trois critères de Clara** — 1. le Coran soutient-il l'idée du hadith ? 2. les hommes de la chaîne ont-ils existé, et ont-ils rapporté d'autres hadiths ? 3. l'idée est-elle connue des compagnons, et un hadith dit-il le contraire ? Signes : ✅ oui · ➖ le Coran n'en parle pas · ❌ non · ⚠️ un point à savoir.
1. **Bilan d'après moi** (fond vert) : les trois signes, puis le verdict en gras. Verdicts utilisés : « authentique d'après mes critères » · « authentique, à bien comprendre » · « probablement authentique » · « authentique (récit de compagnon) » · « chaîne discutée, idée sûre » · « récit faible, idée sûre » · « faible d'après mes critères ».
2. **« 1. Le Coran est-il d'accord ? »** : une ligne par verset : le verset en français (traduit sans crochets), **Le contexte** (avec d'autres versets), **Pourquoi il va dans le sens du hadith** (ou « Ce qu'il dit pour ce hadith » quand le signe est ➖).
3. **« 2. La chaîne : des hommes qui ont existé ? »** : la chaîne du texte de référence, du compagnon jusqu'à l'auteur du recueil ; une ligne par personne :
   - à gauche : nom (en vert), autre nom entre parenthèses, « m. 125 H · Médine » (année de la mort en hégire ; « date de mort non donnée » si on ne la trouve pas) ;
   - à droite : **Rôle :** … **Réputation :** ✅/⚠️/❌ + jugement **attribué** (Ibn Hajar, adh-Dhahabî, al-Khatîb…) **Hadiths :** « dans les six grands recueils (Ibn Hajar) », « chez X et Y (Ibn Hajar) », « très peu », « hors des six grands recueils »… ;
   - **décompte** quand il est sûr : il compte les AUTRES passages du transmetteur, **sans le hadith de la fiche** (demande de Clara) : « ; N autres passages, hors ce hadith (mon décompte) » ou « ; aucun autre hadith que celui-ci dans les six grands recueils (mon décompte) ». Méthode : chercher le nom complet dans le texte arabe des six recueils, puis retirer tous les passages qui racontent le même hadith (ex. al-Azraq ibn Qays : 5 passages, dont 2 = l'histoire d'Abû Barza → 3 autres). Pas de nombre si le nom est ambigu ou introuvable (on le laisse sans chiffre, exprès) ; « au moins N » quand on ne compte que les passages où le nom est donné en entier ;
   - puis une bande « La version officielle (…) » et **À savoir**.
4. **« 3. L'idée : connue, et pas contredite ? »** : Connue des compagnons ? · D'autres hadiths vont-ils dans le même sens ? · Un hadith dit-il le contraire ?
Ensuite le tableau d'identité (Rapporteurs · Sources · Authenticité · Chaînes).

### 3.2 Le texte
Texte de référence (recueil et numéro), **Arabe** vocalisé (vérifié mot à mot contre la source), **Phonétique** (règles 1.4), **Traduction** fidèle, **Note**.

### 3.3 Le récit (règle 3)
Tableau à trois colonnes : **Le récit · Témoins · Les chaînes qui rapportent ce passage**.
- Le récit assemble toutes les versions sans rien inventer ; une ligne par passage, et **un seul compte par ligne** (couper la phrase si deux détails n'ont pas les mêmes témoins ; la suite commence par « … »).
- « Témoins » sur deux lignes : « k / N compagnons » (combien des N compagnons rapportent ce passage), puis « Nom : a / b » pour chacun (a élèves cités qui rapportent le passage, sur b élèves cités). Quand un compagnon n'a qu'un élève, on compte les élèves de cet élève. « — » : une remarque, ou les mots de quelqu'un qui n'est pas compagnon (explication d'un transmetteur, d'un commentateur).
- 3e colonne : **toutes** les chaînes (« Abû Hurayra → Sa'îd ibn al-Musayyab → az-Zuhrî »), sans les livres (ils sont dans « Les versions »), en précisant qui rapporte quel détail.
- **Couleurs** : la case du passage est en **bleu** si le passage est dans le texte de référence ; la case « Témoins » est en **violet** si le passage est dans la version officielle ; la 3e colonne reste sans couleur. Dans une case bleue, les mots sont ceux du texte de référence ; un mot propre à une autre version est mis entre parenthèses avec son compagnon (ou son transmetteur).
- **Début commun** (21/11/2026, modèle 1.5) : quand une ligne qui commence par « … » a plus de témoins (ou la couleur bleue/violette) que la ligne qui porte son sujet ou son verbe, ce début commun va sur **une ligne à lui**, avec l'union des témoins et des chaînes, et la couleur des lignes qui le suivent (ex. 1.5 : « Puis il passe ses mains mouillées… » puis « … sur le devant de sa tête… », « … sur son turban… »).

### 3.4 La chaîne de transmission (règle 4)
La chaîne complète du texte de référence, « du Prophète ﷺ jusqu'à l'auteur du recueil » : si texte de référence et version officielle sont pareils, une ligne (« Référence et version officielle · pareils ») ; sinon deux lignes (texte de référence en bleu, version officielle en violet).
Puis l'**arbre des chaînes** : tous les compagnons et élèves ; le chemin du texte de référence en bleu, la version officielle en violet (bordé de violet si pareils) ; bordure pointillée pour une chaîne coupée ou faible, ou un maillon qui manque. **Sous l'arbre, les années de mort en hégire** (transmetteurs, puis auteurs des recueils). Conventions : calife ou gouverneur sans date sûre → « entre X et Y » (années de son règne) ; « vers 120 » ; « un peu après 230 » ; « 231 ou après » quand deux hommes du même nom sont possibles ; « (sans doute Ibn Mahdî) » quand l'identité est probable mais pas sûre ; « ? » sinon.

### 3.5 Les versions (règle 5)
Tableau, une ligne par version : recueil (et numéro) · compagnon et élève · ce que la version ajoute au texte de référence. La ligne du texte de référence en premier, en **bleu** (seulement les recueils dont le texte est identique) ; la version officielle en **violet** (si c'est la même : case « Recueil » violette, les deux autres bleues). Ne jamais résumer une version à un seul détail. Signaler une chaîne coupée ou très faible.

### 3.6 Une seule chaîne ou plusieurs ? (règle 6)
Lignes : **La réponse** (combien de compagnons ont reçu le hadith à la source) · **Connu de la plupart des compagnons ?** (combien de compagnons CONNAISSAIENT l'idée ou la pratique, avec un nombre, les noms et les sources : « Oui » = au moins 5, ou une idée du Coran, ou une pratique faite devant tous ; « Quelques-uns » = 2 à 4 ; « Un seul / Une seule » ; « On ne sait pas » ; on ne compte que des compagnons nommés dans la fiche) · **Le mot des savants** (gharîb « rare », 'azîz, mashhûr « connu », mutawâtir, expliqué en mots simples) · **Est-il authentique ?** (degré, avec le nom du spécialiste, et les avis contraires) · **Pourquoi ce texte de référence ?** (quels éléments sont confirmés par combien de témoins). Lignes en plus si besoin : « Qu'est-ce que c'est ? », « Une difficulté », « Qui était … ? ».

### 3.7 Ce que faisaient les compagnons (règle 7) — puis le débat et l'essence
- **Ce qu'ils faisaient eux-mêmes** : leur pratique, les paroles d'un compagnon sur le même sujet (mawqûf), surtout celles laissées de côté.
- **Dans des situations semblables** : récits de la 1re génération (compagnons) et de la 2e (élèves des compagnons) ; une ligne par récit, à gauche le nom en gras, la source et la génération.
- **La règle d'aujourd'hui était-elle déjà celle des compagnons ?** But : voir si ce qu'on présente comme règle, ou comme accord de tous, était déjà leur pratique. Lignes : La question · Les compagnons · Leurs élèves · Les grandes écoles · Tout le monde d'accord ? · **Verdict** (fond vert) parmi : même pratique · ils n'étaient déjà pas d'accord · la règle est venue plus tard · trop peu de traces (une nuance est permise). « Sources : … » à la fin de chaque case. Honnête dans les deux sens.
- **Le débat** autour du hadith (bulle violette) : les débats qui ont compliqué ou déplacé le sens ; distinguer les débats sur un détail dont le texte ne parle pas et ceux qui naissent du texte. Chaque avis porte le nom du savant.
- **L'essence** (fond vert, **en italique**, à la fin) : la morale, l'essence du hadith ; elle ne doit pas être « lisse » : elle garde la difficulté ou la limite quand il y en a une.
- **Les versions changent-elles le sens ?** (fond bleu, en italique).

### 3.8 La carte (résumé de la fiche)
Lignes, dans cet ordre : **Authenticité d'après moi** (signes + verdict en gras + lien « voir le détail ») · **Référence** (lien vers « Les versions ») · **Version officielle / référence** (« **Pareilles.** … » ou « **Pas pareilles.** … » + « **Manipulation ?** ») · **Authenticité** · **Témoins directs** · **Connu de la plupart des compagnons ?** · **Traduction** · **Pourquoi ce hadith répond à la question ?** (modèle 1.5 : « Normalement… Ici, le Prophète ﷺ… : pas besoin de… ») · **Le débat** · **Hier et aujourd'hui** (La question, Compagnons, 2e génération, Écoles ou Savants, **Verdict**) · **La morale** (vert, italique, = une phrase exacte de l'essence) · **Les versions** (bleu, italique, « Changent-elles le sens ? » + le texte de la fiche).
La carte reprend la fiche **mot pour mot** (morale = essence ; « Les versions » = la fin de la fiche).

### 3.9 La ligne du hadith dans la liste du thème
N° · Hadith (titre, la morale en italique — une phrase exacte de l'essence —, puis « Pourquoi ce hadith répond à la question ? ») · Référence · Témoins directs.

---

## 4. Un thème
Titre = la question. Épigraphe (verset en arabe entre ۞ … ۞, en gras, + traduction en italique + « — Coran x:y »), intro, parfois **« La réflexion de Clara »** (thèmes 13 et 18), puis **« Ce que dit le Coran »** : une phrase d'intro, 7 passages (8 au thème 15) en tableaux — titre + **Pourquoi ce verset ?** (son lien avec la question), **Traduction** (français seulement), **Le Coran l'explique** (le contexte et un verset d'ailleurs) —, le dernier souvent **« L'autre côté »** (un verset qu'on oppose, dit honnêtement), puis **« En résumé »**. Ensuite la liste des hadiths et les fiches.

---

## 5. Ajouter un hadith : la méthode

1. **Comprendre la demande de Clara** et choisir le thème (ou en créer un : une seule question).
2. **Chercher toutes les versions** : les six recueils, le Muwatta', ad-Dârimî, le Musnad d'Ahmad **complet** ; puis at-Tabarânî, la Kubrâ d'an-Nasâ'î, 'Abd ar-Razzâq, Ibn Abî Shayba… Chercher avec plusieurs mots distinctifs, pas un seul. Une entrée qui commence sans chaîne (« و… », « فذكره », « مثله ») continue l'entrée d'avant : lire les deux.
3. **Compter les témoins** (compagnons, puis élèves) et **choisir le texte de référence** (partie 2) ; trouver la version officielle.
4. **Écrire la fiche** dans l'ordre de la partie 3, en mots simples, puis la carte et la ligne de la liste.
5. **Les hommes de la chaîne** : Taqrîb at-Tahdhîb d'Ibn Hajar (jugement, date de mort, recueils), puis Tahdhîb, adh-Dhahabî… ; décompte « hors ce hadith » seulement si le nom est sûr.
6. **Triple vérification** avant de montrer à Clara (« relis bien 3x ») :
   - chaque référence contient bien le compagnon et les mots annoncés ;
   - l'arabe, mot à mot et voyelles, contre la source ;
   - chaque affirmation (avis des écoles, citations de savants, numéros) contre une source ouverte ; ce qui ne se vérifie pas est retiré ou signalé ;
   - la carte = la fiche (morale = essence, mot pour mot) ;
   - accents (â î û ô), noms en vert, citations en italique ;
   - pas de version oubliée.
7. Si une copie de la fiche existe dans un autre thème, la mettre à jour aussi.

---

## 6. Numéros et sources
- Numérotation de **sunnah.com** : Fu'âd 'Abd al-Bâqî pour Muslim et Ibn Mâja, avec le rang de la version (« Muslim 892 (6e version) »). Attention : dans le jeu de données fawazahmed0, Muslim n'a **pas** la numérotation de 'Abd al-Bâqî.
- Ahmad : édition **ar-Risâla**. An-Nasâ'î, as-Sunan al-Kubrâ : ar-Risâla. Musannaf d'Ibn Abî Shayba : édition d'**ach-Chithrî** (le fichier OpenITI est l'édition 'Awwâma : convertir, ex. 'Awwâma 20098-20135 → +816 ; vérifier sur tohed.com).
- Abû Dâwûd, al-Marâsîl : n° 457 (hadith.islam-db.com ; 511 dans une autre édition, donner les deux).
- Livres hors des recueils : corpus **OpenITI** (raw.githubusercontent.com ; liste : `https://raw.githubusercontent.com/OpenITI/kitab-metadata-automation/master/output/OpenITI_Github_clone_metadata_light.csv`). La marque « PageVxxPyyy » est à la **fin** de la page yyy.
- Jugements et textes non disponibles en entier (Kubrâ, at-Tabarânî) : dorar.net, hadithprophet.com (notes de Shu'ayb al-Arna'ût), hadithunlocked.com.
- Quand un hadith n'est pas dans les six grands recueils, le dire (Note ou débat, et carte).

---

## 7. Leçons apprises (erreurs déjà faites, à ne pas refaire)
- Trois fois « non » à Clara sur 12.1 parce que la recherche portait sur un extrait du Musnad : toujours le texte complet, et lire les entrées voisines.
- 7.3 : deux versions d'Ahmad oubliées faute d'un mot-clé : chercher avec plusieurs mots.
- 15.6 : relire l'arabe de la chaîne pour savoir **qui parle** (« الذي ذكر الحكم »).
- Muslim 2087 : la traduction anglaise se trompait de sujet ; relire l'arabe.
- Après une simplification de texte, comparer noms et numéros avant/après : aucun fait ne doit se perdre.
- Après chaque copie de fiche, comparer bloc par bloc (fautes de recopie trouvées ainsi : « mashhúr », « sharîb »).

---

## 8. Les couleurs (sens)
- **bleu** `#e7f1fb` : texte de référence (récit, versions, chaîne, arbre) ; « Les versions changent-elles le sens ? » ;
- **violet** `#efedff` : version officielle (récit : case « Témoins » ; versions ; chaîne ; arbre) ; bulle du débat ;
- **vert** `#e5f4e4` : verdict, bilan, essence, morale ;
- **jaune** `#f9eeda` : étiquettes (colonne de gauche des cartes et des tableaux) ;
- **orange** `#f9ece7` : bandes de titre sur toute la largeur ;
- gris `#f0efec`, rouge `#fbebeb` : rares.
Dans les données, `"fond": "bleu"`, `"violet"`, etc.
