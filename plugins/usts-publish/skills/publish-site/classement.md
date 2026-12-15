# Proposer le classement d'un site

Détail de l'étape 1 bis de [SKILL.md](SKILL.md).

Chaque site porte un **type**, des **tags** et une **description**, qui servent à le retrouver dans l'intranet des sites (`https://intranet.usts.ai`) et dans `list_sites`. Tu les choisis toi-même d'après les fichiers du dossier (titre, textes principaux), avant la simulation : **ce n'est pas une question de plus**, c'est une proposition annoncée dans la présentation (étape 4), que la personne corrige si elle veut.

- **Type** : un seul, parmi ceux que donne la description du paramètre `type` de `publish_site` (par exemple `lp-commerciale` pour une page qui vend une offre, `presentation-client` pour un support destiné à un client nommé, `process-interne` pour une procédure de l'équipe, `saia` pour ce qui concerne SAIA, `evenement` pour un atelier, un webinaire, un salon ou une invitation à date fixe, même s'il présente une offre, `demo-test` pour un essai). `autre` seulement si rien ne convient.
- **Tags** : un à quatre mots-clés courts en minuscules, utiles pour retrouver le site : client, offre, événement, thème (« acme », « salon ia 2026 », « recrutement »). Pas de tag qui répète le type.
- **Description** : une phrase, moins de 200 caractères, qui dit à quoi sert le site et pour qui (« Page de l'offre de Noël 2026, avec formulaire de demande de devis »).
- Passe `type`, `tags` et `description` à chaque appel de `publish_site` pour ce nouveau site, dès la première simulation et jusqu'à la publication. Si la relecture (étape 3) change ton idée, ou si la personne corrige (« mets-le en démo », « ajoute le tag acme »), resimule avec le classement corrigé : ce n'est pas un nouvel accord à demander.
- **Republication** : ne passe pas le classement, le site garde le sien (un collègue a pu le corriger). Exception : si la simulation renvoie `classification.type` vide (« Non classé »), propose un classement de la même façon et resimule avec lui avant de présenter.
