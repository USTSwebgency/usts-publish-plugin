# Republier un site existant

Une fois publié, la version enregistrée du site fait foi. Depuis, un collègue a pu le reprendre et le republier depuis son propre Claude, ou un développeur y corriger des choses directement. La republication part donc **toujours** de cette version, y compris si tu as toi-même publié le site plus tôt dans la conversation : ta copie (l'artifact) peut être dépassée.

## 1. Récupérer la version enregistrée

`get_site_files(nom)`, puis exécute `how_to_fetch` : le site est dans `/tmp/<nom>/depot/`. Note `head` : il est obligatoire pour republier.

S'il y a `developer_changes`, d'autres ont modifié le site depuis la version dont part la personne (sa dernière publication de ce site, ou à défaut la dernière publication). Exécute aussi `how_to_fetch_base` (cette version de départ, dans `/tmp/<nom>/base/`), et dis-le à la personne en une phrase : qui a modifié quoi et quand. Chaque commit dit comment :
- `via: "usts-publish"` : un collègue l'a republié depuis Claude (« Suzanna a mis à jour le site le 8 décembre ») ;
- `via: "depot"` : modification directe dans le dépôt, par un développeur (« Thomas a corrigé le prix dans la page d'accueil le 2 décembre »).

Ces modifications seront conservées.

Même sans `developer_changes`, regarde `site_status(nom)` : si le site a été créé (`created_by`) ou modifié en dernier (`updated_by`, `updated_at`) par quelqu'un d'autre que la personne, dis-le en une phrase (« site créé par Hugo, dernière mise à jour par Suzanna le 8 décembre »). Un changement de réglages seul (privé, référencement) n'apparaît que là.

## 2. Construire la nouvelle version dans `/tmp/<nom>/nouveau/`

Selon ce que la personne apporte :

- **Une demande de modification** (« change la date », « ajoute le logo ») : copie `depot/` dans `nouveau/` et fais les changements dans `nouveau/`.
- **Une version modifiée du site** (artifact retouché, nouveau zip), sans `developer_changes` : cette version devient `nouveau/`. C'est le cas quand la personne a été la dernière à publier ce site.
- **Une version modifiée, et des `developer_changes`** : écris la version de la personne dans `/tmp/<nom>/version/`, puis fusionne :

  ```
  python3 <dossier de cette skill>/scripts/fusion.py /tmp/<nom>/base /tmp/<nom>/depot /tmp/<nom>/version /tmp/<nom>/nouveau
  ```

  Le script garde les changements des deux côtés et liste ce qu'il a fait. Code de sortie 2 : des **conflits**, c'est-à-dire des passages modifiés des deux côtés, marqués dans les fichiers de `nouveau/` entre `<<<<<<<` et `>>>>>>>`. Montre chaque conflit à la personne (sa version, celle enregistrée), demande laquelle garder (question à choix, une par conflit, quatre au plus par appel : **Ma version** / **Celle de <nom de l'auteur dans `developer_changes`>**, chacune citée en une ligne), puis retire tous les marqueurs. `grep -rn '^<<<<<<<\|^>>>>>>>' /tmp/<nom>/nouveau` ne doit plus rien trouver.
- **La personne veut garder sa version telle quelle**, en effaçant ce que d'autres ont fait depuis (« publie ma version, tant pis pour les changements de Suzanna ») : c'est possible. Écris sa version dans `nouveau/`, sans fusion, et dis-lui en une phrase ce qui sera perdu, d'après `developer_changes` (qui, quand, quels fichiers). Le connecteur signalera `developer_overwrite` : présente-le pour accord (étape 4), en nommant les personnes dont le travail disparaît. Leur version reste dans l'historique du dépôt, restaurable par l'équipe technique.
- **Une refonte complète** (un tout autre site sous le même nom) : demande à la personne si elle veut remplacer l'ancien site, en citant le travail des autres qui serait perdu (`developer_changes` : qui, quand, quoi).

## 3. Mesurer ce qui change

`diff -ru /tmp/<nom>/depot /tmp/<nom>/nouveau` : décris les différences en langage courant, fichier par fichier (texte changé, image remplacée, page ajoutée). C'est le résumé « ce qui change » du message de présentation. Chaque différence doit correspondre à une demande de la personne ; une différence qu'elle n'a pas demandée est une erreur à corriger avant d'aller plus loin.

## 4. Simuler, relire, présenter, publier

Reprends les étapes 2 à 6 de SKILL.md avec le dossier `nouveau/`, en passant **`expected_head=<head>`** à chaque appel de `publish_site` (simulation et publication ; sans lui, le connecteur refuse avec `needs_current_version`).

Ne passe ni `domain`, ni `indexed`, ni `private` : le site garde ses réglages, qui ont pu être changés par un collègue depuis le début de la conversation. Ne les passe que si la personne demande ce changement dans ce message-ci. De même pour `forms` : ne le passe que si la personne change un formulaire, en partant des définitions actuelles (`site_status`, `form_definitions`), jamais d'une définition gardée de plus tôt dans la conversation.

- Les `changes` de la simulation doivent correspondre à ton résumé.
- Avertissement `developer_overwrite` : la nouvelle version retire, dans les fichiers cités, quelque chose qu'un collègue ou un développeur a fait depuis la version de départ de la personne. Ce que tu fais dépend de l'origine de `nouveau/` :
  - **Construit depuis une copie** (artifact, zip, version de la personne) : c'est une copie dépassée. Refais l'étape 2 pour ces fichiers (fusion) au lieu de demander une confirmation.
  - **Construit depuis `depot/`** (demande de modification) : la demande de la personne touche un passage que l'autre personne avait changé (« le prix mis à 120 par Suzanna devient 130 »). Ne refais pas la fusion, elle donnerait le même résultat. Présente le point pour accord (étape 4) : ce que l'autre avait mis, ce qui le remplace, et qui l'avait fait.
  - **La personne a demandé de garder sa version** (étape 2) : présente-le pour accord, en nommant qui perd son travail.
- Avertissement `settings_change` : la mise à jour change l'adresse ou le référencement. Si la personne ne l'a pas demandé dans ce message, retire le paramètre et resimule. Sinon, présente-le (« le site deviendra visible dans Google ») et attends son accord.
- Avertissement `forms_overwrite` : un formulaire modifié depuis par quelqu'un d'autre serait remplacé ou retiré. Repars des définitions actuelles (`site_status`) et resimule ; ne le présente pour accord que si la personne veut expressément revenir sur ce changement.
- La relecture (étape 3) porte sur tout le site, travail des autres compris.

## 5. Après la publication

Si le site venait d'un artifact de cette conversation, mets l'artifact à jour avec le contenu publié (`nouveau/`), pour que la prochaine modification parte de la bonne version.
