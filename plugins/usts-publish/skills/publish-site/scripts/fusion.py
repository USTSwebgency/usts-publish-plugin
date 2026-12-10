#!/usr/bin/env python3
"""Fusion à trois voies d'un site : garde à la fois le travail fait entre-temps par d'autres
(un collègue qui a republié le site, un développeur dans son dépôt) et les changements de
la personne.

Usage : fusion.py BASE DEPOT VERSION SORTIE
  BASE    : la version dont la personne est partie (get_site_files → how_to_fetch_base)
  DEPOT   : le site tel qu'il est enregistré aujourd'hui (travail des autres compris)
  VERSION : la version modifiée par la personne, partie de BASE (artifact retouché)
  SORTIE  : dossier à créer avec le résultat (vidé s'il existe)

Code de sortie : 0 fusion complète ; 2 conflits à résoudre (marqués dans les fichiers
texte de SORTIE, listés pour les fichiers binaires) ; 1 erreur d'utilisation.
"""
import os
import shutil
import subprocess
import sys
import tempfile


def files(root):
    out = set()
    for d, _, names in os.walk(root):
        for n in names:
            out.add(os.path.relpath(os.path.join(d, n), root))
    return out


def read(root, path):
    p = os.path.join(root, path)
    if not os.path.isfile(p):
        return None
    with open(p, "rb") as f:
        return f.read()


def is_text(*contents):
    return all(c is None or b"\0" not in c[:8000] for c in contents)


def merge_text(base, depot, version):
    """Fusion ligne à ligne (git merge-file, sinon diff3). Renvoie (contenu, conflits)."""
    with tempfile.TemporaryDirectory() as t:
        paths = []
        for name, c in (("version", version), ("base", base), ("depot", depot)):
            p = os.path.join(t, name)
            with open(p, "wb") as f:
                f.write(c or b"")
            paths.append(p)
        if shutil.which("git"):
            cmd = ["git", "merge-file", "-p", "-L", "version de la personne", "-L", "version de départ",
                   "-L", "version enregistrée", *paths]
        elif shutil.which("diff3"):
            cmd = ["diff3", "-m", "-L", "version de la personne", "-L", "version de départ",
                   "-L", "version enregistrée", *paths]
        else:
            sys.exit("Ni git ni diff3 ne sont disponibles : fusion impossible.")
        r = subprocess.run(cmd, capture_output=True)
        if r.returncode < 0 or r.returncode > 127 or (cmd[0] == "diff3" and r.returncode == 2):
            sys.exit(f"Échec de la fusion : {r.stderr.decode(errors='replace')}")
        conflicts = r.stdout.count(b"\n<<<<<<< ") + r.stdout.startswith(b"<<<<<<< ")
        return r.stdout, conflicts


def main():
    if len(sys.argv) != 5:
        print(__doc__)
        return 1
    base_dir, depot_dir, version_dir, out_dir = sys.argv[1:]
    for d in (base_dir, depot_dir, version_dir):
        if not os.path.isdir(d):
            print(f"Dossier introuvable : {d}")
            return 1
    if os.path.exists(out_dir):
        shutil.rmtree(out_dir)
    os.makedirs(out_dir)

    report = {"développeur": [], "personne": [], "fusionnés": [], "conflits": []}
    for path in sorted(files(base_dir) | files(depot_dir) | files(version_dir)):
        b, d, v = read(base_dir, path), read(depot_dir, path), read(version_dir, path)
        if d == v:
            result = d
        elif b == v:  # la personne n'y a pas touché : version du dépôt (suppression comprise)
            result = d
            report["développeur"].append(path)
        elif b == d:  # personne d'autre n'y a touché : version de la personne
            result = v
            report["personne"].append(path)
        elif d is not None and v is not None and is_text(b, d, v):
            result, n = merge_text(b, d, v)
            (report["conflits"] if n else report["fusionnés"]).append(f"{path} ({n} conflit(s))" if n else path)
        else:
            # Modifié des deux côtés et non fusionnable (binaire, ou supprimé d'un côté) :
            # on garde la version du dépôt, la personne tranche.
            result = d
            report["conflits"].append(f"{path} (modifié des deux côtés : version enregistrée gardée, à trancher)")
        if result is not None:
            target = os.path.join(out_dir, path)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "wb") as f:
                f.write(result)

    labels = {
        "développeur": "Repris de la version enregistrée (travail d'un collègue ou d'un développeur)",
        "personne": "Changements de la personne",
        "fusionnés": "Fusionnés (changements des deux côtés)",
        "conflits": "CONFLITS à résoudre",
    }
    for key, label in labels.items():
        if report[key]:
            print(f"{label} :")
            for p in report[key]:
                print(f"  - {p}")
    if not any(report.values()):
        print("Aucune différence : la version de la personne est identique au dépôt.")
    return 2 if report["conflits"] else 0


if __name__ == "__main__":
    sys.exit(main())
