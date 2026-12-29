# Algoplume · site vitrine

Site de présentation d’Algoplume, publié sur [algoplume.fr](https://algoplume.fr). Algoplume est une app mobile qui écrit à la demande une nouvelle de fiction inédite, calibrée sur un temps de lecture.

C’est un site statique en HTML et CSS, sans framework, sans cookie ni traceur. Seules la page de suppression de compte et celle du refus des histoires offertes, générées par l’app, contiennent un script.

## Contenu

- `site/` : le site publié tel quel (pages, `css/site.css`, `images/`, `polices/`, `CNAME`).
- `site/cgu/`, `site/confidentialite/`, `site/mentions-legales/`, `site/suppression-compte/` : les pages légales, générées par l’app et copiées sans retouche.
- `site/assistance/` : la page d’assistance, générée par l’app elle aussi.
- `site/offert/`, `site/offert/opposition/` : l’accueil d’un proche qui a reçu une histoire et le refus des suivantes, générés par l’app et copiés sans retouche.
- `outils/images.py` : produit les images WebP et les favicons à partir des visuels sources, qui restent hors du dépôt.
- `.github/workflows/deploy-pages.yml` : publication sur GitHub Pages à chaque push sur `main`.

## Voir en local

```sh
cd site
python3 -m http.server 8000   # http://localhost:8000
```

## Refaire les images

Prérequis : Python 3 et Pillow.

```sh
python3 outils/images.py <illustration.png> <icone.png> site/images
```

## Publier

Chaque push sur `main` publie le dossier `site/`. Dans les réglages du dépôt, Pages doit avoir « GitHub Actions » comme source et `algoplume.fr` comme domaine personnalisé.
