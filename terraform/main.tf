terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.35"
    }
  }
}

provider "kubernetes" {
  config_path = "/etc/rancher/k3s/k3s.yaml"
}

resource "kubernetes_namespace" "monitoring" {
  metadata {
    name = "network-monitoring"
  }
}

resource "kubernetes_job" "network_probe" {
  metadata {
    name      = "tf-network-checker"
    namespace = kubernetes_namespace.monitoring.metadata[0].name
  }
  spec {
    template {
      metadata {}
      spec {
        security_context {
          run_as_non_root = true
          run_as_user     = 1000
        }
        container {
          name              = "network-checker"
          image             = "devops-network-checker:1.1"
          image_pull_policy = "IfNotPresent"
          resources {
            limits = {
              memory = "64Mi"
              cpu    = "250m"
            }
          }
        }
        restart_policy = "Never"
      }
    }
  }
}
