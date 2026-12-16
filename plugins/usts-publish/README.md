# USTS Publish — plugin Claude

Publier des sites sur `usts.ai` depuis Claude (claude.ai ou Claude Desktop) : relecture avant
chaque mise en ligne, sites privés réservés à l'équipe, formulaires reliés à Jean-Louis.
Pages, présentations et documents naissent aux couleurs USTS (kit officiel de la charte).

**Réservé à l'équipe USTS** : le connecteur demande une connexion avec le compte USTS, et seuls
les membres autorisés peuvent publier.

## Installer (une seule fois)

1. Dans Claude : *Customize → Plugins → Add → Add marketplace*, saisir `USTSwebgency/usts-publish-plugin`.
2. Installer le plugin « USTS Publish ».
3. Onglet *Connectors* du plugin → *Connect* → se connecter avec son compte USTS.
4. *Settings → Capabilities* : exécution de code activée, et `publish.usts.ai` dans *Allowed websites*.

Mettre à jour : *Plugins → Add → Manage marketplaces*, menu « … » de
`usts-publish-plugin`, *Check for updates*. Les nouveautés de chaque version : CHANGELOG.md.

Un souci ou une question : l'équipe technique d'USTS.

Dans Claude Code : `/plugin install usts-publish --marketplace USTSwebgency/usts-publish-plugin`.

---

Version 1.20261216.1445. Ce dépôt est une copie publiée depuis le GitLab d'USTS : ne pas le modifier ici.
