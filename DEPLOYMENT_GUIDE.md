# DocuMind Deployment Guide

This comprehensive guide provides step-by-step instructions for deploying DocuMind across different environments and platforms, from local development to enterprise production deployments.

## Table of Contents

1. [Quick Start Deployment](#quick-start-deployment)
2. [Local Development Setup](#local-development-setup)
3. [Production Deployment](#production-deployment)
4. [Cloud Platform Deployments](#cloud-platform-deployments)
5. [Kubernetes Deployment](#kubernetes-deployment)
6. [Monitoring and Maintenance](#monitoring-and-maintenance)
7. [Troubleshooting](#troubleshooting)
8. [Security Considerations](#security-considerations)

## Quick Start Deployment

The fastest way to get DocuMind running is using Docker Compose, which handles all dependencies and configuration automatically.

### Prerequisites

Ensure you have the following installed:
- Docker 20.10 or later
- Docker Compose 2.0 or later
- Git for cloning the repository
- At least 4GB of available RAM
- 10GB of free disk space

### Step-by-Step Quick Start

**1. Clone and Navigate to Repository**

```bash
git clone https://github.com/your-organization/documind.git
cd documind
```

**2. Configure Environment Variables**

```bash
# Copy the example environment file
cp .env.example .env

# Edit the .env file with your configuration
nano .env
```

Essential configuration for quick start:

```env
# Stripe Configuration (use test keys for development)
STRIPE_SECRET_KEY=sk_test_your_stripe_test_key_here
STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret_here

# Email Configuration (Gmail example)
EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_gmail_app_password

# Neo4j Database (defaults work for quick start)
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=password123

# Flask Security (generate a secure random key)
SECRET_KEY=your_very_secure_secret_key_at_least_32_characters_long
```

**3. Build and Start Services**

```bash
# Make scripts executable
chmod +x scripts/*.sh

# Build all Docker images
./scripts/build.sh

# Start all services
./scripts/start.sh
```

**4. Verify Deployment**

After the start script completes, verify that all services are running:

```bash
# Check service status
docker-compose ps

# View service logs
docker-compose logs -f
```

Access the application:
- **Frontend**: http://localhost
- **Backend API**: http://localhost:5000
- **Neo4j Browser**: http://localhost:7474 (username: neo4j, password: password123)

**5. Test Basic Functionality**

1. Open http://localhost in your browser
2. Register a new user account
3. Verify email functionality (check your email for verification)
4. Upload a test document (PDF, Word, or text file)
5. Ask a question about the uploaded document

## Local Development Setup

For development work, you may prefer to run services individually for easier debugging and faster iteration cycles.

### Development Environment Prerequisites

- Python 3.9 or later (3.11+ recommended)
- Node.js 18 or later
- pnpm package manager
- Docker (for Neo4j database)

### Backend Development Setup

**1. Start Neo4j Database**

```bash
# Start only Neo4j using Docker
./scripts/dev.sh
```

This script starts Neo4j in Docker while leaving backend and frontend for manual startup.

**2. Set Up Python Environment**

```bash
cd research_app_backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/macOS:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**3. Configure Environment Variables**

```bash
# Set development environment variables
export FLASK_ENV=development
export NEO4J_URI=bolt://localhost:7687
export NEO4J_USERNAME=neo4j
export NEO4J_PASSWORD=password123
export SECRET_KEY=development_secret_key_not_for_production

# For Windows Command Prompt:
# set FLASK_ENV=development
# set NEO4J_URI=bolt://localhost:7687
# etc.
```

**4. Initialize Database**

```bash
# Create database tables
python -c "from src.main import app; from src.models.user import db; app.app_context().push(); db.create_all()"
```

**5. Start Development Server**

```bash
# Start Flask development server
python src/main.py
```

The backend will be available at http://localhost:5000 with hot reloading enabled.

### Frontend Development Setup

**1. Install Dependencies**

```bash
cd documind-frontend

# Install pnpm if not already installed
npm install -g pnpm

# Install project dependencies
pnpm install
```

**2. Configure Development Environment**

Create `.env.local` for development-specific configuration:

```env
VITE_API_URL=http://localhost:5000
VITE_STRIPE_PUBLISHABLE_KEY=pk_test_your_stripe_publishable_key
```

**3. Start Development Server**

```bash
# Start Vite development server
pnpm run dev
```

The frontend will be available at http://localhost:5173 with hot module replacement.

### Development Workflow

**Making Changes**

1. **Backend Changes**: Edit Python files in `research_app_backend/src/`. The Flask development server will automatically reload.

2. **Frontend Changes**: Edit React components in `documind-frontend/src/`. Vite will hot-reload changes instantly.

3. **Database Changes**: Modify models in `src/models/` and recreate the database:
   ```bash
   rm src/database/app.db
   python -c "from src.main import app; from src.models.user import db; app.app_context().push(); db.create_all()"
   ```

**Testing API Endpoints**

Use curl or a tool like Postman to test API endpoints:

```bash
# Test health endpoint
curl http://localhost:5000/health

# Test document upload
curl -X POST -F "file=@test_document.pdf" http://localhost:5000/api/documents/upload

# Test AI query
curl -X POST -H "Content-Type: application/json" \
  -d '{"question": "What is this document about?"}' \
  http://localhost:5000/api/ai/query
```

## Production Deployment

Production deployment requires additional considerations for security, performance, and reliability.

### Production Prerequisites

- Production server with Docker support
- Domain name with SSL certificate
- Production Stripe account
- Production email service
- Backup and monitoring solutions

### Production Environment Setup

**1. Server Preparation**

```bash
# Update system packages
sudo apt update && sudo apt upgrade -y

# Install Docker and Docker Compose
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Reboot to apply group changes
sudo reboot
```

**2. Clone and Configure Application**

```bash
# Clone repository
git clone https://github.com/your-organization/documind.git
cd documind

# Create production environment file
cp .env.example .env
```

**3. Production Environment Configuration**

```env
# Production Flask Configuration
FLASK_ENV=production
SECRET_KEY=your_production_secret_key_minimum_32_characters_very_secure

# Production Stripe Configuration
STRIPE_SECRET_KEY=sk_live_your_production_stripe_secret_key
STRIPE_PUBLISHABLE_KEY=pk_live_your_production_stripe_publishable_key
STRIPE_WEBHOOK_SECRET=whsec_your_production_webhook_secret

# Production Email Configuration
EMAIL_USER=noreply@yourdomain.com
EMAIL_PASS=your_production_email_password
MAIL_SERVER=smtp.youremailprovider.com
MAIL_PORT=587
MAIL_USE_TLS=true

# Production Neo4j Configuration
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your_very_secure_neo4j_password_for_production

# Security Configuration
SESSION_COOKIE_SECURE=true
SESSION_COOKIE_HTTPONLY=true
SESSION_COOKIE_SAMESITE=Strict
```

**4. SSL Certificate Setup**

For production deployments, SSL is mandatory. Use Let's Encrypt for free certificates:

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Obtain SSL certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Test automatic renewal
sudo certbot renew --dry-run
```

**5. Production Deployment**

```bash
# Build production images
./scripts/build.sh

# Start production services
./scripts/start.sh

# Verify deployment
docker-compose ps
docker-compose logs
```

### Reverse Proxy Configuration

Configure Nginx as a reverse proxy for production:

```nginx
# /etc/nginx/sites-available/documind
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;
    add_header Content-Security-Policy "default-src 'self' http: https: data: blob: 'unsafe-inline'" always;

    # Frontend
    location / {
        proxy_pass http://localhost:80;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Backend API
    location /api/ {
        proxy_pass http://localhost:5000/api/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Increase timeout for file uploads
        proxy_read_timeout 300;
        proxy_connect_timeout 300;
        proxy_send_timeout 300;
    }

    # File upload size limit
    client_max_body_size 100M;
}
```

Enable the site:

```bash
sudo ln -s /etc/nginx/sites-available/documind /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### Database Backup Strategy

Implement automated backups for both databases:

**Neo4j Backup Script**

```bash
#!/bin/bash
# backup-neo4j.sh

BACKUP_DIR="/backups/neo4j"
DATE=$(date +%Y%m%d_%H%M%S)
CONTAINER_NAME="documind-neo4j"

# Create backup directory
mkdir -p $BACKUP_DIR

# Create Neo4j dump
docker exec $CONTAINER_NAME neo4j-admin database dump neo4j --to-path=/backups
docker cp $CONTAINER_NAME:/backups/neo4j.dump $BACKUP_DIR/neo4j_$DATE.dump

# Compress backup
gzip $BACKUP_DIR/neo4j_$DATE.dump

# Remove backups older than 30 days
find $BACKUP_DIR -name "*.gz" -mtime +30 -delete

echo "Neo4j backup completed: neo4j_$DATE.dump.gz"
```

**SQLite Backup Script**

```bash
#!/bin/bash
# backup-sqlite.sh

BACKUP_DIR="/backups/sqlite"
DATE=$(date +%Y%m%d_%H%M%S)
DB_PATH="/var/lib/docker/volumes/documind_backend_database/_data/app.db"

# Create backup directory
mkdir -p $BACKUP_DIR

# Copy database file
cp $DB_PATH $BACKUP_DIR/app_$DATE.db

# Compress backup
gzip $BACKUP_DIR/app_$DATE.db

# Remove backups older than 30 days
find $BACKUP_DIR -name "*.gz" -mtime +30 -delete

echo "SQLite backup completed: app_$DATE.db.gz"
```

**Automated Backup Scheduling**

```bash
# Add to crontab (crontab -e)
# Daily backups at 2 AM
0 2 * * * /path/to/backup-neo4j.sh
5 2 * * * /path/to/backup-sqlite.sh

# Weekly full system backup
0 3 * * 0 /path/to/full-system-backup.sh
```

## Cloud Platform Deployments

DocuMind can be deployed on major cloud platforms with platform-specific optimizations.

### AWS Deployment

AWS deployment leverages managed services for scalability and reliability.

**Architecture Overview**

- **Compute**: ECS Fargate for containerized services
- **Database**: RDS for PostgreSQL, EC2 for Neo4j
- **Storage**: S3 for document storage
- **Load Balancing**: Application Load Balancer
- **CDN**: CloudFront for static assets

**Step 1: Infrastructure Setup**

```bash
# Install AWS CLI
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install

# Configure AWS credentials
aws configure
```

**Step 2: Create ECS Cluster**

```bash
# Create ECS cluster
aws ecs create-cluster --cluster-name documind-cluster

# Create task execution role
aws iam create-role --role-name ecsTaskExecutionRole --assume-role-policy-document file://trust-policy.json
aws iam attach-role-policy --role-name ecsTaskExecutionRole --policy-arn arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy
```

**Step 3: Deploy with ECS**

Create task definition:

```json
{
  "family": "documind-backend",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "executionRoleArn": "arn:aws:iam::ACCOUNT:role/ecsTaskExecutionRole",
  "containerDefinitions": [
    {
      "name": "backend",
      "image": "your-account.dkr.ecr.region.amazonaws.com/documind-backend:latest",
      "portMappings": [
        {
          "containerPort": 5000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "FLASK_ENV",
          "value": "production"
        }
      ],
      "secrets": [
        {
          "name": "SECRET_KEY",
          "valueFrom": "arn:aws:secretsmanager:region:account:secret:documind/secret-key"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/documind-backend",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

### Google Cloud Platform Deployment

GCP deployment utilizes Google's managed services and Kubernetes Engine.

**Step 1: Setup GCP Project**

```bash
# Install gcloud CLI
curl https://sdk.cloud.google.com | bash
exec -l $SHELL

# Initialize gcloud
gcloud init

# Create new project
gcloud projects create documind-prod --name="DocuMind Production"
gcloud config set project documind-prod

# Enable required APIs
gcloud services enable container.googleapis.com
gcloud services enable cloudsql.googleapis.com
gcloud services enable storage.googleapis.com
```

**Step 2: Create GKE Cluster**

```bash
# Create GKE cluster
gcloud container clusters create documind-cluster \
  --zone=us-central1-a \
  --num-nodes=3 \
  --enable-autoscaling \
  --min-nodes=1 \
  --max-nodes=10 \
  --machine-type=e2-medium

# Get cluster credentials
gcloud container clusters get-credentials documind-cluster --zone=us-central1-a
```

**Step 3: Deploy to GKE**

```bash
# Build and push images to Google Container Registry
docker build -t gcr.io/documind-prod/backend:latest research_app_backend/
docker build -t gcr.io/documind-prod/frontend:latest documind-frontend/

docker push gcr.io/documind-prod/backend:latest
docker push gcr.io/documind-prod/frontend:latest

# Deploy using kubectl
kubectl apply -f k8s/
```

### Microsoft Azure Deployment

Azure deployment leverages Azure Container Instances and managed services.

**Step 1: Setup Azure CLI**

```bash
# Install Azure CLI
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash

# Login to Azure
az login

# Create resource group
az group create --name documind-rg --location eastus
```

**Step 2: Create Container Registry**

```bash
# Create Azure Container Registry
az acr create --resource-group documind-rg --name documindregistry --sku Basic

# Login to registry
az acr login --name documindregistry

# Build and push images
docker build -t documindregistry.azurecr.io/backend:latest research_app_backend/
docker build -t documindregistry.azurecr.io/frontend:latest documind-frontend/

docker push documindregistry.azurecr.io/backend:latest
docker push documindregistry.azurecr.io/frontend:latest
```

**Step 3: Deploy Container Instances**

```bash
# Create container group
az container create \
  --resource-group documind-rg \
  --name documind-app \
  --image documindregistry.azurecr.io/backend:latest \
  --cpu 1 \
  --memory 2 \
  --registry-login-server documindregistry.azurecr.io \
  --registry-username documindregistry \
  --registry-password $(az acr credential show --name documindregistry --query "passwords[0].value" -o tsv) \
  --dns-name-label documind-app \
  --ports 5000
```

## Kubernetes Deployment

For large-scale deployments, Kubernetes provides advanced orchestration capabilities.

### Kubernetes Manifests

**Namespace and ConfigMap**

```yaml
# k8s/namespace.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: documind
  labels:
    name: documind

---
# k8s/configmap.yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: documind-config
  namespace: documind
data:
  FLASK_ENV: "production"
  NEO4J_URI: "bolt://neo4j-service:7687"
  NEO4J_USERNAME: "neo4j"
```

**Secrets Management**

```yaml
# k8s/secrets.yaml
apiVersion: v1
kind: Secret
metadata:
  name: documind-secrets
  namespace: documind
type: Opaque
stringData:
  secret-key: "your-production-secret-key"
  stripe-secret-key: "sk_live_your_stripe_key"
  neo4j-password: "your-neo4j-password"
  email-password: "your-email-password"
```

**Backend Deployment**

```yaml
# k8s/backend-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: documind-backend
  namespace: documind
  labels:
    app: documind-backend
spec:
  replicas: 3
  selector:
    matchLabels:
      app: documind-backend
  template:
    metadata:
      labels:
        app: documind-backend
    spec:
      containers:
      - name: backend
        image: documind/backend:latest
        ports:
        - containerPort: 5000
        env:
        - name: FLASK_ENV
          valueFrom:
            configMapKeyRef:
              name: documind-config
              key: FLASK_ENV
        - name: SECRET_KEY
          valueFrom:
            secretKeyRef:
              name: documind-secrets
              key: secret-key
        - name: NEO4J_URI
          valueFrom:
            configMapKeyRef:
              name: documind-config
              key: NEO4J_URI
        - name: NEO4J_PASSWORD
          valueFrom:
            secretKeyRef:
              name: documind-secrets
              key: neo4j-password
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 5000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 5000
          initialDelaySeconds: 5
          periodSeconds: 5
```

**Frontend Deployment**

```yaml
# k8s/frontend-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: documind-frontend
  namespace: documind
  labels:
    app: documind-frontend
spec:
  replicas: 2
  selector:
    matchLabels:
      app: documind-frontend
  template:
    metadata:
      labels:
        app: documind-frontend
    spec:
      containers:
      - name: frontend
        image: documind/frontend:latest
        ports:
        - containerPort: 80
        resources:
          requests:
            memory: "256Mi"
            cpu: "100m"
          limits:
            memory: "512Mi"
            cpu: "200m"
        livenessProbe:
          httpGet:
            path: /
            port: 80
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /
            port: 80
          initialDelaySeconds: 5
          periodSeconds: 5
```

**Services and Ingress**

```yaml
# k8s/services.yaml
apiVersion: v1
kind: Service
metadata:
  name: documind-backend-service
  namespace: documind
spec:
  selector:
    app: documind-backend
  ports:
  - port: 5000
    targetPort: 5000
    protocol: TCP
  type: ClusterIP

---
apiVersion: v1
kind: Service
metadata:
  name: documind-frontend-service
  namespace: documind
spec:
  selector:
    app: documind-frontend
  ports:
  - port: 80
    targetPort: 80
    protocol: TCP
  type: ClusterIP

---
# k8s/ingress.yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: documind-ingress
  namespace: documind
  annotations:
    kubernetes.io/ingress.class: nginx
    cert-manager.io/cluster-issuer: letsencrypt-prod
    nginx.ingress.kubernetes.io/proxy-body-size: "100m"
spec:
  tls:
  - hosts:
    - yourdomain.com
    secretName: documind-tls
  rules:
  - host: yourdomain.com
    http:
      paths:
      - path: /api
        pathType: Prefix
        backend:
          service:
            name: documind-backend-service
            port:
              number: 5000
      - path: /
        pathType: Prefix
        backend:
          service:
            name: documind-frontend-service
            port:
              number: 80
```

**Neo4j StatefulSet**

```yaml
# k8s/neo4j-statefulset.yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: neo4j
  namespace: documind
spec:
  serviceName: neo4j-service
  replicas: 1
  selector:
    matchLabels:
      app: neo4j
  template:
    metadata:
      labels:
        app: neo4j
    spec:
      containers:
      - name: neo4j
        image: neo4j:5.15-community
        ports:
        - containerPort: 7474
        - containerPort: 7687
        env:
        - name: NEO4J_AUTH
          value: "neo4j/$(NEO4J_PASSWORD)"
        - name: NEO4J_PASSWORD
          valueFrom:
            secretKeyRef:
              name: documind-secrets
              key: neo4j-password
        - name: NEO4J_PLUGINS
          value: '["apoc"]'
        volumeMounts:
        - name: neo4j-data
          mountPath: /data
        resources:
          requests:
            memory: "1Gi"
            cpu: "500m"
          limits:
            memory: "2Gi"
            cpu: "1000m"
  volumeClaimTemplates:
  - metadata:
      name: neo4j-data
    spec:
      accessModes: ["ReadWriteOnce"]
      resources:
        requests:
          storage: 10Gi

---
apiVersion: v1
kind: Service
metadata:
  name: neo4j-service
  namespace: documind
spec:
  selector:
    app: neo4j
  ports:
  - name: http
    port: 7474
    targetPort: 7474
  - name: bolt
    port: 7687
    targetPort: 7687
  type: ClusterIP
```

### Deployment Commands

```bash
# Create namespace and secrets
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/secrets.yaml
kubectl apply -f k8s/configmap.yaml

# Deploy Neo4j
kubectl apply -f k8s/neo4j-statefulset.yaml

# Wait for Neo4j to be ready
kubectl wait --for=condition=ready pod -l app=neo4j -n documind --timeout=300s

# Deploy backend and frontend
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/frontend-deployment.yaml
kubectl apply -f k8s/services.yaml

# Deploy ingress
kubectl apply -f k8s/ingress.yaml

# Check deployment status
kubectl get pods -n documind
kubectl get services -n documind
kubectl get ingress -n documind
```

### Scaling and Updates

```bash
# Scale backend deployment
kubectl scale deployment documind-backend --replicas=5 -n documind

# Rolling update
kubectl set image deployment/documind-backend backend=documind/backend:v2.0.0 -n documind

# Check rollout status
kubectl rollout status deployment/documind-backend -n documind

# Rollback if needed
kubectl rollout undo deployment/documind-backend -n documind
```

This deployment guide provides comprehensive instructions for deploying DocuMind across various environments and platforms. Choose the deployment method that best fits your infrastructure requirements, team expertise, and scaling needs.

