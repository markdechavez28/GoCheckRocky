# Deployment Guide - Healthcare Ad Compliance Gate

## Local Development

### Quick Setup

```bash
# Clone/extract project
cd HealthcareAd

# Setup backend
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

# Setup frontend
cd ../frontend
npm install

# Start services
# Terminal 1: cd backend && python main.py
# Terminal 2: cd frontend && npm start
```

### Verify Installation

```bash
# Backend health check
curl http://localhost:8000/

# Frontend
Open http://localhost:3000

# API Documentation
Open http://localhost:8000/docs
```

---

## Docker Deployment

### Backend Dockerfile

Create `backend/Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create data directory
RUN mkdir -p data

# Expose port
EXPOSE 8000

# Run application
CMD ["python", "main.py"]
```

### Frontend Dockerfile

Create `frontend/Dockerfile`:

```dockerfile
FROM node:18-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN REACT_APP_API_URL=/api npm run build

FROM nginx:alpine

COPY --from=builder /app/build /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: "3.8"

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    volumes:
      - ./data:/app/data
    environment:
      - DEBUG=False
      - DATABASE_PATH=/app/data/compliance.db
    restart: unless-stopped

  frontend:
    build: ./frontend
    ports:
      - "80:80"
    environment:
      - REACT_APP_API_URL=http://localhost:8000
    depends_on:
      - backend
    restart: unless-stopped

  db:
    image: sqlite:latest
    volumes:
      - ./data:/data
    restart: unless-stopped

volumes:
  data:
```

### Build and Run with Docker

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Clean up
docker-compose down -v
```

---

## Cloud Deployment

### Azure App Service

**Backend Deployment:**

```bash
# Create resource group
az group create --name compliance-rg --location eastus

# Create App Service Plan
az appservice plan create \
  --name compliance-plan \
  --resource-group compliance-rg \
  --sku B1 \
  --is-linux

# Create Web App
az webapp create \
  --resource-group compliance-rg \
  --plan compliance-plan \
  --name compliance-backend \
  --runtime "python|3.11"

# Deploy code
cd backend
az webapp up \
  --resource-group compliance-rg \
  --name compliance-backend \
  --runtime python:3.11

# Set environment variables
az webapp config appsettings set \
  --resource-group compliance-rg \
  --name compliance-backend \
  --settings \
    DEBUG=False \
    DATABASE_PATH=/home/site/data/compliance.db
```

**Frontend Deployment:**

```bash
# Build React app
cd frontend
npm run build

# Deploy to Static Web App
az staticwebapp create \
  --name compliance-frontend \
  --resource-group compliance-rg \
  --source . \
  --location eastus \
  --branch main \
  --app-build-folder build

# Configure API URL
az staticwebapp appsettings set \
  --name compliance-frontend \
  --settings REACT_APP_API_URL=https://compliance-backend.azurewebsites.net
```

### AWS Deployment

**Backend (ECS):**

```bash
# Create ECR repository
aws ecr create-repository --repository-name compliance-backend

# Build and push
docker build -t compliance-backend ./backend
docker tag compliance-backend:latest \
  <account-id>.dkr.ecr.<region>.amazonaws.com/compliance-backend:latest
docker push <account-id>.dkr.ecr.<region>.amazonaws.com/compliance-backend:latest

# Create ECS service
aws ecs create-service \
  --cluster default \
  --service-name compliance-backend \
  --task-definition compliance-backend:1 \
  --desired-count 2
```

**Frontend (CloudFront + S3):**

```bash
# Build app
cd frontend && npm run build

# Create S3 bucket
aws s3 mb s3://compliance-frontend-<account-id>

# Upload build
aws s3 sync build/ s3://compliance-frontend-<account-id>/

# Create CloudFront distribution
aws cloudfront create-distribution \
  --origin-domain-name compliance-frontend-<account-id>.s3.amazonaws.com \
  --default-root-object index.html
```

### Heroku Deployment

```bash
# Install Heroku CLI
# Login to Heroku
heroku login

# Create app
heroku create compliance-gate

# Deploy
git push heroku main

# View logs
heroku logs --tail

# Set environment variables
heroku config:set DATABASE_PATH=/app/data/compliance.db
```

---

## Kubernetes Deployment

### Backend Deployment

Create `k8s/backend-deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: compliance-backend
spec:
  replicas: 2
  selector:
    matchLabels:
      app: compliance-backend
  template:
    metadata:
      labels:
        app: compliance-backend
    spec:
      containers:
        - name: backend
          image: <registry>/compliance-backend:latest
          ports:
            - containerPort: 8000
          env:
            - name: DATABASE_PATH
              value: /data/compliance.db
          volumeMounts:
            - name: data
              mountPath: /data
          resources:
            requests:
              memory: "256Mi"
              cpu: "250m"
            limits:
              memory: "512Mi"
              cpu: "500m"
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: compliance-data-pvc

---
apiVersion: v1
kind: Service
metadata:
  name: compliance-backend-service
spec:
  selector:
    app: compliance-backend
  ports:
    - port: 8000
      targetPort: 8000
  type: LoadBalancer
```

### Frontend Deployment

Create `k8s/frontend-deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: compliance-frontend
spec:
  replicas: 2
  selector:
    matchLabels:
      app: compliance-frontend
  template:
    metadata:
      labels:
        app: compliance-frontend
    spec:
      containers:
        - name: frontend
          image: <registry>/compliance-frontend:latest
          ports:
            - containerPort: 80
          env:
            - name: REACT_APP_API_URL
              value: http://compliance-backend-service:8000
          resources:
            requests:
              memory: "128Mi"
              cpu: "100m"
            limits:
              memory: "256Mi"
              cpu: "250m"

---
apiVersion: v1
kind: Service
metadata:
  name: compliance-frontend-service
spec:
  selector:
    app: compliance-frontend
  ports:
    - port: 80
      targetPort: 80
  type: LoadBalancer
```

### Deploy to Kubernetes

```bash
# Create persistent volume
kubectl apply -f k8s/pvc.yaml

# Deploy backend
kubectl apply -f k8s/backend-deployment.yaml

# Deploy frontend
kubectl apply -f k8s/frontend-deployment.yaml

# Check status
kubectl get deployments
kubectl get services

# View logs
kubectl logs deployment/compliance-backend
```

---

## Production Checklist

- [ ] Environment variables configured
- [ ] Database backups enabled
- [ ] SSL/TLS certificates installed
- [ ] CORS properly configured
- [ ] Rate limiting enabled
- [ ] Logging and monitoring setup
- [ ] Error handling and alerts configured
- [ ] Database migrations tested
- [ ] Load testing completed
- [ ] Security scanning performed
- [ ] Documentation updated
- [ ] Team trained on deployment

---

## Monitoring & Logging

### Application Logging

Add to `backend/main.py`:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"{request.method} {request.url}")
    response = await call_next(request)
    logger.info(f"Status: {response.status_code}")
    return response
```

### Health Checks

```bash
# Backend health
curl http://localhost:8000/

# Frontend health
curl http://localhost:3000/

# Database health
SELECT COUNT(*) FROM submissions;
```

### Metrics

Monitor:

- API response times
- Database query times
- Submission volume
- Violation patterns
- Error rates
- Resource usage

---

## Backup & Recovery

### Database Backup

```bash
# Backup SQLite database
cp data/compliance.db data/compliance.db.backup

# Schedule daily backup (cron)
0 2 * * * cp /app/data/compliance.db /backups/compliance.db.$(date +\%Y\%m\%d)

# Restore from backup
cp data/compliance.db.backup data/compliance.db
```

### Disaster Recovery

```bash
# Export all submissions
sqlite3 data/compliance.db ".dump submissions" > submissions_backup.sql

# Restore submissions
sqlite3 data/compliance.db < submissions_backup.sql
```

---

## Performance Optimization

### Backend Optimization

```python
# Add caching
from fastapi_cache2 import FastAPICache2
from fastapi_cache2.backends.redis import RedisBackend

# Add database indexing
CREATE INDEX idx_submission_timestamp ON submissions(timestamp);
CREATE INDEX idx_violation_submission ON violations(submission_id);
CREATE INDEX idx_violation_severity ON violations(severity);

# Connection pooling
from sqlalchemy.pool import QueuePool
```

### Frontend Optimization

```bash
# Code splitting
npm install react-loadable

# Lazy load components
const ComplianceReport = React.lazy(() => import('./ComplianceReport'))

# Minimize bundle
npm run build

# Gzip compression in nginx
gzip on;
gzip_types text/html text/css application/json;
```

---

## Security Hardening

### Backend Security

```python
# Add HTTPS
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware

# Add security headers
from fastapi.middleware.trustedhost import TrustedHostMiddleware

# Rate limiting
from slowapi import Limiter
limiter = Limiter(key_func=get_remote_address)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)
```

### Frontend Security

```javascript
// Sanitize user input
import DOMPurify from "dompurify";

// Environment variable management
if (process.env.REACT_APP_API_URL.startsWith("http://")) {
  console.warn("API URL is not HTTPS!");
}
```

---

## Scaling Strategy

### Horizontal Scaling

1. **Load Balancer** → Route traffic
2. **Multiple Backend Instances** → Process requests
3. **Shared Database** → SQLite → PostgreSQL upgrade
4. **Cache Layer** → Redis
5. **Message Queue** → For async tasks

### Vertical Scaling

1. Increase instance memory
2. Increase CPU allocation
3. Upgrade database

---

## Cost Optimization

### Resource Right-Sizing

- Backend: 256MB RAM minimum
- Frontend: 128MB RAM minimum
- Database: Depends on submission volume

### Estimated Costs (Azure)

- App Service B1: $13/month
- Static Web App: $1/month
- Database: Variable (small SQLite)
- Total: ~$20/month for startup

---

## Rollback Procedure

```bash
# If deployment fails
git revert HEAD
git push

# Or restore from backup
docker-compose down
# Restore database
docker-compose up -d

# Check logs
docker-compose logs -f backend
```

---

## Support & Troubleshooting

### Common Issues

**Database locked error:**

```bash
# Solution: Restart application
docker-compose restart backend
```

**API timeout:**

```bash
# Solution: Increase timeout, or check backend logs
docker-compose logs backend
```

**Frontend can't reach API:**

```bash
# Solution: Check REACT_APP_API_URL
echo $REACT_APP_API_URL
```

---

For more information, see:

- README.md - Project overview
- TESTING.md - Testing guide
- EXAMPLES.md - Usage examples

**Ready to deploy! 🚀**
