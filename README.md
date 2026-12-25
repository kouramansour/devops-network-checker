# DevOps Network Checker

[![CI - Test et Build Docker](https://github.com/kouramansour/devops-network-checker/actions/workflows/ci.yml/badge.svg)](https://github.com/kouramansour/devops-network-checker/actions/workflows/ci.yml)

Outil léger en Python permettant de contrôler automatiquement la disponibilité TCP et la latence d'équipements ou de services réseau à partir d'une configuration externalisée.

## Fonctionnalités
- Vérification de connectivité TCP multi-cibles avec mesure de latence en millisecondes
- Séparation du code et des données via un fichier de configuration `cibles.json`
- Exécution portable via conteneur Docker (`python:3.12-alpine`)
- Intégration continue automatisée avec GitHub Actions

## Utilisation rapide

### Avec Docker (Recommandé)
```bash
docker build -t devops-network-checker:1.0 .
docker run --rm devops-network-checker:1.0
```

### En local avec Python
```bash
python3 check_reseau.py
```

## Feuille de route du projet
- [x] Script Python de contrôle réseau + configuration JSON
- [x] Conteneurisation avec Docker (`Dockerfile`)
- [x] Automatisation des tests et du build via pipeline CI/CD (GitHub Actions)
- [ ] Déploiement et supervision (Prometheus / Grafana)
