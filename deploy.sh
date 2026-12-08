#!/bin/bash
docker build -t vehicle-telemetry-app:v1 .
kubectl apply -f k8s-deployment.yaml
