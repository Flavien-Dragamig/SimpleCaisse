# SimpleCaisse, micro-mission en cours

## Objectif
Outil web mono-fichier de suivi de caisse pour activités associatives : comptage guidé
coupure par coupure, navigation au pavé numérique, suivi des encaissements pendant
l'événement, réconciliation en fin d'événement.

## État
- [x] `SimpleCaisse.html` autonome (plus un `index.html` de redirection pour
      l'hébergement à la racine), zéro dépendance réseau : polices (Bricolage
      Grotesque, IBM Plex Sans, IBM Plex Mono, subsets latin woff2 base64) et
      bibliothèque QR (qrcode-generator 1.4.4, MIT) intégrées dans la page.
      Ouvrable par double-clic ou déposable sur n'importe quel serveur statique.
- [x] Accueil : deux entrées, **Simple comptage** (`S`, rien n'est enregistré) et
      **Suivi d'événement** (`E`), puis la liste des événements enregistrés.
- [x] Événement : tableau de bord en trois étapes numérotées, fond de caisse (`F`),
      encaissements (`P`), clôture (`C`). Nom, date et lien de paiement modifiables
      (`M`). `Échap` revient à la liste, y compris depuis un champ de saisie.
- [x] Encaissements : client, quoi, montant, moyen (espèces, carte, chèque,
      HelloAsso, autre). Montant négatif = sortie de caisse. Autocomplétion sur les
      clients et les libellés déjà saisis, ventilation par moyen, suppression ligne
      à ligne.
- [x] Affichette QR (`Q`) vers la page de paiement en ligne (HelloAsso ou autre),
      plein écran et imprimable pour être posée sur la table.
- [x] Comptage : 15 écrans, un par coupure. Billets et pièces dessinés en SVG à
      l'échelle des dimensions réelles (160 × 82 mm pour un 500, 16,25 mm pour un
      centime), avec cannelures, fleur espagnole de la 20 cent et bimétal. Le
      visuel parle seul : ni étiquette « billets de », ni cote en millimètres.
- [x] Clavier : `0-9`, `Entrée` valide et enchaîne, `⌫` corrige, `↑`/`↓` navigue,
      `Échap` ouvre le bilan. Depuis le bilan : `Entrée` valide, `P` encaissements,
      `C` clôture, `R` reprendre. Pavé tactile à l'écran pour tablette.
- [x] Réconciliation : fond d'ouverture + encaissements espèces - sorties = espèces
      attendues, comparées aux espèces comptées, écart qualifié (juste, excédent,
      manquant). En regard : encaissements tous moyens, part hors espèces, dépenses,
      résultat net, montant à déposer en banque.
- [x] Export CSV de l'événement complet (fond de caisse, opérations, clôture,
      réconciliation), séparateur point-virgule et virgule décimale, BOM UTF-8 :
      s'ouvre directement dans un tableur français.
- [x] Stockage `localStorage` (clé `fdc.events.v1`, migration depuis
      `fdc.sessions.v1`), impression avec cases de visa, copie tableur.
- [x] Thèmes clair et sombre, responsive. Aucun glyphe hors subset latin dans
      l'interface (les touches sont écrites en toutes lettres).

## Vérifications faites
Contrôle visuel fait par captures Chromium headless : accueil, tableau de bord,
tableau des encaissements (largeurs de colonnes calibrées sur HelloAsso), écran de
comptage en clair et en sombre, bilan de comptage, réconciliation, affichette QR,
planche des 15 coupures. Contenu du CSV vérifié par extraction du DOM. Syntaxe JS
validée (`node --check`).

## Publication
- Dépôt public : https://github.com/Flavien-Dragamig/SimpleCaisse, licence MIT
  (LICENSE au texte strict, composants tiers dans NOTICE.md).
- En ligne : https://flavien-dragamig.github.io/SimpleCaisse/ (GitHub Pages, branche
  `main` à la racine, `index.html` de redirection vers `SimpleCaisse.html`).
- Section « À propos » dans la page et README avec le tableau des composants embarqués,
  liens vers dragamig.fr et le profil LinkedIn.
- Courriel de prise de contact avec HelloAsso rédigé : `docs/mail-helloasso.md`,
  reste à envoyer via leur formulaire de contact, adresse produit inconnue.
- Veille concurrentielle faite : rien ne réunit comptage, encaissements et
  réconciliation. Ne pas mettre en avant la calculette de coupures, banale.

Exemple intégré à la page (`seedDemo`) : « Événement exemple », données neutres, sans
nom de personne ni d'événement réel. Les captures du README montrent un « Marché de
Noël » anonymisé, généré dans une copie de travail où l'exemple est remplacé (date
fixée au 12/12/2026), CSP retirée pour la capture.

Navigateurs testés : Chrome et Firefox (confirmé par Flavien le 26/11/2026).
Safari et Edge non testés, le README ne les cite pas.

## Sécurité
- CSP en `<meta>` en tête de `SimpleCaisse.html` : `default-src 'none'`, scripts
  autorisés par empreinte SHA-256 (pas de `'unsafe-inline'` pour les scripts),
  `connect-src 'none'`, `form-action 'none'`, `base-uri 'none'`, polices en `data:`.
  `index.html` a sa propre CSP minimale.
- **Après toute modification de `SimpleCaisse.html` : `python outils/securite.py`.**
  Le script recalcule les empreintes des scripts dans la CSP et l'empreinte SHA-256
  du fichier affichée dans le README (calculées en fins de ligne LF, comme dans le
  dépôt). Sans ça, la page ne s'exécute plus (scripts refusés). `--check` vérifie
  seulement.
- qrcode-generator vérifié le 26/11/2026 : la ligne 774 est identique octet pour
  octet au `qrcode.min.js` 1.4.4 de cdnjs (SRI sha512-ZDSPMa/JM1D+…), et donne des
  sorties identiques au `qrcode.js` + `qrcode_UTF8.js` de l'archive npm officielle
  (intégrité sha512 vérifiée) sur 28 cas de test.
- Testé dans Chromium avec la CSP : redirection `index.html`, polices, saisie,
  QR, comptage, clôture, contenu de l'export CSV. Aucune violation CSP hors tests
  volontaires (`fetch` bloqué). Téléchargement réel du CSV et impression non
  rejoués.

## Suite (raffinage)
- Points ouverts : export CSV fichier, plusieurs caisses en parallèle sur un même
  événement, verrouillage d'un événement clôturé, hébergement (GitHub Pages ?).
