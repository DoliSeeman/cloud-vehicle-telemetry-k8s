# Cloud-Native Vehicle Telemetry & Monitoring Platform

A containerized Python Flask microservice simulating real-time vehicle telemetry metrics (speed, battery State of Charge, motor temperature) alongside cloud infrastructure monitoring (CPU and memory utilization), orchestrated with Docker and Kubernetes.

## Tech Stack
* **Backend:** Python, Flask, `psutil`
* **Containerization & Orchestration:** Docker, Kubernetes (`Deployment` & `NodePort` Service)
* **Automation:** Bash Shell Scripting

## Deployment
```bash
chmod +x deploy.sh
./deploy.sh
