"""Produit les images du site à partir des deux visuels sources d'Algoplume.

Les sources (PNG de 1024 × 1536 et de 512 × 512) restent hors du dépôt : seules les images
optimisées sont publiées.

    python3 outils/images.py <illustration.png> <icone.png> <dossier de sortie>

Sortie : automate-{480,768,1024}.webp, icone-{64,128}.webp, favicon-32.png,
apple-touch-icon.png (180 px), icone-512.png et partage.jpg (1200 × 630, aperçu de lien).
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw

LARGEURS_ILLUSTRATION = (480, 768, 1024)
QUALITE_WEBP = 80


def reduire(image: Image.Image, largeur: int) -> Image.Image:
    if largeur == image.width:
        return image
    hauteur = round(image.height * largeur / image.width)
    return image.resize((largeur, hauteur), Image.LANCZOS)


def coins_arrondis(image: Image.Image, rayon: int) -> Image.Image:
    masque = Image.new("L", image.size, 0)
    ImageDraw.Draw(masque).rounded_rectangle((0, 0, image.width - 1, image.height - 1), rayon, fill=255)
    resultat = image.convert("RGBA")
    resultat.putalpha(masque)
    return resultat


def main() -> None:
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    illustration = Image.open(sys.argv[1]).convert("RGB")
    icone = Image.open(sys.argv[2]).convert("RGB")
    sortie = Path(sys.argv[3])
    sortie.mkdir(parents=True, exist_ok=True)

    for largeur in LARGEURS_ILLUSTRATION:
        reduire(illustration, largeur).save(sortie / f"automate-{largeur}.webp", "WEBP", quality=QUALITE_WEBP, method=6)

    for taille in (64, 128):
        icone.resize((taille, taille), Image.LANCZOS).save(sortie / f"icone-{taille}.webp", "WEBP", quality=85, method=6)

    coins_arrondis(icone.resize((32, 32), Image.LANCZOS), 6).save(sortie / "favicon-32.png", optimize=True)
    # iOS arrondit lui-même les coins : l'icône reste carrée et opaque.
    icone.resize((180, 180), Image.LANCZOS).save(sortie / "apple-touch-icon.png", optimize=True)
    icone.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(
        sortie / "icone-512.png", optimize=True
    )

    # Aperçu de lien : bandeau centré sur le visage, la plume et la bougie.
    haut = 330
    bandeau = illustration.crop((0, haut, illustration.width, haut + round(illustration.width * 630 / 1200)))
    bandeau.resize((1200, 630), Image.LANCZOS).save(sortie / "partage.jpg", "JPEG", quality=82, optimize=True, progressive=True)

    for fichier in sorted(sortie.iterdir()):
        print(f"{fichier.name:24} {fichier.stat().st_size / 1024:7.1f} Ko")


if __name__ == "__main__":
    main()
