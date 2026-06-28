# Enterprise DevOps CI/CD Platform

## Overview

Enterprise DevOps CI/CD Platform is a production-style DevOps project that demonstrates the complete software delivery lifecycle using Docker, Kubernetes, Jenkins, GitHub, and AWS.

The objective of this project is to automate application build, containerization, deployment, and rollout verification using industry-standard DevOps practices.

This repository is designed as a portfolio project for Senior DevOps Engineer interviews.

---

## Architecture

```
                Developer
                    │
                    ▼
              GitHub Repository
                    │
                    ▼
              Jenkins Pipeline
                    │
        ┌───────────┼────────────┐
        │           │            │
        ▼           ▼            ▼
   Checkout     Docker Build   Docker Login
                    │
                    ▼
            Push Image to Docker Hub
                    │
                    ▼
         Kubernetes Deployment Update
                    │
                    ▼
          Rollout Verification (kubectl)
                    │
                    ▼
          Flask Application Running
```

---

## Technology Stack

| Category                | Technology                    |
| ----------------------- | ----------------------------- |
| Cloud                   | AWS EC2 (Ubuntu 26.04 LTS)    |
| Container Runtime       | Docker                        |
| Container Orchestration | Kubernetes (k3s)              |
| CI/CD                   | Jenkins                       |
| Source Control          | Git & GitHub                  |
| Container Registry      | Docker Hub                    |
| Programming             | Python (Flask)                |
| Operating System        | Linux (Ubuntu)                |
| Automation              | Shell Scripts                 |
| Networking              | Kubernetes Service (NodePort) |

---

## Project Directory Structure

```
enterprise-devops-platform/
│
├── application/
│   ├── app.py
│   └── requirements.txt
│
├── docker/
│   └── Dockerfile
│
├── kubernetes/
│   ├── namespace.yaml
│   ├── deployment.yaml
│   └── service.yaml
│
├── jenkins/
│   ├── Dockerfile
│   ├── Jenkinsfile
│   ├── plugins.txt
│   └── pipelines/
│
└── README.md
```

---

# Infrastructure

* AWS EC2 Ubuntu Server
* Docker Engine
* k3s Kubernetes Cluster
* Jenkins running inside Docker
* Docker Hub Repository
* GitHub Repository

---

# Features Implemented

### Application Development

* Flask-based Python application
* Lightweight REST web application
* Dockerized application

---

### Docker

* Multi-stage Docker image
* Image versioning
* Docker image testing
* Docker Hub integration

---

### Kubernetes

* Namespace creation
* Deployment
* Replica management
* Service (NodePort)
* Rolling updates
* Rollout verification

---

### Jenkins CI/CD

* Pipeline as Code
* GitHub Integration
* Docker Image Build
* Docker Hub Push
* Kubernetes Deployment
* Automatic Rollout Status Verification

---

### GitHub

* Source Code Management
* Version Control
* Jenkins SCM Integration

---

# CI/CD Workflow

```
Developer

↓

Git Push

↓

Jenkins Pipeline

↓

Checkout Source

↓

Docker Build

↓

Docker Push

↓

Update Kubernetes Deployment

↓

Verify Rollout

↓

Application Available
```

---

# Kubernetes Deployment

Deploy namespace

```bash
kubectl apply -f kubernetes/namespace.yaml
```

Deploy application

```bash
kubectl apply -f kubernetes/deployment.yaml
```

Deploy service

```bash
kubectl apply -f kubernetes/service.yaml
```

Check pods

```bash
kubectl get pods -n enterprise-devops
```

Check deployment

```bash
kubectl get deployment -n enterprise-devops
```

---

# Docker Commands

Build Image

```bash
docker build -t enterprise-devops:v1 -f docker/Dockerfile .
```

Run Container

```bash
docker run -d -p 5000:5000 enterprise-devops:v1
```

Push to Docker Hub

```bash
docker push <dockerhub-user>/enterprise-devops:v1
```

---

# Jenkins Pipeline Stages

* Checkout Source Code
* Build Docker Image
* Docker Login
* Push Image to Docker Hub
* Update Kubernetes Deployment
* Verify Rollout Status

---

# Current Pipeline

```
GitHub
    │
    ▼
Jenkins
    │
    ▼
Docker Build
    │
    ▼
Docker Hub
    │
    ▼
Kubernetes
    │
    ▼
Flask Application
```

---

# Verification Commands

Check Kubernetes Nodes

```bash
kubectl get nodes
```

Check Pods

```bash
kubectl get pods -n enterprise-devops
```

Check Services

```bash
kubectl get svc -n enterprise-devops
```

Check Deployment

```bash
kubectl describe deployment enterprise-app -n enterprise-devops
```

---

# Skills Demonstrated

* Kubernetes Administration
* Docker Containerization
* Jenkins Pipeline Development
* CI/CD Automation
* GitHub Integration
* Docker Hub Registry
* Linux Administration
* AWS Infrastructure
* Python Application Deployment
* Kubernetes Rollout Strategy
* Infrastructure Automation
* Production-style Deployment Workflow

---

# Future Enhancements

* GitHub Webhooks
* SonarQube Integration
* Trivy Security Scanning
* Prometheus Monitoring
* Grafana Dashboards
* Ingress Controller
* TLS/HTTPS
* Helm Charts
* Horizontal Pod Autoscaler (HPA)
* Slack Notifications
* Blue/Green Deployment
* ArgoCD GitOps
* Multi-Environment Deployment (Dev, QA, Production)

---

# Author

**Rajesh Kumar**

Senior Platform / DevOps Engineer

* Kubernetes
* Docker
* AWS
* Jenkins
* Linux
* Terraform
* CI/CD
* VoIP Infrastructure
* Cloud Automation
