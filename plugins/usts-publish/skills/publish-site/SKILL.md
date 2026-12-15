---
name: publish-site
description: Publier un site statique (artifact Claude, page HTML, zip reçu) sur un sous-domaine de usts.ai avec le connecteur USTS Publish, en relisant le contenu et en présentant les avertissements avant chaque mise en ligne. À utiliser pour publier ou mettre en ligne, republier ou mettre à jour un site existant, publier un site privé réservé à l'équipe USTS, rendre un site privé ou public, changer son référencement, lister les sites, ou dépublier.
---

Plugin USTS Publish, version 1.20261215.1323. Si la personne demande quelle version d'USTS Publish elle utilise, donne ce numéro.

# Publier un site avec USTS Publish

Le connecteur **USTS Publish** fait les actions (outils `create_upload_url`, `publish_site`, `get_site_files`, `site_status`, `list_sites`, `update_settings`, `unpublish_site`, `whoami`). Cette skill porte le déroulé : la personne dit une phrase (« publie ça sur offre-noel »), et toi tu prépares, relis, présentes les avertissements, obtiens son accord, publies et rends l'adresse.

La personne n'est pas technicienne. Parle-lui en français simple, de son site et de ses visiteurs. Garde pour toi les mots de la mécanique (upload_id, dry run, jeton, commit, GitLab, Coolify, head) et les codes des constats.

## Chemins

- `<publish-site>`, le dossier de cette skill : `${CLAUDE_SKILL_DIR}`.
- `<charte>`, le dossier de la skill **charte-usts** : `${CLAUDE_PLUGIN_ROOT}/skills/charte-usts`.

Claude Code remplace ces variables par les vrais chemins. S'il reste `${` dans les lignes ci-dessus (claude.ai), `<publish-site>` est le dossier d'où tu as lu ce SKILL.md, et `<charte>` est `<publish-site>/../charte-usts`. En dernier recours seulement, cherche le script : `find /mnt /tmp "$HOME" -path '*/charte-usts/scripts/charte.py' 2>/dev/null | head -1`. Ne cherche jamais dans tout le disque (`find /`) : c'est très lent.

## Règles permanentes

Elles valent à chaque instant de la conversation, quelle que soit l'étape :

- **Accord après lecture.** Tu ne publies (`publish_site` sans `dry_run`) qu'après un accord explicite de la personne, donné dans un message postérieur à ta présentation (étape 4). Un accord donné d'avance ne couvre pas des avertissements qu'elle n'a pas lus. Seule exception : le cas « rien à signaler » de l'étape 4. Tu ne confirmes jamais à sa place.
- **Au nom de qui.** Montre toujours `acting_as` avant de publier. Si la personne dit que ce n'est pas elle, ne publie pas (étape 4, « Identité »).
- **Site existant.** Une republication repart toujours de la version enregistrée du site ([republication.md](republication.md)), jamais de ta copie.
- **Formulaire.** Un site avec un formulaire n'est jamais publié sans savoir où vont ses réponses ; un formulaire ajouté, modifié ou retiré est toujours présenté pour accord (skill **crm-form**).
- **Diffusion et retrait.** Rendre public un site privé, référencer un site ou le dépublier demandent ce que dit [autres-demandes.md](autres-demandes.md) : lis-le avant d'agir.
- **Site privé.** « Privé » et « protégé par une connexion » (mot des questions posées à la personne) désignent la même chose : `private=true`, réservé à l'équipe USTS, connexion avec le compte USTS. Il est toujours non référencé, et seulement sur `usts.ai`.

## Choisir le déroulé

- **Le nom est déjà publié** (`site_status(nom)` répond sans erreur) : c'est une **republication**. Lis [republication.md](republication.md) et suis-le : il remplace l'étape 1 ci-dessous. Une republication repart toujours de la version enregistrée du site, qui peut contenir le travail d'un collègue (n'importe qui dans l'équipe peut reprendre un site) ou d'un développeur.
- **Nouveau site** : étapes 0 à 6. L'étape 0 (adresse, domaine, référencement, protection) passe toujours en premier.
- **Mettre sa copie (artifact) à jour avec la version en ligne, sans publier** (« mets mon artifact à jour », « récupère la dernière version du site ») : section « Mettre l'artifact à jour » de [republication.md](republication.md).
- **Accès (privé ou public), référencement, domaine ou classement (type, tags, description) seuls, lister, état d'un site, « au nom de qui je publie », dépublier** : lis [autres-demandes.md](autres-demandes.md) et suis-le. Rien n'est republié.
- **Ajouter ou modifier un formulaire** (contact, devis, inscription), ou relier un formulaire à Jean-Louis ou à l'e-mail : suis la skill **crm-form**, qui s'appuie sur ce déroulé. Une republication sans paramètre `forms` garde les formulaires du site ; un avertissement `form` (formulaire relié à rien) se règle avec crm-form.

## Poser une question à choix

Quand la personne doit choisir entre quelques options (domaine, accès, suite à donner aux avertissements, version à garder…), utilise l'outil de questions à choix de ton interface s'il en a un (par exemple `AskUserQuestion`, ou les boutons de choix de claude.ai) : la personne clique au lieu d'écrire. Sinon, pose la même question en liste numérotée.

- Regroupe dans un seul appel toutes les questions du moment (quatre au plus), chacune avec deux à quatre options.
- Mets la réponse conseillée en premier, avec « (recommandé) », et une description d'une ligne par option qui dit ce que la personne verra ou ce qui se passera pour ses visiteurs.
- Ne demande pas ce que la personne a déjà dit, ni ce qui ne se pose pas (pas de choix de domaine pour un site privé).
- **Ce que la personne doit lire avant de répondre va dans l'intitulé de la question** : dans claude.ai, un texte écrit juste avant une question peut ne pas s'afficher, alors que l'intitulé s'affiche toujours en entier.
- Une réponse donnée en cliquant vaut une réponse écrite : c'est un accord explicite si l'option le dit clairement (« Publier tel quel sur https://offre-noel.usts.ai »).

## Publier

### 0. Demander l'adresse et les réglages

Nouveau site seulement : une republication garde l'adresse et les réglages du site. Avant tout le reste, même avant de rassembler les fichiers, pose **quatre questions distinctes, toujours les mêmes, dans un seul appel** de l'outil de questions à choix. Sans cet outil, pose les quatre en liste numérotée, dans un seul message, et attends la réponse.

| # | Question | Options (la première est recommandée) |
|---|---|---|
| 1 | **Quelle adresse pour le site ?** | deux ou trois noms courts et parlants tirés du contenu (minuscules, chiffres, tirets) ; « Autre » pour en écrire un |
| 2 | **Sur quel domaine ?** | **usts.ai** (`<nom>.usts.ai`) · **innov.cool** (`<nom>.innov.cool`) |
| 3 | **Référencer le site dans Google ?** | **Non** : seules les personnes qui ont le lien le trouvent · **Oui** : il apparaît dans les moteurs de recherche |
| 4 | **Protéger le site par une connexion ?** | **Non** : toute personne qui a le lien le voit · **Oui** : réservé à l'équipe USTS, connexion avec le compte USTS |

- Ne fusionne pas deux questions, n'en remplace pas une par une mention dans une option, et n'en saute pas une parce que la réponse par défaut paraît évidente. Seule une réponse explicite dans la demande en retire une : « sur offre-noel.innov.cool » règle la 1 et la 2, « en privé » ou « réservé à l'équipe » la 4, « visible dans Google » la 3.
- **Réponses incompatibles** (protégé et référencé, ou protégé sur innov.cool) : rappelle la règle du site privé en une phrase et fais trancher par une question à choix : **Protégé, sur usts.ai, non référencé** ou **Public** avec les réglages choisis.
- **Le site a un formulaire** (balise `<form>`, champs à remplir, bouton « Envoyer ») ou la demande en ajoute un : dès ces réponses reçues, pose dans un second appel les quatre questions du formulaire de la skill **crm-form** (section « Comprendre la demande »), puis suis crm-form pour le relier. Une republication garde les formulaires du site et ne repose pas ces questions, sauf si la personne veut les changer.
- Passe ces réponses à chaque appel de `publish_site` de cette première publication (`name`, `domain`, `indexed`, `private`) et rappelle-les à l'étape 4. Une fois le site en ligne, ne les repasse plus : une mise à jour suit [republication.md](republication.md), et le site garde ses réglages (un collègue a pu les changer).

### 1. Rassembler le site dans un dossier

Écris les fichiers du site dans `/tmp/<nom>/nouveau/`, `index.html` à la racine, avec ses images, styles et scripts à côté (chemins relatifs).

- **Artifact HTML** : son contenu devient `index.html`. Images jointes par la personne : copie-les dans le dossier et pointe-les en chemin relatif.
- **Artifact React** : une page autonome est nécessaire. Réécris-le en HTML/CSS/JS ; à défaut, empaquette-le (esbuild) en un seul fichier JS local. Les fonctions propres aux artifacts (`window.claude`, `window.storage`) n'existent pas en ligne : remplace-les.
- **Zip reçu** : décompresse-le tel quel ; si tout est dans un unique sous-dossier, c'est lui la racine.

**Charte USTS.** Le dossier rassemblé, lis son état : `python3 <charte>/scripts/charte.py etat /tmp/<nom>/nouveau`, (`<charte>` : section « Chemins »). Garde la réponse pour les étapes 3 à 5.

- **`sans`** (charte écartée exprès) : rien à faire, à cette étape comme aux suivantes.
- **`autonome usts/X.Y`**, **`kit usts/X.Y`** ou **`hors-kit`** : lis [charte.md](charte.md) et suis sa section « Étape 1 ». Il dit aussi ce que la charte ajoute aux étapes 3, 4 et 5.

**Site privé** : quand la personne veut un site « privé », « interne », « réservé à l'équipe » ou « pour les collègues », publie avec `private=true`. Seules les personnes connectées avec leur compte USTS le voient ; les autres sont renvoyées vers la page de connexion USTS et ne voient ni texte ni image. Une republication garde le réglage du site.

### 1 bis. Proposer un classement

Chaque site porte un **type**, des **tags** et une **description**, qui servent à le retrouver. Tu les choisis toi-même d'après les fichiers du dossier, avant la simulation, en suivant [classement.md](classement.md) : **ce n'est pas une question de plus**, c'est une proposition annoncée dans la présentation (étape 4), que la personne corrige si elle veut. Passe `type`, `tags` et `description` à chaque appel de `publish_site` pour ce nouveau site. Une republication ne les passe pas : le site garde son classement, sauf s'il est « Non classé ».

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

**Charte USTS** (état autre que `sans`) : fais aussi la relecture de la section « Étape 3 » de [charte.md](charte.md) (règles et preuves pour un site au kit, proposition à préparer pour un site hors kit).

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

- **Avec un outil de questions à choix**, la dernière ligne devient une question « Que fait-on ? » dont l'intitulé porte le récapitulatif (section « Poser une question à choix »), en phrases courtes : l'adresse et ses réglages, le classement, « publié au nom de <acting_as> », ce qui change (republication), la typographie posée d'office, puis les points numérotés en une ligne chacun. Écris aussi le message complet en texte, pour la suite de la conversation. Options : **Tout corriger puis me remontrer le site** (recommandé dès qu'un point touche des données sensibles), **Publier tel quel sur https://<nom>.<domaine>** et **Choisir les points à corriger** (la personne répond ensuite par écrit, par exemple « 1 et 3 »). Avec un bloquant, ne propose pas de publier.
- Numérote tous les points à vérifier, ceux du connecteur comme ceux de ta relecture, données sensibles d'abord ; regroupe les occurrences d'un même problème en un point. Reformule les avertissements du connecteur en langage courant.
- Tiennent en une ligne, sans demande d'accord : les corrections automatiques (`relative_share_meta`, fichiers système retirés) et les `warnings` DNS (l'adresse ne répondra qu'une fois le domaine réglé par l'équipe technique).
- **Charte USTS** (état autre que `sans`) : suis la section « Étape 4 » de [charte.md](charte.md) (ligne de typographie, constats `charte_modifiee` et `charte_ancienne`, et pour un site hors kit la seconde question « Mettre ce site aux couleurs USTS ? »).
- `police_externe`, pour tout site, au kit ou non : « La page charge une police depuis un autre site (<adresse>) : ce service voit passer chaque visiteur. » (site au kit : « et c'est hors charte »). → retirer cet appel ; un site au kit garde la Barlow du kit, un autre passe sur une police du système (Arial).
- La ligne **Classement** reprend `classification` de la dernière simulation (`type_label`, `tags`, `description`), qui est ce que le connecteur enregistrera, et non ta proposition. Pour une republication qui garde le classement : « Classement inchangé : <libellé du type> ». Elle n'appelle pas de réponse : la personne la corrige si elle veut.
- **Rien à signaler** : aucun bloquant, aucun avertissement, rien relevé à la relecture, pas de proposition de la charte, nom donné ou choisi par la personne, et **aucun formulaire ajouté, modifié ou retiré**. Sa demande vaut alors accord : annonce « Relecture faite, rien à signaler — classé <libellé du type> (<tags>) — publication au nom de <acting_as> » et passe à l'étape 5. Le classement ne justifie pas d'attendre : il se corrige ensuite à tout moment, sans republier ([autres-demandes.md](autres-demandes.md)).
- Même cas pour une mise à jour demandée dans cette conversation, quand il ne reste que des points que la personne a déjà acceptés ici pour ce site (même `confirmation_token` qu'à sa dernière publication, rien de nouveau à la relecture) : annonce en une ligne ces points et ce qui change, puis passe à l'étape 5. Tout point nouveau ramène à la présentation complète.
- **Identité** : `acting_as` est la personne qui signera la publication (commits, journal, Jean-Louis). Si la personne dit que ce n'est pas elle (compte Claude partagé avec un collègue), ne publie pas : elle reconnecte le connecteur avec son propre compte USTS (page du plugin USTS Publish, ligne `usts-publish` : déconnecter puis *Connect*), puis reprends à l'étape 2.
- **Formulaire ajouté, modifié ou retiré** (paramètre `forms`) : présente toujours, même sans aucun avertissement, avec le bloc Formulaire de la skill crm-form, et attends l'accord explicite de la personne.

### 5. Corriger ou publier

- **Corrections demandées** : modifie les fichiers dans `/tmp/<nom>/nouveau/`, renvoie-les (nouveau `create_upload_url`) et reprends à l'étape 2. Le rapport et le jeton changent : tu présentes à nouveau ce qui reste.
  - **Site au kit** : section « Étape 5 » de [charte.md](charte.md).
- **Accord explicite de la personne**, donné dans un message postérieur à la liste (« oui », « publie », « publie tel quel ») : `publish_site` sans `dry_run`, avec les mêmes paramètres, plus `confirm=<confirmation_token>` si le connecteur en a donné un.

### 6. Rendre l'adresse

- `status: "published"` : donne l'adresse, cliquable, ses réglages (`access` de la réponse), au nom de qui elle a été publiée (`acting_as`) et, pour un nouveau site, son classement (type et tags), modifiable à tout moment. Pour un site privé, ajoute que chaque visiteur devra se connecter avec son compte USTS (une seule fois pour tous les sites privés), et que l'aperçu de partage (vignette LinkedIn, WhatsApp) ne s'affiche pas. Rien d'autre à faire.
- `status: "in_progress"` : le déploiement continue (premier certificat HTTPS : quelques minutes). Attends 30 s (`sleep 30` dans l'environnement d'exécution), puis `site_status(nom)` ; recommence jusqu'à `online: true` (pour un site privé : il renvoie bien vers la connexion USTS) ou une erreur, 6 fois au plus, puis dis à la personne de revenir vers toi un peu plus tard.

## Erreurs du connecteur

Un outil répond par un code d'erreur (`name_taken`, `needs_confirmation`, `conflict`, `needs_current_version`, `busy`, `deploy_failed`, `invalid_settings`…) : lis [erreurs.md](erreurs.md), qui dit quoi faire pour chacun. `not_protected` est grave (un site privé s'affiche sans connexion) : dis-le tout de suite à la personne.
