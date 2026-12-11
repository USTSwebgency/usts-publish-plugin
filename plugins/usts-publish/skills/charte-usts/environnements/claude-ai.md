# charte-usts dans claude.ai

Un artifact est une seule page : il ne peut pas charger `charte/usts.css`, les logos, les polices ni la houle. `charte.py integrer` en fait une page autonome (kit en ligne, Barlow en `data:`, environ 150 à 250 Ko). Tu travailles donc sur deux fichiers :

- **la source** : la page qui pointe vers `charte/`, la seule que tu modifies ;
- **la page autonome** : produite par le script à partir de la source, montrée en artifact.

`<skill>` désigne le dossier de cette skill.

## Créer

1. Source : `python3 <skill>/scripts/charte.py gabarit <gabarit> /tmp/<nom>/source/index.html` (`<nom>` : un nom court tiré du sujet). Lis les chemins des règles et des preuves qu'elle affiche.
2. Écris la page dans la source avec tes outils de fichiers (création, remplacement de texte), comme dit dans la skill.
3. Page autonome : `python3 <skill>/scripts/charte.py integrer /tmp/<nom>/source/index.html /mnt/user-data/outputs/<nom>.html`.
4. Montre `/mnt/user-data/outputs/<nom>.html` en artifact en présentant ce fichier (outil de présentation des fichiers de sortie). Le contenu de la page autonome ne passe **jamais** par ta réponse ni par un artifact écrit à la main : ce serait recopier le kit, lourd et faillible.

## Retoucher

Chaque retouche se fait dans la source, puis `integrer` de nouveau vers le même fichier de sortie, et tu présentes ce fichier à nouveau. Ne retouche jamais la page autonome : `extraire` refuserait ensuite un bloc `usts-charte` modifié.

Source perdue (nouvelle conversation, artifact reçu d'un collègue) : enregistre la page autonome dans `/tmp/<nom>/source/index.html`, puis `python3 <skill>/scripts/charte.py extraire /tmp/<nom>/source` : la page pointe de nouveau vers `charte/`, et le kit officiel est déposé à côté.

## Publier

Le dossier du site s'obtient à partir de la page autonome : copie-la en `index.html` dans le dossier de publication de publish-site (`/tmp/<nom>/nouveau/`), puis `python3 <skill>/scripts/charte.py extraire /tmp/<nom>/nouveau`. Le dossier contient alors `index.html` et `charte/` avec les fichiers officiels. Suis ensuite publish-site.

Refus de `extraire` (bloc, logo ou houle retouchés) : rien n'est écrit. Régénère la page autonome depuis la source avec `integrer`, puis recommence.

## Aperçu

- Si Barlow ne s'affiche pas dans l'artifact, l'aperçu passe en Arial, secours prévu par la charte ; le site publié reste en Barlow. Ne cherche pas de contournement.
- Les images jointes par la personne ne s'affichent pas dans un artifact autonome : copie-les à côté de la source, pointe-les en chemin relatif, et dis en une ligne qu'elles s'afficheront sur le site publié.
- Questions à choix : les boutons de choix de claude.ai.
