# Charte USTS dans une publication

Ce que la charte USTS ajoute aux étapes de [SKILL.md](SKILL.md), selon l'état du site lu à l'étape 1 (`charte.py etat`). `<charte>` est le dossier de la skill **charte-usts** (section « Chemins » de SKILL.md). État `sans` : la charte a été écartée exprès, rien de ce fichier ne s'applique et tu ne proposes rien.

Sommaire : Étape 1, préparer le dossier · Étape 3, relire · Étape 4, présenter · Étape 5, corriger.

## Étape 1 : préparer le dossier

- **`autonome usts/X.Y`** : page faite aux couleurs USTS en artifact, le kit est intégré à la page. Remets-la en fichiers : `python3 <charte>/scripts/charte.py extraire /tmp/<nom>/nouveau` (section « Publier » de `<charte>/environnements/claude-ai.md`). Le site part avec une page qui pointe vers `charte/` et le dossier `charte/` officiel, jamais avec la page autonome. Refus (le kit a été retouché dans la page) : rien n'est écrit ; régénère la page autonome depuis sa source avec `integrer`, recopie-la en `index.html`, puis recommence. Sans source (artifact d'une autre conversation, page reçue d'un collègue) : refais la page comme le cas « Page hors kit » de la skill charte-usts (gabarit, contenu et `<style>` propre de la page repris, jamais le bloc `usts-charte`), montre-la, puis recommence avec elle.
- **`kit usts/X.Y`** : le site est déjà en fichiers. Ne touche jamais à `charte/` ; s'il manque, `python3 <charte>/scripts/charte.py installer /tmp/<nom>/nouveau` le dépose à la version du site.
- Dans ces deux cas, pose d'office la typographie française : `python3 <charte>/scripts/charte.py typo /tmp/<nom>/nouveau` (en republication, avec `--sauf-identiques-a /tmp/<nom>/depot` : seules les pages que la personne change sont touchées) (espaces insécables avant `: ; ! ?`, dans « », dans « 1 500 € » et « [À COMPLÉTER] », texte visible seulement). Ce n'est pas un point à faire valider : annonce-le en une ligne à l'étape 4 si le script a changé quelque chose.
- **`hors-kit`** (aucune balise `usts:charte`) : rien à faire ici ; l'étape 3 dit quoi proposer.

## Étape 3 : relire

### Site au kit (état `kit` ou `autonome`)

Lis en entier les règles de la version du site et les preuves autorisées : `python3 <charte>/scripts/charte.py consignes --version <version>` les affiche (n'ouvre pas les fichiers du dossier de la skill : certains outils, comme Claude Code, le refusent). Le connecteur vérifie que les fichiers de `charte/` sont officiels ; toi, tu juges ce que les fichiers ne disent pas :
- **preuves** : chaque chiffre, client, récompense, résultat, citation ou témoignage vient de `preuves.md` (une ligne `[À COMPLÉTER]` n'en est pas une) ou de ce que la personne a dit dans cette conversation ; sinon, c'est un point à vérifier ;
- **`[À COMPLÉTER]`** restés dans la page : chaque occurrence est un point à vérifier, les visiteurs le verraient ;
- **ton** (chapitre 09) : vouvoiement, « IA » et jamais « AI », guillemets français et capitales accentuées, mots à éviter de la liste (« révolutionner », « remplacer l'humain », « formation Qualiopi »…), aucun émoji dans un document ;
- **logos** : blanc sur fond sombre, noir sur fond clair, toujours depuis `charte/logos/` ;
- **couleurs** : un seul mode par page (présentation : ouverture, intercalaires et clôture en signature, contenu en éditorial) ; le `<style>` de la page n'utilise que les variables du kit ; un seul mot ou groupe vert par titre, aucun vert néon sur fond blanc, le vert reste un accent ;
- **double flèche** ni pivotée ni retournée (pas de `rotate` ni de `scaleX(-1)` sur elle) ;
- **message** : une idée, un titre court, un appel à l'action.

Formule ces points pour la personne, sans jargon (« le chiffre de 300 clients n'apparaît pas dans les preuves validées par USTS »).

Ces points entrent dans la liste de l'étape 4, après les données sensibles, numérotés avec les autres.

### Site hors kit (état `hors-kit`)

Prépare la proposition « Mettre ce site aux couleurs USTS ? » de l'étape 4, sauf si le site est une application ou un outil (calculateur, jeu, tableau de bord interactif) plutôt qu'une page à lire, ou si la personne a déjà répondu à cette proposition pour ce site dans cette conversation. Note s'il porte une autre marque (logo ou nom d'un client comme émetteur, couleurs d'un tiers) : cela change l'option recommandée.

## Étape 4 : présenter

### Site au kit

- La typographie posée d'office (étape 1) tient en une ligne : « Typographie : espaces insécables posées (avant : ; ! ?, dans « » et dans les prix). »
- Les constats du connecteur sur la charte, en langage courant :
  - `charte_modifiee` : « Les fichiers de la charte USTS du site ont été retouchés (<fichiers>) : il ne serait plus aux couleurs officielles. » → remettre les fichiers officiels (`charte.py installer`, qui garde la version du site) et, si l'effet voulu respecte la charte, l'obtenir dans le `<style>` de la page.
  - `charte_ancienne` : « Le site utilise la charte USTS <X> ; la version <Y> est sortie. » → question à choix **Passer à la charte <Y>** (recommandé) ou **Garder la charte <X>**. Pour passer : remplace `usts/<X>` par `usts/<Y>` dans la balise `usts:charte` de chaque page, `charte.py installer /tmp/<nom>/nouveau --version <Y>`, relis la page contre les règles de <Y> (`charte.py consignes --version <Y>`), montre-la, puis reprends à l'étape 2. Garder : rien ne change, le site reste conforme à sa version.

### Site hors kit : proposer la charte

Ajoute à l'appel de « Que fait-on ? » une seconde question, **Mettre ce site aux couleurs USTS ?**, avec trois options. L'intitulé de « Que fait-on ? » ne dit alors pas « rien à signaler » : il annonce « Le site n'est pas aux couleurs USTS : voir la question suivante. » Mets en premier, avec « (recommandé) », l'option qui convient au site :
- **Mettre aux couleurs USTS** : « je refais la page à partir d'un gabarit de la charte, avec le même contenu, et vous la remontre avant de publier ». Recommandée, donc en premier, pour un site émis par USTS (USTS s'y présente comme auteur ou émetteur, comme dans « USTS anime… », ou la personne le dit) et dès qu'aucune autre marque n'y apparaît ;
- **Garder ce style, ne plus me le proposer** : « une balise invisible pour les visiteurs retient ce choix ». Recommandée, donc en premier, seulement pour le site d'un client ou d'une autre marque (relevé à l'étape 3) ;
- **Pas maintenant** : rien ne change, la question reviendra à la prochaine publication.

Sans outil de choix, c'est le dernier point de la liste, avec ces trois réponses. Suites :
- **Mettre aux couleurs** : suis la section « Modifier une page existante », cas « Page hors kit », de la skill charte-usts, pour **chaque page HTML** du site (les images et autres fichiers restent ; les feuilles de style propres au site ne servent plus). Montre les nouvelles pages, puis reprends à l'étape 1 avec elles. Au-delà de trois pages, c'est une refonte : propose plutôt de la faire à part, après cette publication, et suis la réponse à « Que fait-on ? » pour celle-ci. La réponse à « Que fait-on ? » ne vaut pas accord pour cette nouvelle version : tu la présentes de nouveau.
- **Garder ce style** : `python3 <charte>/scripts/charte.py ecarter /tmp/<nom>/nouveau`, renvoie et resimule, puis suis la réponse à « Que fait-on ? », la balise étant le seul changement ; annonce-la en une ligne.
- **Pas maintenant** : suis la réponse à « Que fait-on ? ».

## Étape 5 : corriger

**Site au kit** : corrige la page et son `<style>`, jamais `charte/`. Si la page vient d'un artifact fait avec charte-usts, recopie la page corrigée sur sa source, puis refais la page autonome (`integrer`) et montre-la, pour que l'artifact montre ce qui sera publié.
