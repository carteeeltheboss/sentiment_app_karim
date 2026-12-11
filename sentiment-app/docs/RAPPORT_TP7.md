# TP7 · Interroger le cours avec un RAG local

[Compte rendu détaillé](RAPPORT_TP6_TP7.pdf) · Version Git locale tp7

| Mesure | Résultat |
| --- | --- |
| Prérequis | 7 vérifications réussies sur 7 |
| Modèles | Qwen 2.5 3B via Ollama et Granite 107M multilingue |
| Index | 139 passages, dont 12 tronqués |
| Après réingestion | 139 passages |
| Rappel à 4 | 100% |
| Seuil de similarité | 0.55 |
| Exactitude des citations | 70% |
| Fidélité par mots-clés | 70% |
| Abstention hors corpus | 100% |
| Citations rejetées | 6 |
| Suite complète | 41 tests réussis |

L’API locale sur le port 8001 expose l’analyse de sentiment et les routes RAG. À la question sur la taille maximale d’un chunk, elle a répondu 150 mots en citant le tableau des paramètres du chapitre 4. La question sur la capitale de l’Australie a obtenu une abstention.

Le nettoyage a retiré le commentaire HTML du document de contrôle. La génération sur corpus altéré n’a pas été mesurée.
