# Voix de Blanche

Le jeu cherche ici un fichier mp3 par phrase. Le nom de chaque fichier et son texte sont dans `phrases.csv`
(toutes les phrases du jeu). Tant qu'un fichier manque, le jeu utilise la voix de synthèse de l'appareil pour la phrase
concernée : on peut donc ajouter les fichiers petit à petit.

- Format : mp3, une phrase par fichier, sans blanc au début.
- Nom : exactement celui de la colonne « fichier » (ex. `bonjour.mp3`, `figure-n.mp3`).
- Les noms des figures (`figure-n`, `figure-b`, `figure-cc`, `figure-s`) sont enchaînés par le jeu :
  « Noire… Noire… Deux croches » ; les dire seuls, sur un ton posé.
- Une même voix pour toutes les phrases, chaleureuse et encourageante, débit plutôt lent.
