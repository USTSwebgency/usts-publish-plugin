# Marque USTS

Kit de la charte graphique USTS, versionné : un dossier par version de la charte. Plan : `docs/plans/charte-usts.md`.

```
marques/usts/
  1.1/                  le kit de la charte 1.1 (ne change plus une fois publié)
    usts.css            variables, deux modes, composants
    logos/              logos officiels en SVG
    polices/            Barlow 400, 500, 600, 800 en woff2 + licence OFL
    motifs/houle.svg    la houle
    gabarits/           page, page longue lecture, présentation 16:9, document A4
    regles.md           la charte en règles pour l'agent
  preuves.md            preuves autorisées (toutes versions)
  vitrine/              le site vitrine charte.usts.ai
```

Dans un site, on copie `usts.css`, `logos/`, `polices/` et `motifs/` dans un dossier `charte/`, sans les modifier.

## Provenance des fichiers

- **Logos** : Drive USTS, dossier « [USTS] Logo 2024 ». Exportés en SVG avec Inkscape depuis `[USTS] Logo 2024.ai` (plans de travail 35, 33, 1, 8, 5 et 6), puis nettoyés (profil ICC, identifiants et groupes vides retirés). Chaque fichier est identique au pixel près au plan de travail d'origine. Le noir des lettres est celui du fichier source (#040605). Le plan 35 correspond au « fichier maître » cité par la charte, `[USTS] Logo blanc - Futur digital - Flèche verte - Rectangle.svg`.
- **Barlow** : github.com/google/fonts (`ofl/barlow`, version 1.408). Réduite au sous-ensemble latin et latin étendu, avec ponctuation et symboles monétaires, par `fontTools.subset`. Licence SIL OFL 1.1.
- **Houle** : générée par `scripts/charte-houle.py` d'après la couverture de la charte, qui n'existe qu'en image.
- **Couleurs, tailles, règles** : Charte graphique USTS v1.1 (novembre 2026). Une seule valeur ajoutée : le fond « ambre clair » de l'encadré de mise en garde (#FCF5EF), que la charte nomme sans en donner la valeur.
- **Preuves** : Kit de prompts USTS v1.1, « Les preuves autorisées ».

## Faire évoluer la charte

1. Créer un nouveau dossier de version (par exemple `1.2/`) ; ne jamais modifier une version déjà publiée, car les sites existants s'y réfèrent par empreinte.
2. `npm test` (le test `charte-kit` contrôle les logos, les polices, les couleurs et les gabarits de chaque version).
3. `scripts/charte-vitrine.sh 1.2` assemble le site vitrine et le kit téléchargeable dans `dist/charte-vitrine/`.
