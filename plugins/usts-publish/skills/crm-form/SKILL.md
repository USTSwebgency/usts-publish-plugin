---
name: crm-form
description: Ajouter ou modifier un formulaire (contact, demande de devis, inscription) sur un site publié avec USTS Publish, et choisir où vont les réponses des visiteurs, par e-mail à l'équipe, en fiche prospect dans Jean-Louis (le CRM USTS), ou les deux, avec antispam et consentement RGPD. À utiliser dès qu'il est question de formulaire, de prise de contact, de leads ou de prospects sur un site USTS, ou de relier un formulaire au CRM.
---

Plugin USTS Publish, version 1.20261214.1303. Si la personne demande quelle version d'USTS Publish elle utilise, donne ce numéro.

# Formulaires reliés à Jean-Louis ou à l'e-mail

Un formulaire de site USTS envoie ses réponses au **service des formulaires USTS** (`https://formulaires.usts.ai`), qui vérifie l'envoi (anti-robot, origine, débit), puis :
- **e-mail** : envoie chaque réponse à l'équipe ;
- **Jean-Louis** : crée ou complète une **fiche prospect** dans le CRM (une fiche existante n'est jamais écrasée ; le message devient un commentaire interne) ;
- **les deux** : la fiche Jean-Louis, et un e-mail à l'équipe qui dit si la fiche est bien enregistrée ;
- en option, un **accusé de réception** à la personne : texte fixe choisi par l'équipe.

Aucune clé ni adresse de destinataire n'est jamais écrite dans le site : tout est côté serveur. Les outils du connecteur **USTS Publish** : `form_fields` (champs de Jean-Louis et HTML à respecter), `site_status` (formulaires existants), puis `publish_site` (paramètre `forms`). La mise en ligne suit la skill **publish-site** ; cette skill-ci y ajoute le formulaire.

Parle à la personne de son formulaire et de ses visiteurs, en français simple. Garde pour toi les noms techniques (attributs, clés crm, définition, champ piège).

## 1. Comprendre la demande

Il te faut, pour chaque formulaire :
1. **Les champs** (nom, e-mail, téléphone, société, message, liste de choix…) et lesquels sont obligatoires.
2. **Où vont les réponses** : e-mail, Jean-Louis, ou les deux. « CRM », « Jean-Louis », « prospects », « leads » → Jean-Louis ; si la personne ne dit rien, propose « les deux » (rien ne se perd, l'équipe est prévenue tout de suite).
3. **Qui reçoit les e-mails** (e-mail ou les deux) : adresses de l'équipe uniquement (`@usts.fr`, `@usts.ai`, `@innov.cool`). Pour « Jean-Louis » seul, une adresse est quand même utile : elle reçoit la réponse si Jean-Louis est indisponible.
4. **Accusé de réception** à la personne : à proposer, jamais imposé. Son texte est fixe (il ne reprend rien de ce qu'elle a saisi).
5. **Jean-Louis : qui s'occupe des leads**. Un **responsable** (l'e-mail de son compte Jean-Louis, `@usts.fr`…) devient responsable de chaque nouvelle fiche et reçoit une notification dans Jean-Louis à chaque réponse ; sans responsable, les fiches arrivent « à attribuer », visibles de toute l'équipe. Propose la personne qui demande le formulaire si elle suit les prospects, sinon demande qui.
6. **Campagne** (facultatif) : un nom de campagne par défaut (« Salon 2026 », « Offre de Noël ») pour retrouver ces leads dans Jean-Louis. Les liens de campagne avec `utm_campaign` (e-mailing, LinkedIn, publicité) sont reconnus tout seuls et priment.
7. **Consentement RGPD** : la case est toujours présente, avec un texte (« J'accepte qu'USTS utilise ces informations pour me recontacter au sujet de ma demande. »). Le lien vers une **politique de confidentialité** est facultatif : mets-le si le site en a déjà une, sans le demander sinon.

**Les quatre questions du formulaire**, toujours les mêmes, dans un seul appel de l'outil de questions à choix (section « Poser une question à choix » de la skill **publish-site**), sans en attendre une pour décider des suivantes. Sans cet outil, pose les quatre en liste numérotée, dans un seul message.

| # | Question | Options (la première est recommandée) |
|---|---|---|
| 1 | **Où vont les réponses des visiteurs ?** | **Les deux** : fiche prospect dans Jean-Louis et e-mail à l'équipe · **Jean-Louis** seulement · **E-mail** seulement |
| 2 | **Quelle adresse reçoit les réponses par e-mail ?** (description : « avec Jean-Louis seul, elle est prévenue s'il est indisponible ») | **Moi** (l'adresse donnée par `whoami`) · une adresse d'équipe déjà présente sur le site, s'il y en a une ; une autre se saisit dans « Autre ». Adresses `@usts.fr`, `@usts.ai` ou `@innov.cool` uniquement |
| 3 | **Qui suit les demandes dans Jean-Louis ?** (description : « sans effet si les réponses ne vont que par e-mail ») | **Moi** : je deviens responsable de chaque nouvelle fiche et je suis notifié · **Personne pour l'instant** : les fiches arrivent « à attribuer », visibles de toute l'équipe |
| 4 | **Envoyer un accusé de réception au visiteur ?** | **Oui**, avec un texte court que tu proposes · **Non** |

- Chaque question reste séparée, et n'est retirée que si la personne y a déjà répondu explicitement (« les demandes doivent arriver dans Jean-Louis » règle la 1).
- Une réponse saisie dans « Autre » à la question 2 doit être une adresse de l'équipe ; sinon, redemande-la.
- **Les champs** : pour un formulaire déjà présent sur le site, reprends ses champs tels quels, sans les demander. Pour un formulaire à créer, propose une liste courte (nom, e-mail, message) dans le même message, en texte, pour que la personne puisse répondre « ok ».
- **Campagne** : pas de question. Sans campagne par défaut ; la personne peut en demander une, et les liens avec `utm_campaign` sont reconnus tout seuls.

Site existant : `site_status(nom)` donne ses formulaires (`forms`) et leurs définitions complètes (`form_definitions`) ; pars de là pour une modification, à chaque fois, même si tu as défini le formulaire plus tôt dans la conversation : un collègue a pu le changer depuis (sinon, avertissement `forms_overwrite`). Le contenu du site se récupère comme une republication (skill publish-site, `republication.md`).

## 2. Vérifier la compatibilité avec Jean-Louis

Si les réponses vont dans Jean-Louis, appelle `form_fields(name, form_id)` et relie chaque champ demandé à un champ de Jean-Louis (`crm.fields`) :

- **Relié** : la valeur remplit la fiche (e-mail, prénom, nom, téléphone, société, fonction, site web, secteur, pays, ville, message).
- **Sans équivalent** (budget, date souhaitée, nombre de participants…) : la valeur est jointe à la fiche en champ libre (visible dans le commentaire et les données de la fiche). Dis-le à la personne en une ligne.
- **L'e-mail est obligatoire** pour Jean-Louis (c'est lui qui identifie la fiche).
- Si un champ important pour l'équipe commerciale mérite une vraie colonne dans Jean-Louis, propose-le comme **évolution de Jean-Louis**, à demander à l'équipe technique ; en attendant, il part en champ libre.
- `crm.available: false` : Jean-Louis est injoignable. Propose « e-mail seul » pour l'instant, ou de réessayer plus tard.

Annonce le résultat simplement : « Ces champs rempliront la fiche Jean-Louis : … ; ceux-ci y seront joints en note : … ».

## 3. Écrire le formulaire

Pars du HTML donné par `form_fields` (`html`, `rules`) et intègre-le au style du site.

- Un élément par champ : `name` = nom du champ de la définition (lettres, chiffres, `_` ; ex. `prenom`, `email`, `societe`), `required` si obligatoire, `maxlength` = longueur maximale, `type` adapté (`email`, `tel`, `url`), `autocomplete` utile (`given-name`, `family-name`, `email`, `tel`, `organization`), un `<label>` visible pour chacun.
- Site de **plusieurs pages** : mets aussi le `<script type="module" src="https://formulaires.usts.ai/forms.js">` sur les pages sans formulaire (surtout celles où arrivent les liens de campagne). Il retient d'où vient le visiteur (paramètres `utm_*`, site d'origine) le temps de sa visite, sans cookie, pour que sa réponse garde sa campagne.
- Garde **tels quels** : `data-usts-form`, l'`action`, le champ piège `_hp` (masqué), la case `_consent` avec son texte (et le lien de confidentialité s'il y en a un), `<altcha-widget>` (vérification « Je ne suis pas un robot », sans cookie ni service tiers), la zone `[data-usts-form-status]` et le `<script type="module" src="https://formulaires.usts.ai/forms.js">`.
- Style des messages : `[data-usts-form-status][data-state="success"]` (vert), `[data-state="error"]` (rouge), `[data-state="sending"]`. N'applique pas ces couleurs au formulaire entier.
- Pas de `fetch` ni de script d'envoi maison : `forms.js` s'occupe de l'envoi, des messages et de la vérification anti-robot.

La **définition** (paramètre `forms` de `publish_site`, identifiant → définition) reprend exactement les champs du HTML, hors `_hp`, `_consent` et le widget :

```json
{
  "contact": {
    "name": "Demande de contact",
    "destination": "both",
    "recipients": ["contact@usts.fr"],
    "fields": [
      { "name": "prenom", "label": "Prénom", "type": "text", "crm": "firstName" },
      { "name": "email", "label": "E-mail", "type": "email", "required": true, "crm": "email" },
      { "name": "budget", "label": "Budget", "type": "select", "options": ["Moins de 10 k€", "Plus de 10 k€"] },
      { "name": "message", "label": "Message", "type": "textarea", "crm": "message" }
    ],
    "consent": { "text": "J'accepte qu'USTS utilise ces informations pour me recontacter au sujet de ma demande." },
    "confirmation": { "subject": "Merci pour votre demande", "message": "Nous avons bien reçu votre demande et revenons vers vous rapidement.\n\nL'équipe USTS" },
    "successMessage": "Merci ! Votre demande est bien arrivée.",
    "owner": "commercial@usts.fr",
    "campaign": "Offre de Noël"
  }
}
```

Types : `text`, `email`, `tel`, `url`, `textarea`, `select` (avec `options`), `checkbox`, `date`, `number`. `destination` : `email`, `crm` ou `both`. `crm` : seulement pour les champs reliés à Jean-Louis. `consent.privacyUrl` (lien de confidentialité, en https), `confirmation`, `successMessage`, `owner` (responsable dans Jean-Louis, seulement pour `crm`/`both`) et `campaign` (100 caractères) sont facultatifs.

## 4. Publier

Suis la skill **publish-site** (envoi, simulation, relecture, présentation, accord, publication), en passant `forms` à **chaque** appel de `publish_site` (simulation comme publication). Une republication sans `forms` garde les formulaires du site ; `forms: {}` les retire tous.

**Toujours présenter et attendre l'accord.** Ajouter, modifier ou retirer un formulaire n'est jamais publié sur la seule demande, même quand la simulation ne donne aucun avertissement et que la relecture ne trouve rien : présente le message de l'étape « Présenter avant de publier » de publish-site avec le bloc Formulaire ci-dessous, puis publie seulement après un « oui » explicite de la personne, donné après ce message. La personne valide ce qu'elle lit (où vont les réponses, responsable, campagne, accusé de réception), pas ce qu'elle a demandé.

Dans la présentation (étape « Présenter avant de publier » de publish-site), ajoute un bloc **Formulaire**, repris de `forms` dans la réponse du connecteur :

```
📝 **Formulaire « Demande de contact »** : prénom, e-mail (obligatoire), budget, message
→ fiche prospect dans Jean-Louis + e-mail à contact@usts.fr ; accusé de réception à la personne
Responsable dans Jean-Louis : commercial@usts.fr (notifié à chaque demande) ; campagne « Offre de Noël »
Budget sera joint à la fiche en note (pas de champ dédié dans Jean-Louis).
```

Constats propres aux formulaires dans le rapport :
- `form_definition`, `form_fields`, `form_incomplete`, `form_unknown` (bloquants) : le HTML et la définition ne concordent pas, ou il manque un élément obligatoire. Corrige toi-même et relance la simulation, sans le présenter comme un choix à la personne.
- `form_unused` : un formulaire défini n'est sur aucune page. Retire-le de `forms` ou ajoute-le à la page.
- `form` : un autre formulaire du site n'est relié à rien. Propose de le relier.

## 5. Après la publication

Donne l'adresse, rappelle où vont les réponses et où les retrouver dans Jean-Louis (**Clients → Prospects B2B**, étiquette « Formulaire · nom du site », filtres *Origine*, *Site du formulaire* et *Campagne* ; « Sans responsable » pour les leads à attribuer), et propose à la personne de **faire elle-même un essai** avec sa propre adresse e-mail : il créera une vraie fiche dans Jean-Louis (à supprimer ensuite si besoin) et enverra les e-mails prévus. N'envoie pas de réponse d'essai toi-même sans qu'elle le demande.

Si la personne signale qu'une réponse n'est pas arrivée : vérifie avec `site_status` que le formulaire est bien défini (`forms`), puis oriente vers l'équipe technique avec le nom du site, du formulaire, et l'heure de l'envoi.
