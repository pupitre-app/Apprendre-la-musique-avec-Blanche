# Voix de Blanche

Le jeu cherche ici un fichier mp3 par phrase. Le nom de chaque fichier et son texte sont dans `phrases.csv`
(toutes les phrases du jeu). Tant qu'un fichier manque, le jeu utilise la voix de synthèse de l'appareil pour la phrase
concernée : on peut donc ajouter les fichiers petit à petit.

- Format : mp3, une phrase par fichier, sans blanc au début.
- Nom : exactement celui de la colonne « fichier » (ex. `bonjour.mp3`, `figure-n.mp3`).
- Toutes les phrases sont déjà générées automatiquement (voix Piper « Siwis ») ; un enregistrement fait dans le
  studio remplace la phrase correspondante sur l'appareil.
- Les syllabes du rythme (`syl-noire`, `syl-deux`, `syl-croches`, `syl-blan`, `syl-cheu`, `syl-chut`…) ne servent que si un
  adulte les enregistre lui-même dans le studio : le jeu les pose alors en mesure sur les notes (« noire, noire, deux-croches »).
  Les dire courtes et nettes, sans blanc.
- Une même voix pour toutes les phrases, chaleureuse et encourageante, débit plutôt lent.
