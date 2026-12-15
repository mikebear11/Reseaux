# Étiquettes en SVG

Converties le 15/12/2026 à partir des PDF du Drive
(`ETIQUETTE & DESIGN > Etiquettes > Etiquettes Sulauze`, version la plus
récente de chaque étiquette). Chaque SVG est rogné au format fini (TrimBox du
PDF), sans traits de coupe.

## Deux fichiers par étiquette

- `nom.svg` : **fidèle**. Textes, logos et formes en vecteurs ; les
  illustrations restent les images d'origine du PDF. C'est la version de
  référence.
- `nom-vecto.svg` : **tout-vecteur**. Les images intégrées sont redessinées
  en vecteurs (vtracer). Elle sert pour agrandir une illustration (affiche,
  kakémono) sans pixellisation. Les dégradés deviennent des bandes de
  couleur et les petits pictos sont moins nets.
  Il n'y en a pas quand le PDF ne contient aucune image (gamme Auzé : déjà
  100 % vectoriel), ni pour Baie du prieuré (collage photo : 40 Mo pour un
  résultat sans intérêt).

## Limites à connaître

- **Pour imprimer, garder le PDF d'origine.** Les SVG sont en RVB (écran),
  les PDF en CMJN. Ne jamais faire imprimer une étiquette à partir d'un SVG.
- **Code-barres** : sur les versions `-vecto`, il est redessiné et peut ne
  plus se scanner. Ne pas le réutiliser.
- `donald-juice.svg` est lourd à afficher (environ 15 s dans Chromium).
- Les deux Supernova sont passées par Ghostscript (conversion en RVB avec
  gestion des couleurs) puis par MuPDF : la conversion directe produisait
  8 500 masques de transparence et faisait planter le navigateur.

## Contrôle fait

Chaque SVG a été affiché dans Chromium et comparé au rendu du PDF (Poppler)
au même format : aucune différence visible (voir `apercus/`).

## Pas encore converties

- `Oh Boy` et `Hoppy Quest` : PDF de plus de 10 Mo, au-delà de ce que le
  connecteur Drive peut télécharger.
- `Etiquettes Salcetum` et `A Façon` : pas traitées, à confirmer.

## Refaire ou ajouter une étiquette

```bash
python3 outils/etq2svg.py etiquette.pdf visuels/etiquettes/permanente nom          # Cairo (par défaut)
python3 outils/etq2svg.py etiquette.pdf visuels/etiquettes/ephemere nom gs-mutool  # si Cairo est trop lourd
```

Besoins : poppler-utils, `pip install vtracer pillow` ; pour `gs-mutool` :
ghostscript et mupdf-tools.
