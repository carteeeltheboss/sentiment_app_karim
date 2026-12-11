# TP6 · Conteneuriser l’API avec Docker Compose

[Compte rendu détaillé](RAPPORT_TP6_TP7.pdf) · Version Git locale tp6

| Mesure | Résultat |
| --- | --- |
| Contexte naïf | 599.71kB |
| Contexte avec exclusions | 33.66kB |
| Images v1, v2 et v3 sur disque | 712MB, 562MB, 579MB |
| v1 en cache / après modification de l’API | 1.79 s / 39.92 s |
| v2 à froid / après modification de l’API / après modification des dépendances | 36.75 s / 2.52 s / 34.99 s |
| Tests de l’API et du déploiement | 25 réussis |
| Recette Docker Compose | 9 vérifications réussies sur 9 |

L’API et Streamlit sont sains. Le test HTTP a renvoyé les deux classes attendues et a refusé un avis vide avec le code 422. Le processus de l’API utilise l’UID 10001.

- Modèle absent. api : exited, ui : created. FileNotFoundError sur le modèle absent.
- Niveau de journalisation. Conteneur recréé, niveau warning, accès GET /health journalisé : False, puis info après rétablissement.
- MLflow. Absent par défaut, HTTP 200 avec tracking, volume présent après down : True.
