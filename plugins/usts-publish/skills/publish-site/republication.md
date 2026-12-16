# Republier un site existant

La version enregistrée du site fait foi, même si tu as publié le site plus tôt dans la conversation : un collègue a pu le republier depuis son Claude, ou un développeur le corriger dans le dépôt. Ta copie (l'artifact) peut être dépassée.

## 1. Récupérer la version enregistrée

`get_site_files(nom)`, puis exécute `how_to_fetch` : le site est dans `<travail>/<nom>/depot/`. Note `head`, à passer en `expected_head` à chaque appel de `publish_site`.

Dis à la personne, en une phrase, qui a touché au site depuis sa dernière publication :
- **`developer_changes` présent** : exécute aussi `how_to_fetch_base` (version de départ, dans `<travail>/<nom>/base/`). Chaque commit dit qui, quand et comment : `via: "usts-publish"`, un collègue l'a republié (« Suzanna a mis à jour le site le 8 décembre ») ; `via: "depot"`, un développeur l'a modifié (« Thomas a corrigé le prix le 2 décembre »). Ces modifications seront conservées.
- **Sinon** : `site_status(nom)`. Si `created_by` ou `updated_by` n'est pas la personne, dis-le (« site créé par Hugo, dernière mise à jour par Suzanna le 8 décembre »).

**Artifact de cette conversation dépassé** (`developer_changes` montre le travail d'autres personnes) : si la personne n'a pas encore dit quoi changer, pose une question à choix : **Mettre mon artifact à jour avec la version en ligne** (recommandé, section « Mettre l'artifact à jour ») ou **Garder mon artifact tel quel** (ses retouches seront fusionnées à l'étape 2). Si elle a déjà donné sa demande, applique-la sur `depot/` et mets l'artifact à jour après la publication.

## 2. Construire la nouvelle version dans `<travail>/<nom>/nouveau/`

- **Une demande de modification** (« change la date ») : copie `depot/` dans `nouveau/` et fais les changements dans `nouveau/`.
- **Une version modifiée** (artifact retouché, zip), sans `developer_changes` : elle devient `nouveau/`. Un artifact n'est qu'une page : `index.html` remplacé, les autres fichiers de `depot/` gardés (section « Mettre l'artifact à jour »).
- **Une version modifiée, et des `developer_changes`** : écris-la dans `<travail>/<nom>/version/`, puis fusionne :

  ```
  python3 <publish-site>/scripts/fusion.py <travail>/<nom>/base <travail>/<nom>/depot <travail>/<nom>/version <travail>/<nom>/nouveau
  ```

  Le script garde les changements des deux côtés et dit ce qu'il a fait. Code de sortie 2 : des **conflits** (passages modifiés des deux côtés), marqués dans `nouveau/` entre `<<<<<<<` et `>>>>>>>`. Pour chacun, question à choix (quatre au plus par appel) : **Ma version** / **Celle de <auteur dans `developer_changes`>**, chacune citée en une ligne. Retire ensuite tous les marqueurs : `grep -rn '^<<<<<<<\|^>>>>>>>' <travail>/<nom>/nouveau` ne doit plus rien trouver.
- **Garder sa version telle quelle**, en effaçant le travail des autres (« publie ma version, tant pis pour Suzanna ») : écris-la dans `nouveau/` sans fusion, et dis en une phrase ce qui sera perdu (qui, quand, quels fichiers). Leur version reste restaurable par l'équipe technique.
- **Une refonte complète** (un autre site sous le même nom) : demande d'abord si la personne veut remplacer l'ancien site, en citant le travail des autres qui serait perdu.

**Page aux couleurs USTS venue d'un artifact** (elle contient `<style id="usts-charte"`) : avant toute fusion ou comparaison, remets-la en fichiers dans son dossier (`version/`, ou `nouveau/` sans fusion) : `python3 <charte>/scripts/charte.py extraire <dossier>`. Sinon tout le kit passerait pour une modification.

## 3. Charte USTS et résumé des changements

Toujours, avant le `diff` et avant tout envoi, même pour une petite retouche : `python3 <charte>/scripts/charte.py etat <travail>/<nom>/nouveau`. Selon la réponse :
- **`kit usts/X.Y`** (ou `autonome`, après `extraire`) : pose la typographie sur les seules pages changées, jamais sur le travail des autres :
  `python3 <charte>/scripts/charte.py typo <travail>/<nom>/nouveau --sauf-identiques-a <travail>/<nom>/depot`.
  Ne touche jamais à `charte/` : il doit rester identique à celui de `depot/`, sauf passage demandé à une nouvelle version de la charte.
- **`hors-kit`** ou **`sans`** : rien à faire ici (l'étape 4 dit quoi proposer).

`diff -ru <travail>/<nom>/depot <travail>/<nom>/nouveau` : décris les différences en langage courant, fichier par fichier. C'est le « ce qui change » de la présentation. Chaque différence doit venir d'une demande de la personne ; une autre est une erreur à corriger avant d'aller plus loin. Seules exceptions, annoncées en une ligne chacune : les espaces insécables posées par `typo`, et la balise posée par `charte.py ecarter` si la personne choisit plus tard « Garder ce style ».

## 4. Simuler, relire, présenter, publier

Reprends les étapes 2 à 6 de SKILL.md avec `nouveau/` et `expected_head=<head>`.

Ne passe que ce que la personne demande dans ce message-ci. Le site garde sinon ses réglages (`domain`, `indexed`, `private`), son classement (`type`, `tags`, `description`, sauf s'il est « Non classé ») et ses formulaires (`forms` ; pour en changer un, pars des définitions actuelles de `site_status`).

- Les `changes` de la simulation doivent correspondre à ton résumé.
- **`developer_overwrite`** (la nouvelle version retire le travail d'un collègue ou d'un développeur) :
  - `nouveau/` vient d'une copie (artifact, zip, version de la personne) : copie dépassée. Refais l'étape 2 pour ces fichiers (fusion), sans demander de confirmation ;
  - `nouveau/` vient de `depot/` (demande de modification) : la demande touche un passage que l'autre avait changé. Présente-le pour accord : ce qu'il avait mis, ce qui le remplace, qui l'avait fait ;
  - la personne a demandé de garder sa version : présente-le pour accord, en nommant qui perd son travail.
- **`settings_change`** : si la personne n'a pas demandé ce changement dans ce message, retire le paramètre et resimule ; sinon présente-le et attends son accord.
- **`forms_overwrite`** : repars des définitions actuelles (`site_status`) et resimule ; ne le présente pour accord que si la personne veut revenir sur ce changement.
- La relecture (étape 3 de SKILL.md) porte sur tout le site, travail des autres compris, charte comprise : pour un site au kit, ses règles de charte ; pour un site `hors-kit`, la proposition « Mettre ce site aux couleurs USTS ? » ; pour `sans`, rien, et la balise reste.

## 5. Après la publication

Si le site venait d'un artifact de cette conversation, mets l'artifact à jour avec `nouveau/` (section suivante), pour que la prochaine modification parte de la bonne version.

## Mettre l'artifact à jour

Après une publication, à la reprise d'un artifact dépassé, ou à la demande de la personne **sans publier** (« mets mon artifact à jour avec la version en ligne ») : dans ce dernier cas, fais l'étape 1, puis ce qui suit ; le site en ligne ne change pas.

- **Source** : `nouveau/` après une publication, `depot/` sinon.
- Mets à jour l'artifact de cette conversation s'il existe, sinon crée-en un, titré du nom du site.
- **Contenu** : `index.html` tel quel.
  - Site au kit (`<meta name="usts:charte" content="usts/…">`) : l'artifact est la page autonome produite par `python3 <charte>/scripts/charte.py integrer <source>/index.html <page autonome>`, présentée comme le dit `<charte>/environnements/claude-ai.md`. Ne recopie jamais le kit à la main.
  - Styles et scripts locaux (`css/…`, `js/…`) : intègre-les dans la page pour l'aperçu.
  - Images locales : elles ne s'affichent pas dans un artifact ; garde leurs chemins et dis-le en une ligne.
  - Autres pages : cite-les en une ligne ; l'artifact ne montre que l'accueil.
- Annonce en une phrase ce qui a changé dans l'artifact et qui l'avait fait (« l'artifact reprend le prix à 120 € et la FAQ ajoutés par Suzanna »).
- **Republier ensuite depuis cet artifact** : la version de la personne est `depot/` (ou `nouveau/` publié) avec `index.html` remplacé par l'artifact, styles et scripts intégrés remis dans leurs fichiers (`extraire` pour un site au kit), rien d'autre de changé.
