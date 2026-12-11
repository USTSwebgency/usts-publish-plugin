# charte-usts dans un projet en fichiers (Claude Code, Cursor, Codex)

Le kit s'utilise directement en fichiers : le site contient sa page et un dossier `charte/` officiel. Pas de page autonome ici, sauf demande expresse (voir la fin). `<skill>` désigne le dossier de cette skill.

## Créer

1. Dossier du site : celui que donne la personne, sinon `./<nom>/` dans le projet (`<nom>` : un nom court tiré du sujet).
2. Kit : `python3 <skill>/scripts/charte.py installer ./<nom>` dépose `charte/` (usts.css, logos, polices, motifs) à la racine du site.
3. Page : `python3 <skill>/scripts/charte.py gabarit <gabarit> ./<nom>/index.html`, puis écris-la comme dit dans la skill. Autres pages : à côté, ou dans un sous-dossier avec des chemins `../charte/…`.
4. `charte/` ne se modifie jamais et ne contient que le kit : les images de la page vont ailleurs (`images/`).

## Aperçu

La houle se charge depuis `charte/motifs/houle.svg`, ce qu'un navigateur refuse pour un fichier ouvert directement (`file://`). Sers le dossier :

```
python3 -m http.server 8000 --directory ./<nom>
```

puis ouvre `http://localhost:8000/`. Si tu disposes d'un navigateur piloté, regarde la page en largeur bureau (1280 px) et téléphone (390 px) avant de la montrer, contre la checklist de la skill. Arrête le serveur ensuite.

## Retoucher

Retouche la page et son `<style>`, jamais `charte/`. Un site au kit garde sa version de la charte.

## Publier

Le dossier `./<nom>/` est déjà le site à publier : suis publish-site. S'il contient une page autonome (bloc `usts-charte`, par exemple un artifact récupéré), lance d'abord `python3 <skill>/scripts/charte.py extraire ./<nom>`.

## Questions à choix

L'outil de questions à choix de ton interface (par exemple `AskUserQuestion`), sinon une liste numérotée.

## Page autonome sur demande

La personne veut un seul fichier à envoyer (pièce jointe, aperçu hors ligne) : `python3 <skill>/scripts/charte.py integrer ./<nom>/index.html ./<nom>-autonome.html`. Le site, lui, reste en fichiers.
