# Plan de déploiement – AmbuLink (ING-06)

Maram Rabeh

## Contexte

L'application doit gérer plus de 500 ambulances. Si chaque ambulance envoie sa position toutes les 5 secondes, ça fait environ 100 requêtes par seconde, et peut-être plus quand il y a un gros accident. Comme c'est une application pour les urgences, elle ne doit pas tomber.

## 1. Les environnements

J'utilise 3 environnements séparés, chacun avec sa propre base de données :

- **Dev** : sur mon PC avec docker compose (c'est ce qui est dans le repo).
- **Staging** : un environnement de test qui ressemble à la prod.
- **Prod** : un cluster Kubernetes avec une base PostgreSQL.

Pour passer de l'un à l'autre, j'utilise une pipeline CI/CD (GitLab CI). Elle lance les tests, fait un scan de sécurité (Trivy, SAST), construit l'image Docker et la déploie sur le staging. Si tout marche bien sur le staging, on la déploie en prod. S'il y a un problème en prod, on peut revenir à l'ancienne version.

## 2. La montée en charge

- Je lance plusieurs copies de l'API (au moins 3) sur Kubernetes. Avec l'autoscaling (HPA), Kubernetes ajoute des copies automatiquement quand il y a beaucoup de requêtes.
- J'ajoute du rate limiting pour qu'une ambulance (ou une attaque) ne puisse pas envoyer trop de requêtes et bloquer l'API.
- Pour la base, on peut ajouter une copie en lecture pour l'affichage, pour ne pas surcharger la base principale.

## 3. La supervision

- Prometheus vérifie régulièrement le endpoint `/health` de l'API et récupère les métriques (CPU, mémoire, nombre de requêtes, erreurs).
- Grafana affiche les dashboards et Loki récupère les logs.
- Des alertes sont envoyées à l'équipe si :
  - `/health` ne répond plus ou renvoie une erreur 503 ;
  - l'API devient trop lente ou il y a beaucoup d'erreurs ;
  - une ambulance n'envoie plus sa position depuis 2 minutes ;
  - le disque de la base est presque plein.

## 4. Les sauvegardes

Il faut toujours avoir un backup de la base :

- un backup automatique tous les jours ;
- les backups sont chiffrés et gardés dans un autre endroit que la prod ;
- on garde les backups pendant 30 jours ;
- on teste la restauration une fois par mois pour être sûr que les backups marchent vraiment.