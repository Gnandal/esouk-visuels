# Template e-souk (visuels 1080 × 1350)

Générateur des visuels du calendrier : HTML rendu en PNG avec Playwright et Chrome.

- `build.py` : définition des visuels (grille bons plans, couverture vidéo, carrousels, fêtes). Chaque `add(nom, thème, html)` produit `nom.png`.
- `icons.py` : icônes plates aux couleurs de la marque.
- `assets/` : logo e-souk (fonds clair, bleu, nuit) et illustration de carte.

Couleurs : bleu #2563EB, citron #A3E635, nuit #0F172A, fond #F8FAFC. Police : Poppins (300, 400, 500, 700).

Usage : `cd template && python3 build.py ../visuels [nom-du-visuel ...]`
Nommage : `AAAA-MM-JJ_NN-visuel.png` ou `AAAA-MM-JJ_NN-carrousel-K.png`.
