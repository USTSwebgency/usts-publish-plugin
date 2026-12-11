# Charte USTS 1.1 — règles pour l'agent

Source : Charte graphique USTS v1.1 (novembre 2026). Ces règles s'appliquent à toute page, présentation ou document créé aux couleurs USTS. En cas de doute, la charte prévaut ; une dérogation se demande à contact@usts.ai.

## Le kit

- Copier le dossier du kit tel quel dans `charte/` à la racine du site. Ne jamais modifier `charte/usts.css`, un logo, une police ou la houle.
- Poser dans chaque page `<meta name="usts:charte" content="usts/1.1">` et `<link rel="stylesheet" href="charte/usts.css">`.
- Écrire la mise en page dans le CSS de la page uniquement, avec les variables (`--usts-*`, `--fond`, `--texte`, `--accent`…) et les composants du kit. Aucune couleur hors de la palette.
- Partir d'un gabarit : `page.html` (site, mode signature), `page-lecture.html` (guide ou article, mode éditorial), `presentation.html` (16:9), `document.html` (rapport, A4).
- Polices servies par le site (`charte/polices/`). Jamais d'appel à `fonts.googleapis.com` ni `fonts.gstatic.com`.

## 00 — L'essentiel

1. Le logo ne se modifie jamais : blanc sur fond noir, noir sur fond blanc.
2. Un seul mode par support : `mode-signature` (noir, blanc, vert néon) pour le numérique ; `mode-editorial` (blanc, encre, vert matrix) pour les documents. Seule exception : la présentation (ouverture, intercalaires, clôture en signature ; contenu en éditorial).
3. Le vert est un accent : 10 % de la surface au plus à l'écran, 5 % sur papier. Sur du blanc, seule la flèche du logo est vert néon.
4. Une seule famille : Barlow, Arial en secours.
5. La double flèche pointe toujours vers la droite.
6. Une idée par support : un titre court, une preuve, un appel à l'action.

## 01 — La marque

- « USTS » toujours en capitales, sans points ni article. Établissements : « USTS Caraïbes », « USTS Mascareignes ».
- Signature : « Futur Digital ». Accroche : « Surfez la meilleure vague de l'IA ». Conviction : « L'outil pour sublimer l'humain ».
- Agence digitale fondée en 2012, spécialisée en IA : recherche et développement, édition de logiciels, formation, audit, cybersécurité et souveraineté. Hexagone et outre-mer.

## 02 — Le logo

- Utiliser uniquement les fichiers de `charte/logos/` :
  - fond noir ou sombre : `usts-blanc-signature.svg`, ou `usts-blanc.svg` ;
  - fond blanc ou clair : `usts-noir-signature.svg`, ou `usts-noir.svg` ;
  - favicon : `usts-pictogramme-carre-noir.svg`.
- Tailles minimales : 160 px de large avec signature ; en dessous, version sans signature (`usts-blanc.svg`, `usts-noir.svg`), 64 px au moins ; pictogramme, 16 px au moins.
- Rien dans la zone de protection (déjà intégrée aux fichiers) : ni texte, ni image, ni bord.
- Interdits : déformer, changer les couleurs, incliner ou pivoter, inverser la flèche, recomposer la signature, ajouter un effet (ombre, lueur), poser sur un fond chargé (photo sans voile noir, motif), mettre le logo blanc sur un fond clair.
- Placement : en-tête à gauche (site, document) ; en pied à gauche sur une diapositive.

## 03 — Les couleurs

- Signature : fond `#000000`, texte `#FFFFFF`, accent vert néon `#1DFF22`, texte secondaire gris 400 `#9A9A9A`.
- Éditorial : fond `#FFFFFF`, texte encre `#0A0A0A`, accent vert matrix `#008F11` (titres ≥ 18,7 px en gras, filets, puces), petit texte vert et liens en vert profond `#006B0D`, texte secondaire gris 700 `#4D4D4D`.
- Ambre `#B45309` : mise en garde. Rouge `#C62828` : erreur, interdit. Jamais en décor.
- Contraste AA : 4,5:1 pour le texte, 3:1 pour un grand titre. Les rôles du kit le respectent ; ne pas inventer d'autre couple.
- Graphiques : la donnée clé en vert, les autres séries en gris. Aucune autre couleur.

## 04 — La typographie

- Titre 1 et 2 : ExtraBold 800. Titre 3 : SemiBold 600. Sous-titre : Medium 500. Texte : Regular 400.
- Sur-titre (`.surtitre`) : Medium, capitales espacées de 0,2 em. Les capitales sont réservées aux sur-titres et mentions courtes.
- Aligner à gauche. Ne jamais justifier ; ne pas centrer plus de deux lignes.
- Emphase en SemiBold (`<strong>`), jamais par le soulignement ni la couleur. Italique pour les citations et titres d'œuvres.
- Un seul mot ou groupe de mots en vert dans un titre (`<span class="accent">`).

## 05 — Les éléments graphiques

- Double flèche : puce (`.puces`), bouton (`.bouton`), fin de titre (`.titre-fleche`). Une flèche par bloc de texte ; répétition seulement en rythme (`.rythme`, cinq flèches). Dans un texte brut, l'émoji ⏩.
- Boutons en pilule ; aplats et images à angles droits. Ni ombre, ni dégradé, ni contour décoratif.
- Encadrés : `.encadre` (« À retenir », vert pâle) ; `.encadre--garde` (mise en garde, ambre clair).
- Tableaux (`.tableau`) : en-tête foncé, texte blanc, filets horizontaux gris, pas de quadrillage vertical.
- Houle : en bas d'un bloc (`.fond-houle`), jamais sous le texte ; une seule ligne d'accent.
- Pictogrammes : au trait, une couleur, 2 px pour 24 px (Lucide).

## 06 — L'image

- Montrer la vague, l'humain au travail, la technologie réelle. Éviter les robots humanoïdes, cerveaux lumineux, hologrammes bleus, poignées de main, banques d'images.
- Photos assombries et légèrement désaturées ; voile noir de 40 à 60 % sous tout texte posé sur une photo.
- Image générée par IA : fonds et textures seulement, jamais une personne, un client, un lieu ou un événement présenté comme réel, jamais de logo ni de texte généré.

## 07 — Les applications

- Site et applications : mode signature, boutons vert néon à texte encre.
- Documents : mode éditorial ; logo noir à gauche et filet vert matrix en en-tête ; mentions légales et pagination en pied ; titres de niveau 2 en vert matrix.
- Présentations : une idée par diapositive, trois points au plus.
- Mentions légales : « USTS · SASU au capital de 833 € · RCS Paris 801 899 154 · 1 rue Fulton, 75013 Paris · contact@usts.ai · usts.ai ».

## 09 — Le ton éditorial

- Vouvoiement partout. Phrases courtes, une idée par phrase. Verbes d'action à l'impératif ou à l'infinitif.
- La preuve avant la promesse : chaque chiffre a une source. N'utiliser que les preuves de `preuves.md` et celles fournies dans la demande ; sinon écrire [À COMPLÉTER] et demander.
- L'IA est un outil au service des équipes : elle ne les remplace jamais.
- « IA », jamais « AI ». Guillemets français « », espace insécable avant : ; ! ? et à l'intérieur des guillemets, capitales accentuées (« À », « É »), « 1 500 € » et non « 1500€ ».
- Écrire : agents IA, IA agentique ; passer à l'action, déployer, mesurer ; sur mesure, souverain, sécurisé ; vos équipes, vos métiers ; « organisme de formation certifié Qualiopi ».
- Éviter : « robots », « intelligence magique », révolutionner, disrupter, « la meilleure solution du marché » sans preuve, « remplacer l'humain », « sans effort », « formation Qualiopi », « formation certifiée Qualiopi ».
- Aucun émoji dans un document ; trois au plus dans une publication, l’émoji ⏩ devant l’appel à l’action.
- N'inventer ni chiffre, ni client, ni citation, ni témoignage. Un client n'est cité qu'avec son accord.

## 10 — Avant de publier

1. Le logo est un fichier officiel, intact : blanc sur fond noir, noir sur fond blanc.
2. Le fond et l'accent appartiennent au même mode.
3. Le vert ne dépasse pas 10 % de la surface ; aucun vert néon sur du blanc.
4. Les textes sont en Barlow, ou en Arial, et lisibles sur un téléphone.
5. La double flèche pointe vers la droite.
6. Une idée, un titre court, un appel à l'action.
7. Chaque chiffre a une source ; chaque client cité a donné son accord.
8. Vouvoiement, orthographe et typographie sont relus.
9. Le format correspond à la plateforme ; la vidéo est sous-titrée.
10. Une seconde personne a relu avant la diffusion.
