# SimpleCaisse

La caisse d'un événement associatif, du fond de caisse au comptage de fin de journée.
Buvette, brocante, loto, kermesse, marché de Noël.

Une seule page HTML, pour tout appareil doté d'un navigateur à jour : tablette, téléphone,
vieux PC, Mac ou Linux. Testée sur Chrome et Firefox. Aucun compte, aucune installation,
aucune connexion, rien ne sort de l'appareil.

![Tableau de bord d'un marché de Noël : fond de caisse, encaissements, clôture](docs/apercu-evenement.png)

*Le tableau de bord d'un événement, ici un marché de Noël. En haut, les trois étapes de la journée : fond de caisse, encaissements, clôture. En dessous, chaque encaissement avec son moyen de paiement ; l'achat de brioches, en rouge, est une sortie de caisse.*

## Utilisation

Téléchargez [`SimpleCaisse.html`](SimpleCaisse.html) (bouton **Download raw file** en haut
à droite du fichier) et ouvrez-le dans un navigateur. C'est tout : pas d'installation, pas de
compte. Le fichier se garde sur le bureau, se transmet par courriel ou sur une clé USB, et se
dépose tel quel sur n'importe quel hébergement statique. Un `index.html` de redirection est
fourni pour l'usage à la racine d'un domaine ou sur GitHub Pages.

Deux entrées :

- **Simple comptage** : compter les billets et les pièces, obtenir le total. Rien n'est enregistré.
- **Suivi d'événement** : fond de caisse, encaissements au fil de l'activité, clôture, réconciliation.

## Ce que ça fait

**Réconciliation de fin d'événement.** C'est le cœur de l'outil. Le fond de caisse, plus
les encaissements en espèces, moins les sorties, donne les espèces attendues, comparées
aux espèces réellement comptées. L'écart est qualifié (caisse juste, excédent, manquant), avec en
regard le chiffre d'affaires tous moyens, les dépenses et le montant à déposer en banque.
La billetterie en ligne vous dit ce qui a été vendu sur internet ; elle ne vous dit pas
si la caisse tombe juste. C'est ce chaînon que SimpleCaisse ajoute.

**Justificatif signé.** Impression avec cases de visa (comptée par, vérifiée par) et export
CSV, prêt à ouvrir dans un tableur français : l'événement complet, ou le seul comptage quand
on ne fait qu'un comptage simple. De quoi archiver la recette d'une buvette et la présenter
au trésorier ou en assemblée générale.

**Encaissements au fil de l'activité.** Client, objet, montant, moyen de paiement (espèces,
carte, chèque, HelloAsso, autre). Un montant négatif compte comme une sortie de caisse. Les
noms et libellés déjà saisis sont proposés à la frappe suivante.

**Comptage guidé.** Une coupure par écran, du billet de 500 au centime. Chaque billet et
chaque pièce est dessiné d'après ses proportions réelles, pour aider à reconnaître la
coupure d'un coup d'œil. On tape le nombre, `Entrée` valide et passe à la suivante, le
total se fait seul. L'écran est pensé pour qu'un bénévole qui découvre l'outil puisse compter sa caisse sans
formation.

**Paiement en ligne.** Un lien de billetterie ou de paiement (HelloAsso ou autre) par
événement, affichable en QR code plein écran à poser sur la table, imprimable en affichette.

![Comptage des billets de 20 € : 7 billets, soit 140 €](docs/apercu-comptage.png)

*Le comptage guidé, une coupure par écran : ici les billets de 20 €, cinquième coupure sur quinze. On tape le nombre de billets, le montant se calcule, `Entrée` passe à la coupure suivante.*

## Raccourcis clavier

Tout se fait au clavier ou au pavé numérique, sans lâcher le comptage pour la souris.

| Écran | Touches |
|---|---|
| Accueil | `E` suivi d'événement · `S` simple comptage · flèches pour parcourir la liste |
| Événement | `P` saisir un encaissement · `F` fond de caisse · `C` clôturer · `M` modifier · `Q` QR de paiement · `Échap` retour |
| Comptage | `0` à `9` · `Entrée` valide et enchaîne · `Retour arrière` corrige · flèches pour naviguer · `Échap` voir le total |
| Bilan | `Entrée` valider · `P` encaissements · `C` clôture · `R` reprendre le comptage |

Un pavé numérique est également affiché à l'écran pour l'usage sur tablette.

## Vos données

Tout reste dans le navigateur de l'appareil (`localStorage`). Rien n'est envoyé nulle part,
il n'y a ni serveur ni statistiques. Effacer les données du site efface les événements :
exportez le CSV pour conserver une trace.

## Sécurité

**Rien ne sort de la page, et ce n'est pas qu'une promesse : c'est le navigateur qui
l'impose.** En tête de `SimpleCaisse.html`, une règle de sécurité (Content Security Policy)
interdit à la page toute connexion réseau et tout envoi de formulaire. Elle n'autorise que
les deux scripts de la page, identifiés par leur empreinte : un script glissé dans la page
sans toucher à cette règle est refusé par le navigateur. Et une copie dont on aurait
modifié la règle ou le code se repère à son empreinte, ci-dessous.

- **Rien à installer.** Une page HTML n'a accès ni aux fichiers de l'ordinateur ni au
  système. Elle tourne dans le navigateur, comme n'importe quel site.
- **Code lisible.** Pas d'exécutable, pas de code compilé : tout le fichier s'ouvre dans un
  éditeur de texte, et chaque modification est visible dans l'historique de ce dépôt.
- **Bibliothèque QR vérifiée.** Le code de qrcode-generator intégré est identique, octet pour
  octet, au `qrcode.min.js` 1.4.4 publié par cdnjs, et produit exactement les mêmes QR codes
  que le code source officiel publié sur npm.

**Vérifier qu'une copie n'a pas été modifiée.** Un fichier reçu par courriel ou sur une clé
USB peut avoir été retouché en route. Son empreinte SHA-256 doit être :

<!-- empreinte -->
```
be225abe308a4308b605cd47c42dc5e041bf3e414822455ff03ed9667b2c959c
```

Sous Windows, dans PowerShell, dans le dossier du fichier :

```powershell
(Get-FileHash SimpleCaisse.html).Hash.ToLower()
```

Sous macOS ou Linux : `shasum -a 256 SimpleCaisse.html`. L'empreinte vaut pour la version
actuelle de ce dépôt ; un fichier plus ancien en a une autre, consultable dans l'historique.

## Sous le capot

Un fichier de 316 ko, `SimpleCaisse.html`, sans build, sans installation, sans cadriciel. Le
code de l'application est du HTML, du CSS et du JavaScript sans dépendance, écrit avec
Claude Code, l'assistant de programmation d'Anthropic. Tout le reste est embarqué dans le
fichier, ce qui permet à la page de fonctionner à l'identique sans
connexion : aucune requête réseau n'est émise à l'ouverture ni pendant l'usage.

### Composants intégrés

| Composant | Rôle | Licence |
|---|---|---|
| [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) 1.4.4, Kazuhiko Arase | Génération des QR codes de paiement | MIT |
| [Bricolage Grotesque](https://fonts.google.com/specimen/Bricolage+Grotesque), Mathieu Triay | Titres et chiffres des coupures | SIL OFL 1.1 |
| [IBM Plex Sans](https://fonts.google.com/specimen/IBM+Plex+Sans), IBM | Texte de l'interface | SIL OFL 1.1 |
| [IBM Plex Mono](https://fonts.google.com/specimen/IBM+Plex+Mono), IBM | Montants et colonnes chiffrées | SIL OFL 1.1 |

Les polices sont incluses en woff2 base64, restreintes au sous-ensemble latin. Les billets,
les pièces et les QR codes sont dessinés en SVG par la page, sans image externe.

Pour modifier la page : après chaque changement de `SimpleCaisse.html`, lancez
`python outils/securite.py`. Il met à jour les empreintes des scripts dans la règle de
sécurité, sans quoi le navigateur refuse d'exécuter la page, et l'empreinte du fichier
indiquée plus haut.

## Licence

MIT, voir [LICENSE](LICENSE). Réutilisation, modification et usage commercial libres,
en conservant la mention de copyright. Les licences des composants embarqués sont
rappelées dans [NOTICE.md](NOTICE.md).

---

[Studio Dragamig](https://www.dragamig.fr), [Flavien Mauny](https://www.linkedin.com/in/flavienmauny/).
Développé avec l'aide de Claude Code d'Anthropic.
