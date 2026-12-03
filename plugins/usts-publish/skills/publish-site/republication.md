# Republier un site existant

Une fois publié, la version enregistrée du site fait foi : un développeur peut y avoir corrigé ou ajouté des choses sans passer par Claude. La republication part donc **toujours** de cette version, y compris si tu as toi-même publié le site plus tôt dans la conversation. Ta copie (l'artifact) peut être dépassée.

## 1. Récupérer la version enregistrée

`get_site_files(nom)`, puis exécute `how_to_fetch` : le site est dans `/tmp/<nom>/depot/`. Note `head`.

S'il y a `developer_changes`, exécute aussi `how_to_fetch_base` (version de la dernière publication, dans `/tmp/<nom>/base/`), et dis-le à la personne en une phrase : qui a modifié quoi et quand (« Thomas a corrigé le prix dans la page d'accueil le 2 décembre »). Ces modifications seront conservées.

## 2. Construire la nouvelle version dans `/tmp/<nom>/nouveau/`

Selon ce que la personne apporte :

- **Une demande de modification** (« change la date », « ajoute le logo ») : copie `depot/` dans `nouveau/` et fais les changements dans `nouveau/`.
- **Une version modifiée du site** (artifact retouché, nouveau zip), sans `developer_changes` : cette version devient `nouveau/`.
- **Une version modifiée, et des `developer_changes`** : écris la version de la personne dans `/tmp/<nom>/version/`, puis fusionne :

  ```
  python3 <dossier de cette skill>/scripts/fusion.py /tmp/<nom>/base /tmp/<nom>/depot /tmp/<nom>/version /tmp/<nom>/nouveau
  ```

  Le script garde les changements des deux côtés et liste ce qu'il a fait. Code de sortie 2 : des **conflits**, c'est-à-dire des passages modifiés des deux côtés, marqués dans les fichiers de `nouveau/` entre `<<<<<<<` et `>>>>>>>`. Montre chaque conflit à la personne (sa version, celle du développeur), demande laquelle garder (question à choix, une par conflit, quatre au plus par appel : **Ma version** / **Celle du développeur**, chacune citée en une ligne), puis retire tous les marqueurs. `grep -rn '^<<<<<<<\|^>>>>>>>' /tmp/<nom>/nouveau` ne doit plus rien trouver.
- **Une refonte complète** (un tout autre site sous le même nom) : demande à la personne si elle veut remplacer l'ancien site, en citant le travail du développeur qui serait perdu (`developer_changes`).

## 3. Mesurer ce qui change

`diff -ru /tmp/<nom>/depot /tmp/<nom>/nouveau` : décris les différences en langage courant, fichier par fichier (texte changé, image remplacée, page ajoutée). C'est le résumé « ce qui change » du message de présentation. Chaque différence doit correspondre à une demande de la personne ; une différence qu'elle n'a pas demandée est une erreur à corriger avant d'aller plus loin.

## 4. Simuler, relire, présenter, publier

Reprends les étapes 2 à 6 de SKILL.md avec le dossier `nouveau/`, en passant **`expected_head=<head>`** à chaque appel de `publish_site` (simulation et publication).

- Les `changes` de la simulation doivent correspondre à ton résumé.
- Avertissement `developer_overwrite` : la nouvelle version efface le travail du développeur dans les fichiers cités. Refais l'étape 2 pour ces fichiers au lieu de demander une confirmation. Tu ne le présentes pour accord que si la personne a demandé expressément d'annuler ce travail.
- La relecture (étape 3) porte sur tout le site, travail du développeur compris.

## 5. Après la publication

Si le site venait d'un artifact de cette conversation, mets l'artifact à jour avec le contenu publié (`nouveau/`), pour que la prochaine modification parte de la bonne version.
