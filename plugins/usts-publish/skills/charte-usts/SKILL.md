---
name: charte-usts
description: Créer une page, un site, une présentation ou un document aux couleurs USTS à partir du kit officiel de la charte (logos, police Barlow, usts.css, gabarits), dans un artifact claude.ai comme en fichiers dans un projet. À utiliser dès qu'un collègue demande une page web, une landing page, un site, une présentation ou un diaporama, un rapport, un compte rendu, une note, une fiche ou tout document à partager ou à imprimer, même sans parler de charte ; et quand il demande « aux couleurs USTS », « charte USTS » ou de mettre une page existante aux couleurs USTS. Pas pour du code applicatif, un graphique seul ou un visuel pour les réseaux sociaux. Dès ta première phrase, avant tout outil : annonce la charte USTS et invite à dire si c'est pour un client (si la demande nomme déjà un client, n'annonce pas la charte : pose la question de la charte) ; n'annonce ni ne lance de recherche dans les connecteurs de la personne (Drive, mails, ClickUp…).
---

Plugin USTS Publish, version 1.20261215.1037. Si la personne demande quelle version d'USTS Publish elle utilise, donne ce numéro.

# Créer aux couleurs USTS

Ce qu'un collègue demande (page, présentation, document) naît aux couleurs USTS, à partir du kit officiel. Le kit est dans `marques/usts/<version>/` à côté de cette skill (dans le dépôt source : `marques/usts/` à la racine) : `usts.css`, `logos/`, `polices/`, `motifs/`, `gabarits/`, `regles.md`, et `marques/usts/preuves.md`. Le script `<skill>/scripts/charte.py` (`<skill>` : le dossier de cette skill, `${CLAUDE_SKILL_DIR}` ; s'il reste `${` ici, comme dans claude.ai, c'est le dossier d'où tu as lu ce SKILL.md) fait toutes les manipulations du kit : tu ne recopies jamais à la main le contenu d'un fichier du kit.

## Environnement

- **claude.ai** (bac à sable avec `/mnt/user-data/`, la page se montre en artifact) : annexe `claude-ai`.
- **Projet en fichiers** (Claude Code, Cursor, Codex) : annexe `local`.

Avant d'écrire, lance `python3 <skill>/scripts/charte.py consignes --environnement <claude-ai|local>` et lis toute sa sortie : l'annexe de ton environnement, les règles de la charte (`regles.md`) et les preuves autorisées (`preuves.md`). Passe toujours par cette commande plutôt que d'ouvrir ces fichiers : certains outils (Claude Code) refusent de lire le dossier de la skill, le script y a accès. Les étapes ci-dessous valent partout ; l'annexe dit où écrire les fichiers et comment montrer le résultat.

## 1. Choisir la charte

- **Aucun indice d'une autre marque** : applique la charte USTS sans poser de question, et annonce-le dans **la toute première phrase de ta réponse, avant de lancer le moindre outil** : « Je l'habille aux couleurs USTS (charte 1.1) ; dites-moi si c'est pour un client. » (avec le numéro de la version utilisée). Ne la répète pas à la fin.
- **Indice d'une autre marque** : la page est au nom d'un client ou d'une autre entreprise (« une page pour le client Dupont », « la landing de la mairie »), la personne fournit un logo, impose des couleurs ou une police, ou joint la charte d'un tiers. Avant d'écrire quoi que ce soit, pose une question à choix (l'outil de questions à choix de ton interface s'il en a un, sinon une liste numérotée). Ta première phrase n'annonce ni la charte USTS ni son kit, le choix n'étant pas fait : elle dit seulement que tu demandes d'abord quelle charte suivre (« C'est pour un client : quelle charte suit-on ? »). Options :
  - question : « Quelle charte pour cette page ? »
  - **Charte USTS** : la page est émise par USTS, logo et couleurs USTS ;
  - **Charte du client / sans charte USTS** : ni logo ni couleurs USTS, la page suit les éléments fournis.
- **Sans charte USTS** : n'utilise pas le kit (pas de dossier `charte/`, pas de logo USTS), mais pose dans le `<head>` de chaque page `<meta name="usts:charte" content="sans">`. C'est ainsi que la publication et la republication sauront que la charte a été écartée exprès et ne la reproposeront pas ; sans cette balise, la relecture proposerait de mettre la page aux couleurs USTS. Sur un dossier de site, `python3 <skill>/scripts/charte.py ecarter <dossier>` la pose dans chaque page. Sans police fournie par la personne, utilise une police du système (`system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif`) ; une police fournie se met en fichier dans le site. Jamais d'appel à Google Fonts ni à un autre service de polices : il transmet l'adresse IP de chaque visiteur (RGPD), et la publication le signalerait.
- La demande dit déjà « aux couleurs USTS » ou « charte USTS » : ni question ni annonce.
- La demande écarte la charte (« sans la charte USTS », « style neutre », « pas aux couleurs USTS ») : ni question ni kit, comme pour « Sans charte USTS ».

## 2. Choisir le gabarit

| Demande | Gabarit | Mode |
|---|---|---|
| Page, landing page, site, événement, offre | `page` | signature (noir, blanc, vert néon) |
| Guide, article, procédure ou FAQ à lire en ligne | `page-lecture` | éditorial |
| Présentation, diaporama, support de réunion | `presentation` (16:9, au clavier) | ouverture, intercalaires et clôture en signature ; contenu en éditorial |
| Rapport, compte rendu, note, proposition, fiche à imprimer ou en PDF | `document` (A4) | éditorial |

Un format de fichier nommé (Word, PowerPoint) sort de ce kit HTML : suis la skill de ce format, en appliquant les couleurs, la typographie et le ton de `regles.md`.

## 3. Écrire la page

1. Copie le gabarit avec `python3 <skill>/scripts/charte.py gabarit <gabarit> <fichier.html>` (chemin du fichier : voir l'annexe). Si tu n'as pas encore lu les consignes (section « Environnement ») pour la version de la charte copiée, lance `charte.py consignes --version <version>` comme l'indique la commande, et **lis tout** avant d'écrire.
2. Garde l'en-tête du gabarit : `<meta name="usts:charte" content="usts/…">`, `<link rel="stylesheet" href="charte/usts.css">`, le favicon, la classe de mode sur `<body>` ou sur chaque diapositive.
3. Écris la mise en page **uniquement dans le `<style>` de la page**, avec les variables (`--usts-*`, `--fond`, `--texte`, `--accent`, `--surface`…) et les composants du kit : `.bouton`, `.puces`, `.titre-fleche`, `.encadre`, `.encadre--garde`, `.tableau`, `.chiffre-cle`, `.surtitre`, `.accent`, `.fond-houle`, `.pied`. Ils sont décrits dans les commentaires de `usts.css` et montrés dans les gabarits.
4. Interdits :
   - modifier `charte/usts.css`, un logo, une police ou la houle, ou en recopier le contenu dans la page ;
   - une couleur hors de la palette, une autre police, un appel à Google Fonts ;
   - un logo autrement que par `<img src="charte/logos/…">` : blanc sur fond noir (`usts-blanc*.svg`), noir sur fond blanc (`usts-noir*.svg`) ;
   - faire pivoter, retourner ou recolorer la double flèche.
5. Remplace tout le contenu d'exemple du gabarit (textes, dates, lieux, tarifs, liens, ligne « Contenu d'exemple ») : il est fictif, même quand il ressemble à la demande (le gabarit `page` parle d'une formation IA du 12 mars à Paris 13e). Retire les sections inutiles plutôt que de laisser du texte de remplissage. Garde le pied de page avec les mentions légales (page, document).

## 4. Ton et preuves

- Ton : chapitre 09 de `regles.md` (vouvoiement, phrases courtes, verbes d'action, « IA », typographie française, lexique).
- Chiffres, clients, récompenses, résultats : **uniquement** ceux de `preuves.md` et ceux que la personne donne dans sa demande. Une ligne `[À COMPLÉTER]` de `preuves.md` n'est pas une preuve.
- Il manque une preuve ou une information pratique dont la page a besoin (tarif, horaires, adresse, lien d'inscription, nom d'un intervenant) : écris `[À COMPLÉTER]` à sa place et liste ces manques en une ligne à la fin de ta réponse. N'invente ni chiffre, ni client, ni citation, ni témoignage, ni information pratique.
- Tes seules sources sont la demande, ce que la personne a dit ou joint dans la conversation, et `preuves.md`. **Ne fouille pas ses connecteurs** (Drive, Gmail, agenda, ClickUp, CRM…) ni le web pour compléter la page : c'est à elle de fournir ce qui manque, et un document trouvé ailleurs peut être périmé ou confidentiel. Seule exception : elle te demande expressément d'y chercher (« reprends le programme du Drive »).
- Rédiger le texte descriptif (programme, bénéfices, étapes) à partir de la demande et des offres de `preuves.md` est attendu ; ce qui se vérifie (chiffre, date, prix, nom, résultat) vient de la demande ou de `preuves.md`.

## 5. Vérifier, puis montrer

Avant de montrer la page, relis-la contre la checklist « Avant de publier » (chapitre 10 de `regles.md`) et corrige ce qui ne va pas :

1. Logos : fichiers de `charte/logos/` seulement, blanc sur fond sombre, noir sur fond clair.
2. Un seul mode par support (présentation : l'exception prévue).
3. Le vert reste un accent (10 % de la surface au plus) ; aucun vert néon sur du blanc ; un seul mot ou groupe vert par titre.
4. Barlow du kit, rien d'externe ; lisible sur un téléphone.
5. Double flèche vers la droite (composants du kit).
6. Une idée, un titre court, un appel à l'action.
7. Chaque chiffre a une source de `preuves.md` ou de la demande.
8. Vouvoiement, orthographe et typographie (espaces insécables avant `: ; ! ?` et dans « », « 1 500 € »).

Montre ensuite la page comme l'indique l'annexe. Si elle est destinée à être diffusée, rappelle en une ligne le point 10 : une seconde personne la relit avant diffusion.

## Modifier une page existante

- **Page au kit** (balise `usts:charte` présente) : garde sa version de la charte, retouche la source (l'annexe dit comment la retrouver) et seulement le `<style>` de la page et le contenu. Ne change pas de version de charte sans que la personne le demande.
- **Page hors kit**, quand la personne demande de la mettre aux couleurs USTS : repars du gabarit qui convient et reprends-y le contenu, réécrit selon le ton USTS.
- **Page sans charte USTS par choix** (balise `usts:charte` à `sans`) : ne propose pas la charte, et garde la balise.

## Publier

La publication passe par la skill **publish-site**. Le site publié contient la page qui pointe vers `charte/` et le dossier `charte/` officiel, jamais la page autonome de l'artifact : l'annexe dit comment l'obtenir (`charte.py extraire`).
