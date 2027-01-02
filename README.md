# Apprendre la musique avec Blanche

Jeu musical pour les enfants de 4 à 6 ans et plus : Blanche la licorne doit libérer une forêt gelée.
L'enfant écoute un rythme écrit en vraies notes, puis le refrappe sur l'étoile magique ; il chante aussi, danse sur la pulsation
et fait l'écho de petites mélodies au micro. Une voix présente chaque nouvelle note et explique à l'enfant ce qui n'allait pas.

Créé par un professeur de formation musicale.

## Jouer

Ouvrir `index.html` dans un navigateur. Pour l'avoir en ligne, activer GitHub Pages
(Settings → Pages → branche `main`, dossier `/`).

## Progression

Alignée sur la méthode de formation musicale « Le Royaume du Silence ». Chaque chapitre compte 15 exercices
qui mélangent rythme, danse sur la pulsation, voix et écho chanté ; l'exigence monte doucement.

- 4 ans (Éveil 1, 3 chapitres) : voix mobile, son tenu, aigu et grave, marcher et s'arrêter, lent et rapide, rythmes imités (noires, deux-croches) en vraies notes sans leur nom
- 5 ans (Éveil 2, 2 chapitres) : petit train, échos de 3 notes, noms d'animaux dits puis frappés (chat, sou-ris)
- 6 ans (Initiation, 2 chapitres) : noire, deux-croches, le silence d'un temps, motifs de 4 puis 8 temps, échos sol-mi-la
- Niveaux 1 à 5 (les lieux de l'année 1) : Village (blanche, quatre doubles, do-ré-mi-fa-sol), Montagne (ronde), Forêt (soupir, demi-pause, pause), Rivière (3 temps, blanche pointée, noire pointée), Château (demi-soupir) ; Niveaux 6 à 8 : défis
- « Adulte » commence au Niveau 1

Un profil par enfant (« Qui joue ? »), chacun avec sa progression et son ami : Blanche la licorne, Braise le dragon ou Plume le pégase.

## Voix

`studio.html` (« Réglages parents » → « Studio voix ») permet d'enregistrer chaque phrase du jeu avec sa propre voix : les enregistrements servent tout de suite sur l'appareil et s'exportent en zip pour être ajoutés au dossier `voix/`.

## Crédits

Sons d'instruments : FluidR3 GM SoundFont (Frank Wen), licence Creative Commons Attribution 3.0,
via [midi-js-soundfonts](https://github.com/gleitz/midi-js-soundfonts) (Benjamin Gleitzman).
Export zip : [JSZip](https://stuk.github.io/jszip/) (licence MIT).

## Voix
Les phrases dites par Blanche sont générées par [Piper](https://github.com/rhasspy/piper) (logiciel libre) avec la voix
**fr_FR-siwis-medium**, entraînée sur la *SIWIS French Speech Synthesis Database* (Honnet, Lazaridis, Garner, Yamagishi),
sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). La génération se fait automatiquement sur GitHub
(onglet Actions, « Voix de Blanche ») dès que `voix/phrases.csv` change.
