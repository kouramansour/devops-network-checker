# DevOps Network Checker

[![CI - Test et Build Docker](https://github.com/kouramansour/devops-network-checker/actions/workflows/ci.yml/badge.svg)](https://github.com/kouramansour/devops-network-checker/actions/workflows/ci.yml)

Outil léger en Python permettant de contrôler automatiquement la disponibilité TCP et la latence d'équipements ou de services réseau à partir d'une configuration externalisée.

## Architecture & Fonctionnalités
## Aperçu de la supervision (Grafana) <img width="1079" height="807" alt="image" src="https://github.com/user-attachments/assets/7683b8f1-0983-45ac-9002-ae28d2b9369e" />
- **Sonde Python (`check_reseau.py`) :** Vérification de connectivité TCP multi-cibles avec mesure de latence en millisecondes et configuration JSON externalisée (`cibles.json`).
- **Conteneurisation sécurisée (`Dockerfile`) :** Image légère `python:3.12-alpine` exécutée avec un utilisateur dédié sans privilèges (`appuser`).
- **Intégration continue (`.github/workflows/ci.yml`) :** Tests automatisés et validation du build Docker via GitHub Actions à chaque commit.
- **Orchestration Kubernetes (`kubernetes/cronjob.yaml`) :** Déploiement sous forme de `CronJob` planifié avec contraintes de sécurité (`runAsNonRoot`) et limites de ressources CPU/RAM.

## Utilisation rapide

### Déploiement sur Kubernetes (k3s / K8s)
```bash
kubectl apply -f kubernetes/cronjob.yaml
```

### Exécution locale avec Docker
```bash
docker build -t devops-network-checker:1.1 .
docker run --rm devops-network-checker:1.1
```

## Feuille de route du projet
- [x] Script Python de contrôle réseau + configuration JSON
- [x] Conteneurisation sécurisée avec Docker (`Dockerfile` non-root)
- [x] Automatisation des tests et du build via pipeline CI/CD (GitHub Actions)
- [x] Orchestration et exécution planifiée sur Kubernetes (`CronJob`)
- [x] Automatisation du déploiement (Ansible / Terraform) et observabilité (Prometheus / Grafana)
