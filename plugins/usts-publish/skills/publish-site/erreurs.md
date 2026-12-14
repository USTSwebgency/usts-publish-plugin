# Erreurs du connecteur

Quoi faire selon le code d'erreur renvoyé par un outil du connecteur. Les étapes citées sont celles de [SKILL.md](SKILL.md).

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
