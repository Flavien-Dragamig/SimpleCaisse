"""Met à jour la règle de sécurité (CSP) de SimpleCaisse.html et l'empreinte du README.

À relancer après chaque modification de SimpleCaisse.html :

    python outils/securite.py           # met à jour
    python outils/securite.py --check   # vérifie seulement, code de sortie 1 si à refaire

La CSP n'autorise que les deux scripts de la page, identifiés par leur empreinte
SHA-256 : un script modifié ou ajouté est refusé par le navigateur tant que cette
commande n'a pas été relancée. Aucune connexion réseau n'est permise.

Les empreintes sont calculées sur le texte en fins de ligne LF, celui du dépôt et
de GitHub Pages ; le navigateur normalise de même les CRLF avant de vérifier.
"""
import base64
import hashlib
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PAGE = RACINE / "SimpleCaisse.html"
README = RACINE / "README.md"

META = re.compile(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">')
SCRIPT = re.compile(r"<script>(.*?)</script>", re.S)
EMPREINTE = re.compile(r"(<!-- empreinte -->\s*```\s*\n)[0-9a-f]{64}(\s*\n```)")


def lf(texte):
    return texte.replace("\r\n", "\n")


def sha256_b64(texte):
    return base64.b64encode(hashlib.sha256(texte.encode("utf-8")).digest()).decode()


def csp(page):
    scripts = SCRIPT.findall(lf(page))
    if not scripts:
        sys.exit("Aucun script trouvé dans SimpleCaisse.html")
    hachages = " ".join("'sha256-%s'" % sha256_b64(s) for s in scripts)
    return (
        "default-src 'none'; "
        "script-src " + hachages + "; "
        "style-src 'unsafe-inline'; "
        "font-src data:; "
        "connect-src 'none'; "
        "form-action 'none'; "
        "base-uri 'none'"
    )


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    verifier = "--check" in sys.argv
    page = PAGE.read_text(encoding="utf-8", newline="")
    if len(META.findall(page)) != 1:
        sys.exit("Balise CSP introuvable ou en double dans SimpleCaisse.html")
    nouvelle = META.sub(
        '<meta http-equiv="Content-Security-Policy" content="%s">' % csp(page), page)

    empreinte = hashlib.sha256(lf(nouvelle).encode("utf-8")).hexdigest()
    readme = README.read_text(encoding="utf-8", newline="")
    if len(EMPREINTE.findall(readme)) != 1:
        sys.exit("Bloc <!-- empreinte --> introuvable ou en double dans README.md")
    readme_neuf = EMPREINTE.sub(lambda m: m.group(1) + empreinte + m.group(2), readme)

    a_jour = nouvelle == page and readme_neuf == readme
    if verifier:
        print("À jour" if a_jour else "À refaire : python outils/securite.py")
        sys.exit(0 if a_jour else 1)
    PAGE.write_text(nouvelle, encoding="utf-8", newline="")
    README.write_text(readme_neuf, encoding="utf-8", newline="")
    print("CSP et empreinte à jour : " + empreinte)


if __name__ == "__main__":
    main()
