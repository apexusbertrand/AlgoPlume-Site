# Algoplume · site vitrine

Site statique de présentation d’Algoplume (algoplume.fr), publié sur GitHub Pages depuis `site/`.

## Règles

1. Dépôt public : rien de confidentiel (cahier des charges, emails, données, décisions internes, chiffres non publiés, identifiants).
2. Aucune ressource externe : pas de CDN, pas de Google Fonts, pas d’iframe, pas d’image distante. Tout est servi par le site.
3. Aucun traceur, aucun cookie, aucune mesure d’audience. Pas de JavaScript sauf nécessité réelle ; jamais de script en ligne. Chaque page garde sa balise meta Content-Security-Policy (`default-src 'self'`, `script-src 'none'`). Seule exception : les pages légales copiées de l’app (règle 8), qui portent leur propre politique.
4. Polices auto-hébergées sous licence OFL, dans `site/polices/` : Literata (titres, citations) et Atkinson Hyperlegible Next (interface, texte courant).
5. Palette, thème sombre uniquement : fond #11162E, surface #1B2347, surface haute #232D58, filets #3A4578, contours #6F78A6, texte #F2EADB, texte secondaire #B7BBD4, or #E8B04A (appuyé #CF9A38, texte #11162E dessus), erreur #FF8A80, succès #7FD4A6. Tout texte au-dessus de 5,3:1 de contraste.
6. Images en WebP optimisé avec `srcset`, produites par `outils/images.py` ; jamais de PNG source brut dans `site/`.
7. Textes en français simple et concret, typographie française (« », espaces fines insécables avant ; : ! ?, apostrophe ’). N’inventer aucune fonction, aucun chiffre, aucun avis, aucun prix.
8. Les pages légales (`site/cgu/`, `site/confidentialite/`, `site/mentions-legales/`, `site/suppression-compte/`), la page d’assistance (`site/assistance/`) et celles de l’histoire offerte (`site/offert/`, `site/offert/opposition/`) sont générées par l’app (`npm run site` dans `apps/mobile/` du dépôt de l’app) et copiées telles quelles : ni retouche, ni script, ni police externe. Leur politique de sécurité n’autorise que leur propre style, et pour `/suppression-compte` et `/offert/opposition` leur script (empreinte SHA-256) et les appels au projet Supabase. Google Play renvoie vers `/suppression-compte`, l’App Store vers `/assistance`, les emails d’histoire offerte vers `/offert`, `/offert/opposition` et `images/apple-touch-icon.png` : ne pas les déplacer.
9. Accessibilité : focus visible, textes alternatifs, titres hiérarchisés, cibles tactiles de 44 px, du mobile (390 px) au bureau (1440 px), animations coupées par `prefers-reduced-motion`.
10. Commits en français : `LOT-<lettre>: ...` pour un travail sans story.
