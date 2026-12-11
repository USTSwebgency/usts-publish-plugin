#!/usr/bin/env python3
"""Charte USTS : passer une page du kit en fichiers (charte/…) à une page autonome
pour un artifact, et inversement, sans jamais recopier le kit à la main.

Usage :
  charte.py gabarit NOM SORTIE.html [--version X.Y]
      Copie un gabarit du kit (page, page-lecture, presentation, document) et indique
      où lire les règles et les preuves.
  charte.py installer DOSSIER [--version X.Y]
      Dépose le kit officiel dans DOSSIER/charte/ (usts.css, logos, polices, motifs),
      à la version que déclarent les pages du site, sinon la dernière.
  charte.py integrer ENTREE.html SORTIE.html
      Page autonome pour un artifact : charte/usts.css devient un bloc
      <style id="usts-charte"> (Barlow en data:), les logos des data: SVG,
      la houle un SVG en ligne. La version vient de <meta name="usts:charte">.
  charte.py extraire DOSSIER
      Inverse d'integrer, sur place, pour chaque page .html du dossier qui contient
      le bloc usts-charte ; dépose ensuite les fichiers officiels dans DOSSIER/charte/.
      Refuse (rien n'est écrit) si le bloc, un logo ou la houle ont été retouchés.

Codes de sortie : 0 fait ; 1 erreur d'utilisation ; 2 refus (kit retouché, version inconnue).
"""
import base64
import os
import re
import shutil
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
# Dans le plugin, le kit est copié dans la skill ; dans le dépôt, il est à la racine.
MARQUES = next(
    (p for p in (os.path.join(ICI, "..", "marques", "usts"), os.path.join(ICI, "..", "..", "..", "marques", "usts"))
     if os.path.isdir(p)),
    None,
)
GABARITS = ("page", "page-lecture", "presentation", "document")
FICHIERS_KIT = ("usts.css", "logos", "polices", "motifs")

RE_META = re.compile(r'<meta name="usts:charte" content="usts/(\d+\.\d+)">')
RE_LINK = re.compile(r'<link\b[^>]*\bhref="((?:\.\./)*)charte/usts\.css"[^>]*>')
RE_REF = re.compile(r'(src|href)="((?:\.\./)*)charte/(logos/[a-z0-9-]+\.svg)"')
RE_USE = re.compile(r'<use href="((?:\.\./)*)charte/motifs/houle\.svg#houle"')
RE_BODY = re.compile(r"<body\b[^>]*>")
# integrer marque chaque logo qu'il met en ligne : extraire exige qu'un logo marqué soit officiel
MARQUE_LOGO = "data-usts-charte"
RE_LOGO_EN_LIGNE = re.compile(r'(src|href)="data:image/svg\+xml;base64,([A-Za-z0-9+/=]*)" ' + MARQUE_LOGO + r'(?=[\s/>])')
RE_STYLE = re.compile(r'<style id="usts-charte" data-charte="usts/(\d+\.\d+)">\n(.*?)</style>', re.S)
MOTIFS_DEBUT = '<div hidden id="usts-charte-motifs">'
RE_MOTIFS = re.compile(re.escape(MOTIFS_DEBUT) + r"(.*?)</div>", re.S)
USE_EN_LIGNE = '<use href="#houle"'


class Refus(Exception):
    pass


def lire(chemin, binaire=False):
    with open(chemin, "rb" if binaire else "r", encoding=None if binaire else "utf-8", newline=None if binaire else "") as f:
        return f.read()


def ecrire(chemin, contenu):
    os.makedirs(os.path.dirname(os.path.abspath(chemin)), exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        f.write(contenu)


def versions():
    if not MARQUES:
        raise Refus("Kit de la charte introuvable (marques/usts/ absent à côté de la skill).")
    return sorted((d for d in os.listdir(MARQUES) if re.fullmatch(r"\d+\.\d+", d)), key=lambda v: tuple(map(int, v.split("."))))


def kit(version):
    if version not in versions():
        raise Refus(f"Charte usts/{version} inconnue (versions du kit : {', '.join(versions())}).")
    return os.path.join(MARQUES, version)


def logos(version):
    d = os.path.join(kit(version), "logos")
    return {f"logos/{n}": lire(os.path.join(d, n), True) for n in sorted(os.listdir(d)) if n.endswith(".svg")}


def css_en_ligne(version):
    """usts.css officiel, polices en data: (seule transformation)."""
    k = kit(version)

    def police(m):
        donnees = base64.b64encode(lire(os.path.join(k, m.group(1)), True)).decode("ascii")
        return f'url("data:font/woff2;base64,{donnees}")'

    return re.sub(r'url\("(polices/[a-z0-9-]+\.woff2)"\)', police, lire(os.path.join(k, "usts.css")))


def houle(version):
    return lire(os.path.join(kit(version), "motifs", "houle.svg"))


def version_de(html, chemin):
    m = RE_META.search(html)
    if not m:
        raise Refus(f'{chemin} : balise <meta name="usts:charte" content="usts/…"> absente.')
    return m.group(1)


# ───────────────────────────── integrer ─────────────────────────────

def integrer(html, chemin="page"):
    version = version_de(html, chemin)
    if RE_STYLE.search(html):
        raise Refus(f"{chemin} : la page est déjà autonome (bloc usts-charte présent).")
    if len(RE_LINK.findall(html)) != 1:
        raise Refus(f'{chemin} : il faut exactement un <link rel="stylesheet" href="charte/usts.css">.')
    officiels = logos(version)

    html = RE_LINK.sub(lambda m: f'<style id="usts-charte" data-charte="usts/{version}">\n{css_en_ligne(version)}</style>', html, count=1)

    def logo(m):
        if m.group(3) not in officiels:
            raise Refus(f"{chemin} : charte/{m.group(3)} n'est pas un logo du kit usts/{version}.")
        return f'{m.group(1)}="data:image/svg+xml;base64,{base64.b64encode(officiels[m.group(3)]).decode("ascii")}" {MARQUE_LOGO}'

    html = RE_REF.sub(logo, html)
    if RE_USE.search(html):
        html = RE_USE.sub(USE_EN_LIGNE, html)
        corps = RE_BODY.search(html)
        if not corps:
            raise Refus(f"{chemin} : balise <body> absente.")
        html = html[: corps.end()] + MOTIFS_DEBUT + houle(version) + "</div>" + html[corps.end():]

    restes = sorted(set(re.findall(r'(?:src|href)="((?:\.\./)*charte/[^"]*)"', html)))
    if restes:
        raise Refus(f"{chemin} : références au kit non prises en charge : {', '.join(restes)}.")
    return html


# ───────────────────────────── extraire ─────────────────────────────

def extraire_page(html, prefixe, chemin):
    """Page autonome → page qui pointe vers charte/. Renvoie (html, version) ; Refus si retouché."""
    m = RE_STYLE.search(html)
    version = m.group(1)
    if version_de(html, chemin) != version:
        raise Refus(f"{chemin} : la balise usts:charte et le bloc usts-charte n'ont pas la même version.")
    if len(RE_STYLE.findall(html)) != 1:
        raise Refus(f"{chemin} : plusieurs blocs usts-charte.")
    if m.group(2) != css_en_ligne(version):
        raise Refus(f"{chemin} : le bloc usts-charte a été retouché (il doit rester identique au kit usts/{version}). "
                    "Remettez la mise en page dans le <style> de la page et régénérez la page avec « integrer ».")
    html = html[: m.start()] + f'<link rel="stylesheet" href="{prefixe}charte/usts.css">' + html[m.end():]

    par_contenu = {v: k for k, v in logos(version).items()}

    def logo(mm):
        try:
            contenu = base64.b64decode(mm.group(2), validate=True)
        except ValueError:
            contenu = None
        if contenu not in par_contenu:
            raise Refus(f"{chemin} : un logo a été retouché (seuls les fichiers officiels de charte/logos/ sont admis).")
        return f'{mm.group(1)}="{prefixe}charte/{par_contenu[contenu]}"'

    html = RE_LOGO_EN_LIGNE.sub(logo, html)
    if MARQUE_LOGO in html:
        raise Refus(f"{chemin} : un logo a été retouché (balise de logo du kit modifiée).")

    motifs = RE_MOTIFS.findall(html)
    if len(motifs) > 1 or (motifs and motifs[0] != houle(version)):
        raise Refus(f"{chemin} : la houle a été retouchée (elle doit rester identique à charte/motifs/houle.svg).")
    html = RE_MOTIFS.sub("", html)
    html = html.replace(USE_EN_LIGNE, f'<use href="{prefixe}charte/motifs/houle.svg#houle"')
    return html, version


def pages(dossier):
    for d, sous, noms in os.walk(dossier):
        sous[:] = sorted(s for s in sous if os.path.relpath(os.path.join(d, s), dossier) != "charte")
        for n in sorted(noms):
            if n.endswith(".html"):
                yield os.path.join(d, n)


def extraire(dossier):
    resultats, versions_vues = [], set()
    for p in pages(dossier):
        if b'<style id="usts-charte"' not in lire(p, True):
            continue  # page sans charte en ligne : ni lue ni modifiée, quel que soit son encodage
        try:
            html = lire(p)
        except UnicodeDecodeError:
            raise Refus(f"{os.path.relpath(p, dossier)} : la page n'est pas en UTF-8.")
        if not RE_STYLE.search(html):
            continue
        rel = os.path.relpath(os.path.dirname(p), dossier)
        profondeur = 0 if rel == "." else rel.count(os.sep) + 1
        nouveau, version = extraire_page(html, "../" * profondeur, os.path.relpath(p, dossier))
        resultats.append((p, nouveau))
        versions_vues.add(version)
    if len(versions_vues) > 1:
        raise Refus(f"Les pages déclarent plusieurs versions de la charte : {', '.join(sorted(versions_vues))}.")
    for p, nouveau in resultats:
        ecrire(p, nouveau)
    if versions_vues:
        installer(dossier, versions_vues.pop())
    return [os.path.relpath(p, dossier) for p, _ in resultats]


def installer(dossier, version):
    """Dépose le kit dans DOSSIER/charte/, qui ne contient que le kit : tout autre fichier en est retiré."""
    k, cible = kit(version), os.path.join(dossier, "charte")
    if os.path.exists(cible):
        shutil.rmtree(cible)
    os.makedirs(cible)
    for nom in FICHIERS_KIT:
        src, dst = os.path.join(k, nom), os.path.join(cible, nom)
        if os.path.isdir(src):
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".DS_Store"))
        else:
            shutil.copyfile(src, dst)
    return cible


def version_du_site(dossier):
    """Version déclarée par les pages du site ; None si aucune ne déclare la charte."""
    vues = set()
    for p in pages(dossier):
        m = RE_META.search(lire(p, True).decode("utf-8", "replace"))
        if m:
            vues.add(m.group(1))
    if len(vues) > 1:
        raise Refus(f"Les pages déclarent plusieurs versions de la charte : {', '.join(sorted(vues))}.")
    return vues.pop() if vues else None


# ───────────────────────────── ligne de commande ─────────────────────────────

def option_version(args):
    """Retire --version X.Y de args et renvoie X.Y, ou None."""
    if "--version" in args:
        i = args.index("--version")
        v = args[i + 1] if i + 1 < len(args) else ""
        del args[i: i + 2]
        return v
    return None


def main(argv):
    args = list(argv)
    if not args:
        print(__doc__)
        return 1
    cmd, args = args[0], args[1:]
    try:
        version = option_version(args) if cmd in ("gabarit", "installer") else None
        if cmd == "gabarit" and len(args) == 2:
            version = version or versions()[-1]
            nom, sortie = args
            if nom.removesuffix(".html") not in GABARITS:
                print(f"Gabarit inconnu : {nom} (gabarits : {', '.join(GABARITS)}).", file=sys.stderr)
                return 1
            os.makedirs(os.path.dirname(os.path.abspath(sortie)), exist_ok=True)
            shutil.copyfile(os.path.join(kit(version), "gabarits", nom.removesuffix(".html") + ".html"), sortie)
            print(f"Gabarit {nom} (charte usts/{version}) copié dans {sortie}.")
            print(f"Règles : {os.path.normpath(os.path.join(kit(version), 'regles.md'))}")
            print(f"Preuves : {os.path.normpath(os.path.join(MARQUES, 'preuves.md'))}")
        elif cmd == "installer" and len(args) == 1:
            # Un site au kit garde sa version : seule une demande explicite (--version) en change
            version = version or (version_du_site(args[0]) if os.path.isdir(args[0]) else None) or versions()[-1]
            print(f"Kit usts/{version} déposé dans {installer(args[0], version)}.")
        elif cmd == "integrer" and len(args) == 2:
            entree, sortie = args
            ecrire(sortie, integrer(lire(entree), entree))
            print(f"Page autonome écrite dans {sortie} ({os.path.getsize(sortie) // 1024} Ko).")
        elif cmd == "extraire" and len(args) == 1:
            if not os.path.isdir(args[0]):
                print(f"Dossier introuvable : {args[0]}", file=sys.stderr)
                return 1
            faites = extraire(args[0])
            if faites:
                print(f"Pages remises en fichiers : {', '.join(faites)} ; kit officiel déposé dans charte/.")
            else:
                print("Aucune page avec le bloc usts-charte : rien à extraire.")
        else:
            print(__doc__, file=sys.stderr)
            return 1
    except Refus as e:
        print(f"Refusé : {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
