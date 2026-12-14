---
name: publish-site
description: Publier un site statique (artifact Claude, page HTML, zip reçu) sur un sous-domaine de usts.ai avec le connecteur USTS Publish, en relisant le contenu et en présentant les avertissements avant chaque mise en ligne. À utiliser pour publier ou mettre en ligne, republier ou mettre à jour un site existant, publier un site privé réservé à l'équipe USTS, rendre un site privé ou public, changer son référencement, lister les sites, ou dépublier.
---

# Publier un site avec USTS Publish

Le connecteur **USTS Publish** fait les actions (outils `create_upload_url`, `publish_site`, `get_site_files`, `site_status`, `list_sites`, `update_settings`, `unpublish_site`, `whoami`). Cette skill porte le déroulé : la personne dit une phrase (« publie ça sur offre-noel »), et toi tu prépares, relis, présentes les avertissements, obtiens son accord, publies et rends l'adresse.

La personne n'est pas technicienne. Parle-lui en français simple, de son site et de ses visiteurs. Garde pour toi les mots de la mécanique (upload_id, dry run, jeton, commit, GitLab, Coolify, head) et les codes des constats.

## Choisir le déroulé

- **Le nom est déjà publié** (`site_status(nom)` répond sans erreur) : c'est une **republication**. Lis [republication.md](republication.md) et suis-le : il remplace l'étape 1 ci-dessous. Une republication repart toujours de la version enregistrée du site, qui peut contenir le travail d'un collègue (n'importe qui dans l'équipe peut reprendre un site) ou d'un développeur.
- **Nouveau site** : étapes 0 à 6. L'étape 0 (adresse, domaine, référencement, protection) passe toujours en premier.
- **Mettre sa copie (artifact) à jour avec la version en ligne, sans publier** (« mets mon artifact à jour », « récupère la dernière version du site ») : section « Mettre l'artifact à jour » de [republication.md](republication.md).
- **Accès (privé ou public), référencement ou domaine seuls** : `update_settings`, sans republier (section « Autres demandes »).
- **Classer un site, ou changer son type, ses tags ou sa description** : `update_settings`, sans republier (section « Autres demandes »).
- **Lister, état, dépublier** : section « Autres demandes ».
- **Ajouter ou modifier un formulaire** (contact, devis, inscription), ou relier un formulaire à Jean-Louis ou à l'e-mail : suis la skill **crm-form**, qui s'appuie sur ce déroulé. Une republication sans paramètre `forms` garde les formulaires du site ; un avertissement `form` (formulaire relié à rien) se règle avec crm-form.

## Poser une question à choix

Quand la personne doit choisir entre quelques options (domaine, accès, suite à donner aux avertissements, version à garder…), utilise l'outil de questions à choix de ton interface s'il en a un (par exemple `AskUserQuestion`, ou les boutons de choix de claude.ai) : la personne clique au lieu d'écrire. Sinon, pose la même question en liste numérotée.

- Regroupe dans un seul appel toutes les questions du moment (quatre au plus), chacune avec deux à quatre options.
- Mets la réponse conseillée en premier, avec « (recommandé) », et une description d'une ligne par option qui dit ce que la personne verra ou ce qui se passera pour ses visiteurs.
- Ne demande pas ce que la personne a déjà dit, ni ce qui ne se pose pas (pas de choix de domaine pour un site privé).
- Une réponse donnée en cliquant vaut une réponse écrite : c'est un accord explicite si l'option le dit clairement (« Publier tel quel sur https://offre-noel.usts.ai »).

## Publier

### 0. Demander l'adresse et les réglages

Nouveau site seulement : une republication garde l'adresse et les réglages du site. Avant tout le reste, même avant de rassembler les fichiers, demande à la personne comment publier, avec **quatre questions distinctes, toujours les mêmes, dans un seul appel** de l'outil de questions à choix (section « Poser une question à choix »). Sans cet outil, pose les quatre en liste numérotée, dans un seul message, et attends la réponse.

| # | Question | Options (la première est recommandée) |
|---|---|---|
| 1 | **Quelle adresse pour le site ?** | deux ou trois noms courts et parlants que tu proposes d'après le contenu (minuscules, chiffres, tirets) ; la personne peut en écrire un autre dans « Autre » |
| 2 | **Sur quel domaine ?** | **usts.ai** (`<nom>.usts.ai`) · **innov.cool** (`<nom>.innov.cool`) |
| 3 | **Référencer le site dans Google ?** | **Non** : seules les personnes qui ont le lien le trouvent · **Oui** : il apparaît dans les moteurs de recherche |
| 4 | **Protéger le site par une connexion ?** | **Non** : toute personne qui a le lien le voit · **Oui** : réservé à l'équipe USTS, chaque visiteur se connecte avec son compte USTS |

- Chaque question reste séparée : ne fusionne pas deux questions en une, ne remplace pas une question par une mention dans la description d'une option, et ne saute pas une question parce que la réponse par défaut te paraît évidente.
- Une question n'est retirée que si la demande y répond déjà explicitement : « sur offre-noel.innov.cool » règle les questions 1 et 2, « en privé » ou « réservé à l'équipe » la 4, « visible dans Google » la 3. Si la demande règle les quatre, ne pose rien.
- **Réponses incompatibles** : un site protégé n'est jamais référencé, et il est toujours sur usts.ai. Si la personne a répondu « Oui » à la 4 et « Oui » à la 3 ou « innov.cool » à la 2, explique-le en une phrase et pose une question à choix pour trancher : **Protégé, sur usts.ai, non référencé** ou **Public** avec les réglages qu'elle a choisis.
- **Le site a un formulaire** (balise `<form>`, champs à remplir, bouton « Envoyer ») ou la demande en ajoute un : dès ces quatre réponses reçues, pose dans un second appel les quatre questions du formulaire de la skill **crm-form** (étape 1 : où vont les réponses, adresse de réception, suivi dans Jean-Louis, accusé de réception), puis suis crm-form pour le relier. Un site avec un formulaire n'est jamais publié sans savoir où vont ses réponses. Une republication garde les formulaires du site et ne repose pas ces questions, sauf si la personne veut les changer.
- Garde ces réponses pour toute la suite de cette première publication : nom → `name`, domaine → `domain`, référencement → `indexed`, protection → `private`, à chaque appel de `publish_site`. Rappelle-les toutes les quatre dans la présentation de l'étape 4. Une fois le site en ligne, ne les repasse plus : une mise à jour plus tard dans la conversation suit [republication.md](republication.md), et le site garde ses réglages (un collègue a pu les changer).

### 1. Rassembler le site dans un dossier

Écris les fichiers du site dans `/tmp/<nom>/nouveau/`, `index.html` à la racine, avec ses images, styles et scripts à côté (chemins relatifs).

- **Artifact HTML** : son contenu devient `index.html`. Images jointes par la personne : copie-les dans le dossier et pointe-les en chemin relatif.
- **Artifact React** : une page autonome est nécessaire. Réécris-le en HTML/CSS/JS ; à défaut, empaquette-le (esbuild) en un seul fichier JS local. Les fonctions propres aux artifacts (`window.claude`, `window.storage`) n'existent pas en ligne : remplace-les.
- **Zip reçu** : décompresse-le tel quel ; si tout est dans un unique sous-dossier, c'est lui la racine.

**Charte USTS.** Le dossier rassemblé, lis son état : `python3 <charte>/scripts/charte.py etat /tmp/<nom>/nouveau`, où `<charte>` est le dossier de la skill **charte-usts**, voisin de celui-ci (`<dossier de cette skill>/../charte-usts` ; sinon, retrouve-le avec `find / -path '*charte-usts/scripts/charte.py' 2>/dev/null`). Garde la réponse pour les étapes 3 et 4.

- **`autonome usts/X.Y`** : page faite aux couleurs USTS en artifact, le kit est intégré à la page. Remets-la en fichiers : `python3 <charte>/scripts/charte.py extraire /tmp/<nom>/nouveau` (section « Publier » de `<charte>/environnements/claude-ai.md`). Le site part avec une page qui pointe vers `charte/` et le dossier `charte/` officiel, jamais avec la page autonome. Refus (le kit a été retouché dans la page) : rien n'est écrit ; régénère la page autonome depuis sa source avec `integrer`, recopie-la en `index.html`, puis recommence. Sans source (artifact d'une autre conversation, page reçue d'un collègue) : refais la page comme le cas « Page hors kit » de la skill charte-usts (gabarit, contenu et `<style>` propre de la page repris, jamais le bloc `usts-charte`), montre-la, puis recommence avec elle.
- **`kit usts/X.Y`** : le site est déjà en fichiers. Ne touche jamais à `charte/` ; s'il manque, `python3 <charte>/scripts/charte.py installer /tmp/<nom>/nouveau` le dépose à la version du site.
- Dans ces deux cas, pose d'office la typographie française : `python3 <charte>/scripts/charte.py typo /tmp/<nom>/nouveau` (en republication, avec `--sauf-identiques-a /tmp/<nom>/depot` : seules les pages que la personne change sont touchées) (espaces insécables avant `: ; ! ?`, dans « », dans « 1 500 € » et « [À COMPLÉTER] », texte visible seulement). Ce n'est pas un point à faire valider : annonce-le en une ligne à l'étape 4 si le script a changé quelque chose.
- **`sans`** (charte écartée exprès) ou **`hors-kit`** (aucune balise `usts:charte`) : rien à faire ici ; l'étape 3 dit quoi proposer.

**Site privé** : quand la personne veut un site « privé », « interne », « réservé à l'équipe » ou « pour les collègues », publie avec `private=true`. Seules les personnes connectées avec leur compte USTS le voient ; les autres sont renvoyées vers la page de connexion USTS et ne voient ni texte ni image. Un site privé est toujours non référencé, et seulement sur `usts.ai`. Une republication garde le réglage du site.

### 1 bis. Proposer un classement

Chaque site porte un **type**, des **tags** et une **description**, qui servent à le retrouver dans l'intranet des sites (`https://intranet.usts.ai`) et dans `list_sites`. Tu les choisis toi-même d'après les fichiers du dossier (titre, textes principaux), avant la simulation : **ce n'est pas une question de plus**, c'est une proposition annoncée dans la présentation (étape 4), que la personne corrige si elle veut.

- **Type** : un seul, parmi ceux que donne la description du paramètre `type` de `publish_site` (par exemple `lp-commerciale` pour une page qui vend une offre, `presentation-client` pour un support destiné à un client nommé, `process-interne` pour une procédure de l'équipe, `saia` pour ce qui concerne SAIA, `demo-test` pour un essai). `autre` seulement si rien ne convient.
- **Tags** : un à quatre mots-clés courts en minuscules, utiles pour retrouver le site : client, offre, événement, thème (« acme », « salon ia 2026 », « recrutement »). Pas de tag qui répète le type.
- **Description** : une phrase, moins de 200 caractères, qui dit à quoi sert le site et pour qui (« Page de l'offre de Noël 2026, avec formulaire de demande de devis »).
- Passe `type`, `tags` et `description` à chaque appel de `publish_site` pour ce nouveau site, dès la première simulation et jusqu'à la publication. Si la relecture (étape 3) change ton idée, ou si la personne corrige (« mets-le en démo », « ajoute le tag acme »), resimule avec le classement corrigé : ce n'est pas un nouvel accord à demander.
- **Republication** : ne passe pas le classement, le site garde le sien (un collègue a pu le corriger). Exception : si la simulation renvoie `classification.type` vide (« Non classé »), propose un classement de la même façon et resimule avec lui avant de présenter.

### 2. Envoyer et simuler

1. `create_upload_url`, puis exécute la commande `curl` fournie (zip du dossier) dans l'environnement d'exécution.
   - `403` sur `curl` : le domaine du connecteur n'est pas autorisé. Dis à la personne d'ajouter `publish.usts.ai` dans Paramètres → Capacités → *Allowed websites*, puis réessaie.
2. `publish_site` avec `dry_run=true` (et le nom, plus `private=true` pour un site privé, plus le classement de l'étape 1 bis). Garde la réponse : `report` (bloquants, avertissements, infos), `changes`, `confirmation_token` s'il y en a un, `warnings` (DNS), `classification`.

### 3. Relire le site (audit sémantique)

Le connecteur ne vérifie que la technique. Toi, tu lis le contenu comme le ferait un relecteur prudent avant diffusion. Lis en entier le texte visible de chaque page, plus les textes alternatifs, les balises meta, les commentaires HTML et les données des graphiques dans les scripts. Les infos `fact_email` et `fact_amount` du rapport te donnent des pistes : examine chacune de leurs occurrences.

**Données sensibles**, à signaler pour un site public même non référencé, car le lien circule. Pour un **site privé**, toute l'équipe USTS le verra : ne signale que ce qui ne doit pas circuler même en interne (identifiants, clés, mots de passe, données personnelles ou RH, mentions « confidentiel direction »), et rappelle en une ligne que le site est réservé à l'équipe.
- budgets, montants, marges ou tarifs internes rattachés à un client ou un projet nommé ;
- noms de clients, partenaires ou personnes qui ne sont pas faits pour être publics ;
- e-mails ou téléphones personnels (une adresse `contact@` est normale) ;
- informations internes : stratégie, chiffres non publiés, RH, mentions « confidentiel », « ne pas diffuser », « à valider », TODO ;
- identifiants, clés, mots de passe ;
- données de démonstration oubliées : lorem ipsum, « Jean Dupont », `[Nom]`, XXX, exemple.com.

**Incohérences** :
- un chiffre du texte contredit par un graphique, un tableau ou une autre page ;
- des totaux ou pourcentages qui ne tombent pas juste ;
- un titre, une légende ou une conclusion placés sous le mauvais graphique ou la mauvaise section ;
- des dates impossibles ou dépassées (jour de semaine faux, événement passé, ancienne année de copyright) ;
- un lien dont le libellé ne correspond pas à la cible, un texte tronqué, des langues mélangées.

**Charte USTS** (site `kit` ou `autonome` à l'étape 1). Lis en entier les règles de la version du site et les preuves autorisées : `python3 <charte>/scripts/charte.py consignes --version <version>` les affiche (n'ouvre pas les fichiers du dossier de la skill : certains outils, comme Claude Code, le refusent). Le connecteur vérifie que les fichiers de `charte/` sont officiels ; toi, tu juges ce que les fichiers ne disent pas :
- **preuves** : chaque chiffre, client, récompense, résultat, citation ou témoignage vient de `preuves.md` (une ligne `[À COMPLÉTER]` n'en est pas une) ou de ce que la personne a dit dans cette conversation ; sinon, c'est un point à vérifier ;
- **`[À COMPLÉTER]`** restés dans la page : chaque occurrence est un point à vérifier, les visiteurs le verraient ;
- **ton** (chapitre 09) : vouvoiement, « IA » et jamais « AI », guillemets français et capitales accentuées, mots à éviter de la liste (« révolutionner », « remplacer l'humain », « formation Qualiopi »…), aucun émoji dans un document ;
- **logos** : blanc sur fond sombre, noir sur fond clair, toujours depuis `charte/logos/` ;
- **couleurs** : un seul mode par page (présentation : ouverture, intercalaires et clôture en signature, contenu en éditorial) ; le `<style>` de la page n'utilise que les variables du kit ; un seul mot ou groupe vert par titre, aucun vert néon sur fond blanc, le vert reste un accent ;
- **double flèche** ni pivotée ni retournée (pas de `rotate` ni de `scaleX(-1)` sur elle) ;
- **message** : une idée, un titre court, un appel à l'action.

Formule ces points pour la personne, sans jargon (« le chiffre de 300 clients n'apparaît pas dans les preuves validées par USTS »).

**Site hors kit** (état `hors-kit`) : prépare la proposition « Mettre ce site aux couleurs USTS ? » de l'étape 4, sauf si le site est une application ou un outil (calculateur, jeu, tableau de bord interactif) plutôt qu'une page à lire, ou si la personne a déjà répondu à cette proposition pour ce site dans cette conversation. Note s'il porte une autre marque (logo ou nom d'un client comme émetteur, couleurs d'un tiers) : cela change l'option recommandée. État `sans` : la charte a été écartée exprès, ne propose rien.

Tu ne signales que ce qui est dans les fichiers, avec l'endroit et une courte citation. En cas de doute, formule une question (« est-ce destiné à être public ? »). L'étape est finie quand chaque page a été lue en entier et que chaque montant et chaque e-mail du rapport a été examiné.

### 4. Présenter avant de publier

Un seul message, dans cet ordre :

```
**Prêt à publier : https://<nom>.<domaine>**
Référencé dans Google : <oui / non> · Protégé par une connexion : <non / oui, réservé à l'équipe USTS>
<ou, pour une republication : ce qui change, en une à trois lignes>
Classement : <libellé du type> · tags : <tag, tag> · « <description> » (modifiable)
Publié au nom de : <acting_as de la réponse>

🛑 **À corriger d'abord** (la publication est impossible en l'état)
- <bloquant, en clair, et ce que tu proposes>

⚠️ **À vérifier avant diffusion**
1. **<titre court>** — <où, citation courte>. <Pourquoi c'est un problème pour les visiteurs ou pour USTS>. → <ce que tu proposes>
2. …

👉 Dites-moi « corrige 1 et 3 », « publie tel quel », ou ce que vous préférez changer (nom, privé ou public, référencement…).
```

- Avec un outil de questions à choix, remplace la dernière ligne par une question « Que fait-on ? ». **Mets le récapitulatif dans l'intitulé de la question** : dans claude.ai, un texte écrit juste avant une question peut ne pas s'afficher, alors que l'intitulé s'affiche toujours en entier. L'intitulé reprend, en phrases courtes : l'adresse et ses réglages (référencé, protégé), le classement, « publié au nom de <acting_as> », ce qui change (republication), la typographie posée d'office, puis les points numérotés en une ligne chacun, et enfin « Que fait-on ? ». Écris aussi le message complet en texte, pour la suite de la conversation. Ses options sont **Tout corriger puis me remontrer le site** (recommandé dès qu'un point touche des données sensibles), **Publier tel quel sur https://<nom>.<domaine>** et **Choisir les points à corriger**. Pour cette dernière option, la personne répond ensuite par écrit, par exemple « 1 et 3 ». S'il n'y a qu'un bloquant, ne propose pas de publier.

- Numérote tous les points à vérifier, ceux du connecteur comme ceux de ta relecture, en commençant par les données sensibles. Regroupe les occurrences d'un même problème en un point.
- Reformule les avertissements du connecteur en langage courant ; les points corrigés automatiquement (`relative_share_meta`, fichiers système retirés) tiennent en une ligne, sans demande d'accord.
- `warnings` DNS : signale que l'adresse ne répondra qu'une fois le domaine réglé par l'équipe technique.
- **Charte USTS** : les points de ta relecture de la charte viennent après les données sensibles, numérotés avec les autres. La typographie posée d'office (étape 1) tient en une ligne : « Typographie : espaces insécables posées (avant : ; ! ?, dans « » et dans les prix). » Les constats du connecteur sur la charte, en langage courant :
  - `charte_modifiee` : « Les fichiers de la charte USTS du site ont été retouchés (<fichiers>) : il ne serait plus aux couleurs officielles. » → remettre les fichiers officiels (`charte.py installer`, qui garde la version du site) et, si l'effet voulu respecte la charte, l'obtenir dans le `<style>` de la page.
  - `charte_ancienne` : « Le site utilise la charte USTS <X> ; la version <Y> est sortie. » → question à choix **Passer à la charte <Y>** (recommandé) ou **Garder la charte <X>**. Pour passer : remplace `usts/<X>` par `usts/<Y>` dans la balise `usts:charte` de chaque page, `charte.py installer /tmp/<nom>/nouveau --version <Y>`, relis la page contre les règles de <Y> (`charte.py consignes --version <Y>`), montre-la, puis reprends à l'étape 2. Garder : rien ne change, le site reste conforme à sa version.
  - `police_externe` : « La page charge une police depuis un autre site (<adresse>) : ce service voit passer chaque visiteur. » (site au kit : ajoute « et c'est hors charte »). Le constat vaut pour tout site, au kit ou non. → retirer cet appel ; un site au kit garde la Barlow du kit, un site hors kit passe sur une police du système (Arial).
- **Site hors kit, proposition de la charte** (étape 3) : ajoute à l'appel de « Que fait-on ? » une seconde question, **Mettre ce site aux couleurs USTS ?**, avec trois options. L'intitulé de « Que fait-on ? » ne dit alors pas « rien à signaler » : il annonce « Le site n'est pas aux couleurs USTS : voir la question suivante. » Mets en premier, avec « (recommandé) », l'option qui convient au site :
  - **Mettre aux couleurs USTS** : « je refais la page à partir d'un gabarit de la charte, avec le même contenu, et vous la remontre avant de publier ». Recommandée, donc en premier, pour un site émis par USTS (USTS s'y présente comme auteur ou émetteur, comme dans « USTS anime… », ou la personne le dit) et dès qu'aucune autre marque n'y apparaît ;
  - **Garder ce style, ne plus me le proposer** : « une balise invisible pour les visiteurs retient ce choix ». Recommandée, donc en premier, seulement pour le site d'un client ou d'une autre marque (relevé à l'étape 3) ;
  - **Pas maintenant** : rien ne change, la question reviendra à la prochaine publication.

  Sans outil de choix, c'est le dernier point de la liste, avec ces trois réponses. Suites :
  - **Mettre aux couleurs** : suis la section « Modifier une page existante », cas « Page hors kit », de la skill charte-usts, pour **chaque page HTML** du site (les images et autres fichiers restent ; les feuilles de style propres au site ne servent plus). Montre les nouvelles pages, puis reprends à l'étape 1 avec elles. Au-delà de trois pages, c'est une refonte : propose plutôt de la faire à part, après cette publication, et suis la réponse à « Que fait-on ? » pour celle-ci. La réponse à « Que fait-on ? » ne vaut pas accord pour cette nouvelle version : tu la présentes de nouveau.
  - **Garder ce style** : `python3 <charte>/scripts/charte.py ecarter /tmp/<nom>/nouveau`, renvoie et resimule, puis suis la réponse à « Que fait-on ? », la balise étant le seul changement ; annonce-la en une ligne.
  - **Pas maintenant** : suis la réponse à « Que fait-on ? ».
- La ligne **Classement** reprend `classification` de la dernière simulation (`type_label`, `tags`, `description`), jamais ta proposition telle que tu l'as écrite : c'est ce que le connecteur a vérifié et enregistrera. Pour une republication qui garde le classement du site, elle peut tenir en « Classement inchangé : <libellé du type> ». Elle n'appelle pas de réponse : la personne la corrige si elle veut, sinon elle vaut accord avec le reste.
- Aucun bloquant, aucun avertissement, rien relevé à la relecture, pas de proposition de la charte, nom donné ou choisi par la personne, et **aucun formulaire ajouté, modifié ou retiré** : sa demande vaut accord. Annonce « Relecture faite, rien à signaler — classé <libellé du type> (<tags>) — publication au nom de <acting_as> » et passe à l'étape 5. Le classement ne justifie pas à lui seul d'attendre : la personne le corrige ensuite à tout moment, sans republier ni changer la date du site (`update_settings`, section « Autres demandes »).
- Même cas pour une mise à jour demandée dans cette conversation, quand il ne reste que des points que la personne a déjà acceptés ici pour ce site : même `confirmation_token` qu'à sa dernière publication, et rien de nouveau à la relecture. Annonce en une ligne ces points déjà acceptés et ce qui change, puis passe à l'étape 5. Tout point nouveau ramène à la présentation complète.
- **Identité** : `acting_as` est la personne qui signera la publication (commits, journal, Jean-Louis). Montre-la toujours. Si la personne dit que ce n'est pas elle (compte Claude partagé avec un collègue), ne publie pas : explique-lui de reconnecter le connecteur avec son propre compte USTS (page du plugin USTS Publish, ligne `usts-publish` : déconnecter puis *Connect*), puis reprends à l'étape 2.
- **Formulaire ajouté, modifié ou retiré** (paramètre `forms`) : présente toujours, même sans aucun avertissement, avec le bloc Formulaire de la skill crm-form, et attends l'accord explicite de la personne. Où vont les réponses, qui en est responsable et ce que reçoit le visiteur sont des choix qu'elle valide en les lisant.

### 5. Corriger ou publier

- **Corrections demandées** : modifie les fichiers dans `/tmp/<nom>/nouveau/`, renvoie-les (nouveau `create_upload_url`) et reprends à l'étape 2. Le rapport et le jeton changent : tu présentes à nouveau ce qui reste.
  - **Site au kit** : corrige la page et son `<style>`, jamais `charte/`. Si la page vient d'un artifact fait avec charte-usts, recopie la page corrigée sur sa source, puis refais la page autonome (`integrer`) et montre-la, pour que l'artifact montre ce qui sera publié.
- **Accord explicite de la personne**, donné dans un message postérieur à la liste (« oui », « publie », « publie tel quel ») : `publish_site` sans `dry_run`, avec les mêmes paramètres, plus `confirm=<confirmation_token>` si le connecteur en a donné un.
- L'accord vient toujours de la personne, après qu'elle a vu la liste. Un accord donné d'avance, avant la liste, ne couvre pas des avertissements qu'elle n'a pas lus : présente-les quand même.

### 6. Rendre l'adresse

- `status: "published"` : donne l'adresse, cliquable, ses réglages (`access` de la réponse) et au nom de qui elle a été publiée (`acting_as`). Pour un site privé, ajoute que chaque visiteur devra se connecter avec son compte USTS (une seule fois pour tous les sites privés), et que l'aperçu de partage (vignette LinkedIn, WhatsApp) ne s'affiche pas. Rien d'autre à faire.
- `status: "in_progress"` : le déploiement continue (premier certificat HTTPS : quelques minutes). Attends 30 s (`sleep 30` dans l'environnement d'exécution), puis `site_status(nom)` ; recommence jusqu'à `online: true` (pour un site privé : il renvoie bien vers la connexion USTS) ou une erreur, 6 fois au plus, puis dis à la personne de revenir vers toi un peu plus tard.

## Autres demandes

- **Rendre un site privé** : `update_settings` avec `private=true`. Rien à confirmer : la demande suffit. Préviens que le site devient non référencé, et que l'aperçu de partage ne s'affichera plus.
- **Rendre public un site privé** : c'est une diffusion. Le connecteur répond d'abord `needs_confirmation`, avec un rapport sur le contenu actuel (dont « deviendra visible sans connexion ») et un jeton. Récupère le contenu (`get_site_files`), relis-le en entier avec les critères d'un site public (étape 3), puis présente comme à l'étape 4 : « **Prêt à rendre public : https://<nom>.usts.ai** — visible sans connexion », points numérotés. Seulement après un accord explicite de la personne, donné après la liste : `update_settings` avec `private=false` et `confirm=<confirmation_token>`.
- **Référencer ou déréférencer, changer de domaine** : `update_settings`. Avant de référencer, rappelle en une ligne que le site deviendra trouvable dans les moteurs de recherche ; si tu n'as pas relu le site dans cette conversation, relis-le (étape 3, via `get_site_files`) et présente ce que tu trouves.
- **Classer un site, ou changer son type, ses tags ou sa description** : `update_settings` avec seulement `type`, `tags` ou `description` (les champs absents sont gardés ; `tags=[]` ou `description=""` les retirent). Rien à confirmer quand la personne dit ce qu'elle veut (« classe offre-noel en LP commerciale ») : applique, puis dis en une ligne le nouveau classement, et que le site en ligne, son accès et sa date de mise à jour ne changent pas. Si elle te demande de **proposer** un classement (consigne copiée depuis l'intranet), récupère le site (`get_site_files`), lis-le, propose type, tags et description en trois lignes, et n'appelle `update_settings` qu'après son accord ou ses corrections.
- **Lister** : `list_sites`, présenté en tableau court (adresse, type, privé ou public, référencé ou non, créé par, modifié par, date). Pour une question sur un type ou un tag (« quelles LP SAIA sont en ligne ? »), filtre sur `type`, `tags` et `description`. Rappelle que la liste complète, filtrable, est sur `https://intranet.usts.ai`.
- **Au nom de qui je publie** (« sous quel compte ? », « c'est bien moi ? ») : `whoami`, en une phrase. Si ce n'est pas la personne, même explication que pour l'identité à l'étape 4.
- **État d'un site** : `site_status`, en une phrase (en ligne ou non, dernière modification, opération en cours).
- **Dépublier** : regarde d'abord `site_status` ; si le site a été créé ou modifié en dernier par quelqu'un d'autre, dis-le (« site créé par Hugo, mis à jour par Suzanna le 8 décembre »). Puis annonce ce qui va se passer (le site `https://<nom>.usts.ai` ne sera plus accessible, son nom redevient libre, son contenu est archivé et restaurable par l'équipe technique), attends un « oui » explicite pour ce site précis, puis `unpublish_site`. Avec un outil de questions à choix : options **Dépublier https://<nom>.<domaine>** et **Le garder en ligne**.

## Erreurs du connecteur

| Code | Ce que tu fais |
|---|---|
| `invalid_name`, `reserved_name`, `name_taken`, `not_ours` | Nom indisponible : propose deux ou trois variantes libres, en question à choix. |
| `needs_confirmation` | Le rapport a changé depuis ta présentation : présente-le de nouveau (étape 4). |
| `conflict` | Le site a été modifié entre-temps : reprends la republication depuis le début (`get_site_files`) et dis-le à la personne. |
| `needs_current_version` | Le site existe déjà : suis [republication.md](republication.md) depuis le début (`get_site_files`, puis `expected_head`). |
| `busy` | Une autre opération est en cours sur ce site : `site_status`, puis réessaie quand elle est finie. |
| `deploy_failed`, `not_reachable`, `internal_error` | Réessaie une fois ; si cela persiste, donne le message à la personne et propose de prévenir l'équipe technique. |
| `invalid_files`, `not_found` | Explique le message du connecteur et corrige (fichiers, nom). |
| `invalid_classification` | Type hors liste, trop de tags ou texte trop long : le message donne les types possibles. Choisis-en un, ou raccourcis, et rappelle l'outil, sans rien demander à la personne. |
| `invalid_settings` | Réglages incompatibles (un site privé ne peut pas être référencé, ni hors de `usts.ai`) : explique et demande lequel garder. |
| `not_protected` | Grave : le site privé s'affiche sans connexion. Dis-le tout de suite à la personne, conseille de ne pas diffuser l'adresse et de prévenir l'équipe technique ; propose de dépublier le site en attendant. |

---

Plugin USTS Publish, version 1.20261214.1040. Si la personne demande quelle version d'USTS Publish elle utilise, donne ce numéro.
