# AWS Deployment Guide

Step-by-step guide to deploy the AI Business Intelligence Platform on AWS.

## Prerequisites
- AWS CLI configured (`aws configure`)
- Docker installed
- `kubectl` installed
- Domain name (optional, for HTTPS)

---

## Step 1: Create ECR Repositories

```bash
aws ecr create-repository --repository-name bizintel-backend --region us-east-1
aws ecr create-repository --repository-name bizintel-frontend --region us-east-1
```

## Step 2: Create RDS PostgreSQL

```bash
aws rds create-db-instance \
  --db-instance-identifier bizintel-db \
  --db-instance-class db.t3.medium \
  --engine postgres \
  --engine-version 16.1 \
  --master-username postgres \
  --master-user-password YOUR_STRONG_PASSWORD \
  --allocated-storage 20 \
  --storage-type gp3 \
  --no-publicly-accessible \
  --vpc-security-group-ids sg-xxxxxxxx
```

## Step 3: Create ElastiCache Redis

```bash
aws elasticache create-cache-cluster \
  --cache-cluster-id bizintel-redis \
  --cache-node-type cache.t3.small \
  --engine redis \
  --num-cache-nodes 1
```

## Step 4: Create EKS Cluster

```bash
eksctl create cluster \
  --name bizintel-cluster \
  --region us-east-1 \
  --nodegroup-name workers \
  --node-type t3.medium \
  --nodes 3 \
  --nodes-min 2 \
  --nodes-max 5 \
  --managed
```

## Step 5: Build and Push Docker Images

```bash
# Login to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com

# Build & push backend
cd backend
docker build -t YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/bizintel-backend:latest .
docker push YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/bizintel-backend:latest

# Build & push frontend
cd ../frontend
docker build -t YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/bizintel-frontend:latest .
docker push YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/bizintel-frontend:latest
```

## Step 6: Update Kubernetes Manifests

Edit `devops/k8s/configmap.yaml` and `devops/k8s/deployments.yaml`:
- Replace `YOUR_ECR_REPO` with your ECR registry URL
- Update `DATABASE_URL` with your RDS endpoint
- Update `REDIS_URL` with your ElastiCache endpoint
- Set a strong `JWT_SECRET_KEY`

## Step 7: Deploy to EKS

```bash
aws eks update-kubeconfig --name bizintel-cluster --region us-east-1

kubectl apply -f devops/k8s/namespace.yaml
kubectl apply -f devops/k8s/configmap.yaml
kubectl apply -f devops/k8s/database.yaml       # Skip if using RDS
kubectl apply -f devops/k8s/deployments.yaml
kubectl apply -f devops/k8s/ingress.yaml
```

## Step 8: Create S3 Bucket (for PDFs)

```bash
aws s3 mb s3://bizintel-reports-bucket --region us-east-1
```

## Step 9: Setup CloudFront (Frontend CDN)

1. Go to CloudFront console → Create Distribution
2. Origin: Your frontend Load Balancer URL
3. Enable HTTPS redirect
4. Add custom domain (optional)

## Step 10: Verify Deployment

```bash
kubectl get pods -n bizintel
kubectl get services -n bizintel
kubectl logs deployment/backend -n bizintel
```

## Monitoring

```bash
# View logs
kubectl logs -f deployment/backend -n bizintel
kubectl logs -f deployment/celery-worker -n bizintel

# Scale up
kubectl scale deployment backend --replicas=4 -n bizintel
```

## Estimated Monthly AWS Costs

| Service | Config | Est. Cost |
|---------|--------|-----------|
| EKS Cluster | 3x t3.medium | ~$220/mo |
| RDS PostgreSQL | db.t3.medium | ~$70/mo |
| ElastiCache Redis | cache.t3.small | ~$25/mo |
| ECR | Image storage | ~$5/mo |
| CloudFront | CDN | ~$10/mo |
| S3 | Report storage | ~$5/mo |
| **Total** | | **~$335/mo** |
