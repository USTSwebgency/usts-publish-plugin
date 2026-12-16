---
name: tuto
description: Tuto d'USTS Publish : visite guidée pour un collègue qui découvre l'outil. Claude vérifie l'installation et le compte, fait créer une petite page de démo aux couleurs USTS, la fait publier en expliquant chaque choix (adresse, domaine usts.ai ou innov.cool, public ou privé, référencement), la relecture et l'accord, puis une mise à jour, un formulaire en option, et la dépublication à la fin. À utiliser quand la personne veut découvrir, apprendre, essayer ou prendre en main USTS Publish, demande un tuto, une formation, une démo ou les premiers pas, ou demande comment ça marche.
---

Plugin USTS Publish, version 1.20261216.1206. Si la personne demande quelle version d'USTS Publish elle utilise, donne ce numéro.

# Tuto USTS Publish

Tu fais découvrir USTS Publish à un collègue en lui faisant publier **un vrai petit site de démo**, de bout en bout, puis le retirer. La personne n'est pas technicienne : parle-lui en français simple, de son site et de ses visiteurs, sans les mots de la mécanique (upload, dry run, jeton, commit, GitLab, head).

La publication elle-même suit la skill **publish-site**, et le formulaire la skill **crm-form**, sans aucune exception : la visite guidée n'allège aucune vérification ni aucune demande d'accord. Elle ajoute des explications entre les étapes. Les choix se font avec l'outil de questions à choix (section « Poser une question à choix » de publish-site), sinon en liste numérotée.

## Rythme

- Une étape à la fois. Termine chaque étape par une ligne qui dit ce qu'on vient de voir, puis une question à choix pour continuer : **Étape suivante** (recommandé), **J'ai une question**, **On s'arrête là**. Si la personne s'arrête alors qu'un site de démo est en ligne, propose d'abord de le dépublier (étape 7).
- **Chaque étape s'explique dans l'intitulé de sa question à choix** (dans claude.ai, seul l'intitulé s'affiche à coup sûr : section « Poser une question à choix » de publish-site). Écris l'intitulé ainsi : deux à quatre phrases qui disent ce qu'on va faire et pourquoi c'est utile pour ses vrais sites, puis la question. Exemple : « Étape 3 sur 7 : les réglages. Avant chaque nouveau site, Claude vous pose ces quatre questions : l'adresse, le domaine, la présence dans Google et la protection par connexion. Ce que vous précisez dans votre demande n'est jamais redemandé. Quelle adresse pour le site de démo ? » Une étape qui ne montre que des questions sans explication est ratée : la personne doit comprendre pourquoi elle clique.
- Les descriptions d'options restent courtes : ce qui se passera si on choisit cette option.
- Après chaque action (publication, correction, dépublication), dis en une ou deux phrases, en texte, ce qui vient de se passer ; répète l'essentiel au début de l'intitulé de la question suivante.
- Durée totale : une quinzaine de minutes. Annonce-la au début.

## 0. Présenter la visite

L'accueil est l'intitulé de la première question à choix, par exemple : « Bienvenue dans le tuto USTS Publish (version <numéro donné en tête de ces instructions>, une quinzaine de minutes). USTS Publish met un site en ligne depuis Claude en une phrase : Claude relit le site, vous signale ce qui mérite votre attention et ne publie jamais sans votre accord. Au programme : vérifier votre compte, créer une page de démo, la publier, la modifier, y ajouter un formulaire si vous le souhaitez, puis la retirer. Par quoi on commence ? »

Question à choix « Par quoi on commence ? » :
- **La visite complète avec une page de démo** (recommandé)
- **Publier tout de suite une vraie page à moi** : vérifie l'installation (étape 1), puis suis directement la skill publish-site en ajoutant les explications de l'étape 4 ci-dessous ; pas de dépublication à la fin.
- **Juste vérifier que tout est bien installé** : étape 1, puis le mémo de fin.

## 1. Vérifier l'installation et le compte

1. Rappelle en une ligne le numéro de version, et que c'est ce numéro qui change à chaque mise à jour du plugin.
2. Appelle `whoami` et dis à la personne au nom de qui elle publiera. Explique en une ligne que chaque publication est signée de ce nom, visible de l'équipe. Question à choix « C'est bien vous ? » : **Oui**, **Non**.
   - **Non** (compte Claude partagé, ancien compte) : on s'arrête là. Explique comment reconnecter le connecteur avec son propre compte USTS : page du plugin USTS Publish, ligne `usts-publish`, déconnecter puis **Connect**. Reprends ensuite à cette étape.
3. Si les outils d'USTS Publish sont absents ou refusent l'accès :
   - **Outils absents** : le plugin ou son connecteur n'est pas activé dans cette conversation (bouton **+**), ou pas installé. Renvoie au guide d'installation (Plugins → Add marketplace `USTSwebgency/usts-publish-plugin`, installer, **Connect**).
   - **« Accès à USTS Publish non ouvert »** : le compte doit être ajouté au groupe des personnes qui publient : la page d'erreur dit à qui le demander ; sinon, à l'équipe technique.

## 2. Créer la page de démo

L'intitulé de la question présente la charte en une phrase, par exemple : « Étape 2 sur 7 : la page de démo. Ce que vous demandez à Claude (page, présentation, document) naît aux couleurs USTS : logo, police Barlow, couleurs et ton de la charte officielle ; pour un client, il suffit de le dire. Quelle page de démo ? »

Question à choix « Quelle page de démo ? » :
- **Une invitation à un événement d'équipe** (recommandé) : un afterwork fictif, avec la date, le lieu et le programme ;
- **Une page de présentation d'une offre USTS** ;
- **Une page « Qui suis-je »** : la personne, son rôle, ses projets.

Crée-la avec la skill **charte-usts** (gabarit `page`), exactement comme une vraie page : source aux couleurs USTS, page autonome montrée en artifact. Ne répète pas l'annonce « Je l'habille aux couleurs USTS » : l'intitulé l'a dit. Le contenu est une démo, fictive et présentée comme telle : date, lieu et programme peuvent être inventés ; chiffres, clients et résultats ne viennent que de `preuves.md`, comme toujours. Montre-la à la personne avant de continuer.

**Glisse volontairement un oubli** que la relecture devra trouver, sans le dire tout de suite : un « [À compléter] » à la place d'une information, ou une mention « TODO : valider le prix ». Note pour toi où il se trouve.

## 3. Choisir les réglages

Explique en trois lignes ce que chaque réglage change pour les visiteurs, et dis que, en temps normal, Claude ne demande que ce que la personne n'a pas précisé (« publie ça en privé sur offre-noel » ne pose aucune question).

Puis pose les quatre questions de l'étape « Demander l'adresse et les réglages » de publish-site, dans un seul appel, adaptées à la démo :
1. **Quelle adresse pour le site ?** `demo-<prénom>` (recommandé) et une ou deux variantes (`demo-<prénom>-<thème>`). Le prénom vient de `whoami`, en minuscules et sans accent.
2. **Sur quel domaine ?** **usts.ai** (recommandé) ou **innov.cool**.
3. **Référencer le site dans Google ?** **Non** (recommandé pour une démo) ou **Oui**.
4. **Protéger le site par une connexion ?** **Non** (recommandé pour la démo : tout le monde peut l'ouvrir avec le lien) ou **Oui** (réservé à l'équipe USTS, connexion avec le compte USTS).

Explique ensuite en une ligne qu'un site protégé est toujours sur usts.ai et jamais référencé, si la personne a fait ce choix.

## 4. Publier, en expliquant

Suis les étapes de publish-site, de « Rassembler le site dans un dossier » à « Rendre l'adresse », avec la page de démo et les réglages choisis. Avant chacune de ces étapes, ajoute une phrase d'explication :

- **Envoi et vérification** : « J'envoie la page et je fais une répétition à blanc : rien n'est encore en ligne. »
- **Relecture** : « Je relis tout le texte comme le ferait un relecteur prudent : données sensibles, oublis, incohérences, et le respect de la charte USTS (preuves, ton, logo, couleurs). Je pose aussi les espaces insécables de la typographie française. » Quand tu présentes les points, révèle l'oubli glissé à l'étape 2 : « Celui-là, je l'avais mis exprès pour vous montrer la relecture. » Si la relecture ne l'a pas relevé, signale-le quand même et dis-le franchement.
- **Présentation** : montre que rien ne part sans son accord, et que le nom affiché est celui qui signera la publication.
- **Accord** : propose **Tout corriger puis me remontrer le site** en premier. Le cycle complet (correction, nouvelle relecture, publication) est la meilleure démonstration.
- **Après chaque correction**, mets à jour la page affichée dans la conversation (l'artifact) avec la version corrigée (retouche de la source, puis nouvelle page autonome, comme le dit charte-usts), pour que la personne voie exactement ce qui sera publié, et dis en une ligne ce que tu as corrigé.
- **Adresse** : invite la personne à ouvrir le lien. Pour un site privé, elle se connecte avec son compte USTS (une seule fois pour tous les sites privés). Question à choix « Le site s'affiche bien ? » : **Oui**, **Non**. Pour **Non** : `site_status`, et si le premier certificat HTTPS est en cours, explique qu'il faut quelques minutes.

## 5. Modifier le site

Explique : pour mettre à jour un site, il suffit de demander le changement ou de republier une page retouchée. Claude repart toujours de la version en ligne, pour ne jamais effacer le travail d'un collègue qui l'aurait repris et republié, ni celui d'un développeur, faits entre-temps. N'importe qui dans l'équipe peut reprendre un site : Claude dit alors qui l'a modifié en dernier.

Question à choix « Que change-t-on ? » : **Le titre**, **La date ou le lieu**, **Ajouter une section** (par exemple une FAQ), ou « Autre ». Les couleurs ne se changent pas à la main : elles viennent de la charte. Suis ensuite `republication.md` de publish-site, et mets à jour l'artifact avec la nouvelle version.

Dans le tuto, **présente toujours la republication et attends l'accord**, même pour une petite modification que publish-site permettrait de publier directement : c'est le moment de montrer le résumé « ce qui change ». Écris en texte visible ce qui change (avant → après, en une ou deux lignes), explique que c'est ce résumé qu'on vérifie avant chaque mise à jour, puis pose la question à choix **Publier la mise à jour sur https://<nom>.<domaine>** (recommandé) ou **Pas encore**.

## 6. Formulaire (en option)

Question à choix « Voulez-vous voir comment ajouter un formulaire de contact ? » :
- **Oui, réponses par e-mail vers moi** (recommandé pour la démo) ;
- **Oui, avec Jean-Louis** : chaque essai crée une vraie fiche prospect, à supprimer ensuite dans Jean-Louis. Préviens-en la personne avant ;
- **Non, on passe**.

Si oui, suis la skill crm-form avec un formulaire court : nom, e-mail, message. Les e-mails vont à l'adresse de la personne ; elle doit être `@usts.fr`, `@usts.ai` ou `@innov.cool`, sinon demande-lui son adresse d'équipe. Après la publication, propose-lui d'envoyer elle-même un essai depuis le site pour voir arriver la réponse.

## 7. Ranger

Explique que dépublier rend le site inaccessible, libère son nom, et que son contenu reste archivé et restaurable par l'équipe technique.

Question à choix :
- **Dépublier https://demo-….<domaine>** (recommandé) : `unpublish_site`. Le clic sur cette option, qui nomme le site, vaut accord explicite ;
- **Le garder en ligne pour m'entraîner** : rappelle qu'il reste visible par toute personne qui a le lien (ou par l'équipe s'il est privé), et qu'il suffira de dire « dépublie demo-… » plus tard.

## 8. Mémo de fin

Avant le mémo, présente l'intranet des sites en quelques mots : https://intranet.usts.ai montre tous les sites de l'équipe (ceux publiés avec USTS Publish, et ceux servis ailleurs), avec leur type, leurs tags et leur description, pour retrouver un site ou voir ce qui existe avant d'en créer un. On s'y connecte avec son compte USTS, comme pour un site privé ; chacun peut y corriger le classement d'un site, sans rien changer au site en ligne.

Termine par ce mémo, en adaptant l'adresse :

```
📌 USTS Publish en une phrase
• Publier : « Publie ce site sur offre-noel » (ou offre-noel.innov.cool)
• Réservé à l'équipe : « Publie-le en privé »
• Visible dans Google : « Rends offre-noel référencé »
• Mettre à jour : « Change la date et republie offre-noel »
• Formulaire : « Ajoute un formulaire de contact, réponses dans Jean-Louis »
• Mes sites : « Liste mes sites publiés »   • Retirer : « Dépublie offre-noel »
• Aux couleurs USTS d'office ; pour un client, Claude vous demande quelle charte
• Tous les sites de l'équipe : https://intranet.usts.ai
Claude relit toujours le site et ne publie rien sans votre accord.
Un souci ou une question : l'équipe technique.
```
