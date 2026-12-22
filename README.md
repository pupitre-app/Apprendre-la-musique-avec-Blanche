# Apprendre la musique avec Blanche

Jeu musical pour les enfants de 4 à 6 ans et plus : Blanche la licorne doit libérer une forêt gelée.
L'enfant écoute un rythme, puis le refrappe sur l'étoile magique. Une voix présente chaque nouvelle note
(noire, blanche, deux croches, soupir) et explique à l'enfant ce qui n'allait pas.

Créé par un professeur de formation musicale.

## Jouer

Ouvrir `index.html` dans un navigateur. Pour l'avoir en ligne, activer GitHub Pages
(Settings → Pages → branche `main`, dossier `/`).

## Progression

- 4 ans : 3 chapitres de 10 exercices (noires, puis la blanche, puis les deux croches), très permissifs
- 5 ans : 10 exercices, tout mélangé, sans soupir
- 6 ans et + : 10 exercices avec le soupir, plus exigeants

L'enfant choisit son âge à la première visite, puis les chapitres s'enchaînent tout seuls.

## Voix

`studio.html` (lien « Studio voix (adulte) » sur l'écran d'accueil) permet d'enregistrer chaque phrase du jeu avec sa propre voix : les enregistrements servent tout de suite sur l'appareil et s'exportent en zip pour être ajoutés au dossier `voix/`.

## Crédits

Sons d'instruments : FluidR3 GM SoundFont (Frank Wen), licence Creative Commons Attribution 3.0,
via [midi-js-soundfonts](https://github.com/gleitz/midi-js-soundfonts) (Benjamin Gleitzman).
Export zip : [JSZip](https://stuk.github.io/jszip/) (licence MIT).

## Voix
Les phrases dites par Blanche sont générées par [Piper](https://github.com/rhasspy/piper) (logiciel libre) avec la voix
**fr_FR-siwis-medium**, entraînée sur la *SIWIS French Speech Synthesis Database* (Honnet, Lazaridis, Garner, Yamagishi),
sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). La génération se fait automatiquement sur GitHub
(onglet Actions, « Voix de Blanche ») dès que `voix/phrases.csv` change.
