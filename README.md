# DevOps Network Checker

Outil léger en Python permettant de contrôler automatiquement la disponibilité TCP et la latence d'équipements ou de services réseau à partir d'une configuration externalisée.

## Fonctionnalités
- Vérification de connectivité TCP multi-cibles avec mesure de latence en millisecondes
- Séparation du code et des données via un fichier de configuration `cibles.json`
- Gestion des timeouts et des erreurs de connexion

## Utilisation
```bash
python3 check_reseau.py
```

## Roadmap du projet
- [x] Script Python de contrôle réseau + configuration JSON
- [ ] Conteneurisation avec Docker (`Dockerfile`)
- [ ] Automatisation des tests via pipeline CI/CD (GitHub Actions)
- [ ] Déploiement et supervision (Prometheus / Grafana)
