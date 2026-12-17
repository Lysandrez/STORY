# Story du jour Kora Lab : la charte

## Format
- Image JPG 1080 x 1920, une seule par jour.
- Zone sûre : rien d'important dans les 250 px du haut ni les 180 px du bas (barre Insta, réponse). Utilise la classe `.safe` de brand.css pour le contenu ; l'appel à l'action peut descendre sous `.safe` (voir l'exemple).
- Lisible en 3 secondes : un titre fort (80 à 110 px), 1 visuel, 3 ou 4 points courts maximum, 1 appel à l'action. 35 mots maximum sur l'image.

## DA (nouvelle DA, logo flacon)
- Couleurs : prune #3A1533 (textes, blocs forts), prune douce #7A3A6A (mot clé en italique), rose goutte #F08AA6 (accent, mots de l'appel à l'action), rose clair #F7C6D4, lavande #D8BEE8, lavande foncée #B79BD0, blanc rosé #FBF3F5 (fond par défaut).
- Polices : Plus Jakarta Sans 800 pour les titres (un mot clé en italique, couleur prune douce), Inter pour le reste. Elles sont dans fonts/ et déclarées dans brand.css. N'utilise jamais Google Fonts (bloqué) ni une autre police.
- Logo : logo-plat.svg (version à plat, sans effet de lumière 3D). Toujours la pastille `.marque` en haut (logo + « kora**lab** »).
- Interdits : jaune, vert, sable/kraft, fond anthracite + orange (ancienne DA), dégradés violets criards, emoji, photos prises sur le web.
- Varie la composition d'un jour à l'autre : fond prune profond (comme l'exemple), ou fond blanc rosé lumineux avec halos lavande et rose, ou fond lavande ; toujours avec profondeur et grain ; visuel dessiné en HTML/CSS/SVG (téléphone, fiche Google, bio Insta, agenda, avant/après, check-list, chiffre géant…).

## Niveau de finition (obligatoire)
Lysandre a refusé une première version jugée « faite sur Paint » : fond plat, cartes blanches alignées, téléphone dessiné en simple rectangle. Le niveau attendu est celui de exemple-probleme.html, au minimum :
- Un fond avec de la profondeur : dégradés radiaux superposés (prune, prune douce, rose, lavande) + grain léger (filtre feTurbulence en overlay). Jamais un aplat seul.
- Des objets en volume façon pâte / 3D douce : sphères ou pilules avec dégradé radial, reflet blanc et ombre portée. 2 ou 3, de tailles différentes, qui débordent parfois du cadre.
- Un visuel réaliste et détaillé : un vrai téléphone (cadre dégradé, Dynamic Island, barre d'état), une vraie bio Insta, une vraie fiche Google, un vrai agenda… avec du faux contenu crédible dedans, incliné, avec une grosse ombre.
- Des annotations soignées (pastilles numérotées rose qui reprennent les points) plutôt que des listes de cartes.
- Un titre énorme (100 à 120 px), mot clé en italique rose ; une petite surligne (kicker) au-dessus.
- Un appel à l'action en forme d'élément d'interface (bulle de DM, bouton, sticker), avec le logo.
- Ombres douces et généreuses, coins très arrondis, rien qui touche un bord par erreur, rien qui se chevauche sauf volontairement.
- Lisibilité (demandé par Lysandre) : aucun texte hors visuel sous 30 px ; titres d'annotations 36-40 px gras, sous-textes 28-30 px ; textes courts (2-3 mots par ligne) pour ne jamais passer sous le visuel. Seul le faux contenu DANS le téléphone ou la fiche peut être minuscule, car c'est le décor.
- Appel à l'action bien aéré : séparé du visuel par au moins 120 px de vide, placé bas (vers 1590-1730 px du haut, comme l'exemple), jamais collé au téléphone.
Avant de valider, demande-toi : « est-ce que ça ressemble à une story d'une agence de design ? ». Si non, recommence.

## Varier sans baisser le niveau
Deux modèles de référence, aussi réussis mais différents : exemple-probleme.html (fond prune sombre, téléphone incliné, annotations sur les côtés, bulle de DM blanche) et exemple-aide.html (fond clair lumineux, carte de profil Insta, légende en pastilles sous le titre, bloc prune en bas). Chaque story doit être au même niveau mais ne pas ressembler à celle de la veille ni à l'avant-veille. Change au moins 3 de ces éléments d'un jour à l'autre :
- le fond (prune sombre / blanc rosé lumineux / lavande / prune douce) ;
- le visuel central (téléphone avec site, profil Insta, fiche Google avec étoiles, agenda de réservation, écran de résultats Google, notification de message, avant/après côte à côte, chiffre géant, check-list cochée, conversation DM…) ;
- la place du titre (haut, milieu, bas) et son angle (affirmation, question, chiffre) ;
- les objets en volume (sphères, pilules, anneaux, gouttes, formes du logo) et leur position ;
- la forme de l'appel à l'action (bulle de DM, bloc plein, sticker question Insta, bouton) ;
- la façon d'annoter (pastilles sur le visuel, légende en pastilles, flèches dessinées, surlignage).
Note dans stories.json le champ `look` (ex. « prune sombre · téléphone · annotations côtés · bulle DM ») pour pouvoir comparer avec les jours précédents.

## Contenu
- Cible : femmes indépendantes 35-60 ans, surtout naturopathes et sophrologues (parfois réflexologues, hypnothérapeutes, coachs, créatrices).
- Tutoiement. Personnalité : « le gars qui dit les vérités qui piquent », mais utile.
- Alterne deux types :
  - probleme : accuser directement un élément qui lui fait perdre des clientes (« Ta bio fait fuir tes clientes », « Ton site… », « Ton Insta sans ton visage… »), puis le pourquoi en 3-4 points.
  - aide : une astuce concrète qu'elle peut appliquer aujourd'hui (3 étapes, un avant/après, une check-list).
- Appel à l'action à la fin, varié : « Écris « SITE » / « BIO » / « MAQUETTE » en DM », « Réponds à cette story », maquette gratuite. Jamais de prix, jamais de lien.
- N'invente aucun chiffre, aucune cliente, aucun témoignage.
