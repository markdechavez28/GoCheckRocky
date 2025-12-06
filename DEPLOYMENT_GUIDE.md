# 🚀 GoCheckRocky Deployment Guide

**Application:** GoCheckRocky - Men's Health Advertisement Compliance Checker  
**Status:** Production Ready  
**Last Updated:** December 6, 2025

---

## 📋 Table of Contents

1. [Quick Start](#quick-start)
2. [Prerequisites](#prerequisites)
3. [Local Development](#local-development)
4. [Production Deployment](#production-deployment)
5. [Cloud Deployment Options](#cloud-deployment-options)
6. [Environment Configuration](#environment-configuration)
7. [Troubleshooting](#troubleshooting)

---

## 🚀 Quick Start

### Option 1: Local Development (Windows)

```powershell
# 1. Navigate to project root
cd C:\Users\Mark\Documents\HealthcareAd

# 2. Setup Backend
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 3. Start Backend (in new terminal)
python main.py
# Backend runs on http://localhost:8000

# 4. Setup Frontend (in new terminal)
cd frontend
npm install
npm start
# Frontend runs on http://localhost:3000
```

### Option 2: Using Batch Scripts

```powershell
# Navigate to project root
cd C:\Users\Mark\Documents\HealthcareAd

# Run setup
.\setup.bat

# Start services
.\start_services.bat
```

---

## 📋 Prerequisites

### System Requirements

- **OS:** Windows 10+ / macOS / Linux
- **Node.js:** v16+ (for frontend)
- **Python:** v3.8+ (for backend)
- **RAM:** 4GB minimum
- **Disk Space:** 2GB minimum

### Required API Keys

- **OpenAI API Key** - For GPT-4o vision analysis
  - Sign up at https://platform.openai.com
  - Set environment variable: `OPENAI_API_KEY`

### Development Tools

- Git
- Visual Studio Code (optional)
- Postman (optional, for API testing)

---

## 💻 Local Development

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\Activate.ps1
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with API keys
# Add OPENAI_API_KEY=your_key_here
```

### 2. Backend Configuration

Create `backend/.env` file:

```env
OPENAI_API_KEY=sk-your-api-key-here
ENVIRONMENT=development
LOG_LEVEL=INFO
CORS_ORIGINS=http://localhost:3000
```

### 3. Start Backend

```bash
# Development server with auto-reload
python main.py

# Or use uvicorn directly
uvicorn main:app --reload --port 8000 --host 0.0.0.0
```

Backend will be available at: `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

### 4. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create .env file if needed
# Add REACT_APP_API_URL=http://localhost:8000
```

### 5. Frontend Configuration

Create `frontend/.env` file:

```env
REACT_APP_API_URL=http://localhost:8000
REACT_APP_ENV=development
```

### 6. Start Frontend

```bash
# Development server with hot reload
npm start

# Frontend will open at http://localhost:3000
```

---

## 🌐 Production Deployment

### Prerequisites for Production

- Domain name
- SSL/TLS certificate
- Server with public IP
- Database (optional, for analytics persistence)
- Monitoring/logging service

### Deployment Checklist

- [ ] Update API keys in environment variables
- [ ] Set environment to `production`
- [ ] Enable HTTPS/SSL
- [ ] Configure CORS properly (specific domains only)
- [ ] Set up database backups
- [ ] Enable logging and monitoring
- [ ] Run security audit
- [ ] Test all features end-to-end
- [ ] Set up error monitoring
- [ ] Configure rate limiting

---

## ☁️ Cloud Deployment Options

### Option 1: Azure App Service (Recommended for AWS UE Cal integration)

#### Backend Deployment

```bash
# 1. Create Azure App Service
az appservice plan create \
  --name gochecky-plan \
  --resource-group my-rg \
  --sku B1 \
  --is-linux

az webapp create \
  --resource-group my-rg \
  --plan gochecky-plan \
  --name gochecky-backend \
  --runtime "PYTHON:3.11"

# 2. Configure environment variables
az webapp config appsettings set \
  --resource-group my-rg \
  --name gochecky-backend \
  --settings \
  OPENAI_API_KEY=your_key \
  ENVIRONMENT=production \
  WEBSITES_PORT=8000

# 3. Deploy code
az webapp deployment source config-zip \
  --resource-group my-rg \
  --name gochecky-backend \
  --src backend.zip

# 4. Start application
az webapp start \
  --resource-group my-rg \
  --name gochecky-backend
```

#### Frontend Deployment

```bash
# 1. Build React app
cd frontend
npm run build
# Creates optimized build in frontend/build/

# 2. Create Static Web App
az staticwebapp create \
  --resource-group my-rg \
  --name gochecky-frontend \
  --source ./frontend/build \
  --location eastus

# 3. Configure API route
# Add api route rewrite in staticwebapp.config.json
```

### Option 2: Docker Containerization

#### Create Docker Images

**Dockerfile for Backend:**

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .

ENV PYTHONUNBUFFERED=1
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Dockerfile for Frontend:**

```dockerfile
FROM node:18-alpine as builder

WORKDIR /app
COPY frontend/package*.json ./
RUN npm ci

COPY frontend/ .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/build /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

**Docker Compose:**

```yaml
version: "3.8"
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      OPENAI_API_KEY: ${OPENAI_API_KEY}
      ENVIRONMENT: production
    volumes:
      - ./backend:/app

  frontend:
    build: ./frontend
    ports:
      - "3000:80"
    environment:
      REACT_APP_API_URL: http://localhost:8000
    depends_on:
      - backend
```

#### Deploy with Docker

```bash
# Build images
docker-compose build

# Start containers
docker-compose up -d

# View logs
docker-compose logs -f

# Stop containers
docker-compose down
```

### Option 3: Heroku Deployment

```bash
# 1. Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# 2. Login
heroku login

# 3. Create apps
heroku create gochecky-backend
heroku create gochecky-frontend

# 4. Set environment variables
heroku config:set OPENAI_API_KEY=your_key -a gochecky-backend
heroku config:set REACT_APP_API_URL=https://gochecky-backend.herokuapp.com -a gochecky-frontend

# 5. Deploy
cd backend
git push heroku main

cd ../frontend
git push heroku main
```

### Option 4: AWS Elastic Beanstalk

```bash
# 1. Install EB CLI
pip install awsebcli

# 2. Initialize
eb init -p python-3.11 gochecky-backend

# 3. Create environment
eb create gochecky-prod

# 4. Deploy
eb deploy

# 5. Open application
eb open
```

---

## ⚙️ Environment Configuration

### Backend Environment Variables

| Variable         | Description                           | Example                       |
| ---------------- | ------------------------------------- | ----------------------------- |
| `OPENAI_API_KEY` | OpenAI API key for vision analysis    | `sk-...`                      |
| `ENVIRONMENT`    | Environment type                      | `production` or `development` |
| `LOG_LEVEL`      | Logging level                         | `INFO`, `DEBUG`, `WARNING`    |
| `CORS_ORIGINS`   | Allowed origins for CORS              | `https://yourdomain.com`      |
| `DATABASE_URL`   | Database connection string (optional) | `postgresql://...`            |
| `REDIS_URL`      | Redis cache URL (optional)            | `redis://...`                 |

### Frontend Environment Variables

| Variable            | Description     | Example                       |
| ------------------- | --------------- | ----------------------------- |
| `REACT_APP_API_URL` | Backend API URL | `https://api.gochecky.com`    |
| `REACT_APP_ENV`     | Environment     | `production` or `development` |

### Creating .env Files

```bash
# Backend .env
cat > backend/.env << EOF
OPENAI_API_KEY=sk-your-key
ENVIRONMENT=production
LOG_LEVEL=INFO
CORS_ORIGINS=https://yourdomain.com
EOF

# Frontend .env
cat > frontend/.env << EOF
REACT_APP_API_URL=https://api.gochecky.com
REACT_APP_ENV=production
EOF
```

---

## 🔐 Security Considerations

### API Key Management

- ✅ Never commit `.env` files to version control
- ✅ Use environment variables in production
- ✅ Rotate API keys regularly
- ✅ Use managed secrets services (Azure Key Vault, AWS Secrets Manager)

### Network Security

- ✅ Enable HTTPS/TLS (HTTP/2)
- ✅ Use security headers (HSTS, CSP, X-Frame-Options)
- ✅ Enable CORS only for trusted domains
- ✅ Implement rate limiting

### Application Security

- ✅ Input validation on backend
- ✅ File upload restrictions (5MB max, image types only)
- ✅ SQL injection prevention (using Pydantic models)
- ✅ XSS protection (React sanitization)

### Database Security (if using)

- ✅ Enable encryption at rest
- ✅ Use strong passwords
- ✅ Restrict network access
- ✅ Regular backups

---

## 📊 Monitoring & Logging

### Local Monitoring

```bash
# View backend logs
# Logs appear in terminal where `python main.py` runs

# View frontend logs
# Check browser console (F12 > Console tab)

# Check API health
curl http://localhost:8000/

# View API documentation
# Navigate to http://localhost:8000/docs
```

### Production Monitoring

**Azure Application Insights:**

```python
# Add to main.py
from azure.monitor.opentelemetry import configure_azure_monitor
configure_azure_monitor()
```

**AWS CloudWatch:**

```python
import logging
from watchtower import CloudWatchLogHandler

logger = logging.getLogger(__name__)
logger.addHandler(CloudWatchLogHandler())
```

**Datadog Integration:**

```bash
pip install datadog
# Configure API key and environment
```

---

## 🧪 Testing Before Deployment

### Backend API Testing

```bash
# 1. Test health check
curl http://localhost:8000/

# 2. Test text-only compliance
curl -X POST http://localhost:8000/api/check-ad \
  -F "marketing_copy=This miracle cure will help" \
  -F "platform=META" \
  -F "product_category=ED"

# 3. Test with image
curl -X POST http://localhost:8000/api/check-ad \
  -F "marketing_copy=This miracle cure will help" \
  -F "platform=META" \
  -F "product_category=ED" \
  -F "image=@path/to/image.jpg"

# 4. Test batch processing
curl -X POST http://localhost:8000/api/check-batch \
  -F "batch_name=test" \
  -F "files=@image1.jpg" \
  -F "files=@image2.jpg"
```

### Frontend Testing

```bash
# Unit tests
npm test

# Build production bundle
npm run build

# Preview production build
npx serve -s build
```

### Full Integration Test

1. Start both backend and frontend
2. Navigate to http://localhost:3000
3. Fill out the form with test data
4. Submit and verify compliance report
5. Test image upload
6. Test batch processing
7. Check analytics page

---

## 🚨 Troubleshooting

### Backend Issues

**Port Already in Use**

```bash
# Windows: Find and kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -i :8000
kill -9 <PID>
```

**OpenAI API Errors**

```bash
# Check API key
echo $OPENAI_API_KEY

# Verify it's a valid key at https://platform.openai.com/account/api-keys

# Check API quota and usage
```

**CORS Errors**

```bash
# Add to backend main.py if needed
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Frontend Issues

**API Connection Error**

```bash
# Check backend is running
curl http://localhost:8000/

# Verify REACT_APP_API_URL in .env
cat frontend/.env

# Check browser console for CORS errors
# Fix: Ensure backend has proper CORS configuration
```

**Build Errors**

```bash
# Clear cache and reinstall
cd frontend
rm -rf node_modules package-lock.json
npm install

# Check Node version
node --version  # Should be v16+
```

### Common Errors

| Error                      | Solution                                          |
| -------------------------- | ------------------------------------------------- |
| `Module not found: openai` | Run `pip install openai` in backend               |
| `CORS error in browser`    | Check `allow_origins` in backend                  |
| `Port 8000 already in use` | Kill process or use different port                |
| `API key invalid`          | Regenerate key at OpenAI dashboard                |
| `Image upload fails`       | Check file size (<5MB) and format (JPG, PNG, etc) |

---

## 📈 Performance Optimization

### Backend Optimization

- Use production ASGI server (Gunicorn + Uvicorn)
- Enable gzip compression
- Implement caching (Redis)
- Database query optimization
- Connection pooling

### Frontend Optimization

- Code splitting and lazy loading
- Image optimization
- Minification and bundling (automatic with `npm run build`)
- Service workers for offline support
- CDN for static assets

### Deployment Size

```bash
# Backend
du -sh backend/  # ~150MB with venv

# Frontend
du -sh frontend/build/  # ~2-3MB after build
```

---

## 📱 Deployment Platforms Summary

| Platform              | Ease      | Cost       | Recommended                    |
| --------------------- | --------- | ---------- | ------------------------------ |
| **Azure App Service** | Medium    | Low-Medium | ✅ Yes (AWS UE Cal compatible) |
| **Docker + VPS**      | Medium    | Low        | ✅ Yes (maximum control)       |
| **Heroku**            | Easy      | Medium     | ✓ Good for quick deployment    |
| **AWS EB**            | Medium    | Medium     | ✓ Good for AWS integration     |
| **Vercel (Frontend)** | Very Easy | Free-Low   | ✓ Great for frontend only      |

---

## 🎯 Recommended Deployment Architecture

### For Production Use:

```
┌─────────────────────────────────────────────────┐
│                  CDN / CloudFront               │
│           (Static Assets, Caching)              │
└──────────┬──────────────────────────┬───────────┘
           │                          │
    ┌──────▼──────┐          ┌────────▼────────┐
    │   Frontend  │          │    Backend      │
    │   (Nginx)   │          │  (Gunicorn+     │
    │             │          │  Uvicorn)       │
    │ Azure App   │          │ Azure App       │
    │ Service     │          │ Service         │
    └──────┬──────┘          └────────┬────────┘
           │                          │
           └──────────────┬───────────┘
                          │
                    ┌─────▼────────┐
                    │   Database   │
                    │ (Blob Store) │
                    └──────────────┘
```

---

## 🔄 Continuous Deployment (CI/CD)

### GitHub Actions Example

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Deploy Backend
        run: |
          # Deploy to Azure/AWS/Heroku

      - name: Deploy Frontend
        run: |
          # Deploy to Azure/Vercel/Netlify
```

---

## ✅ Final Checklist

- [ ] All environment variables configured
- [ ] OpenAI API key added and tested
- [ ] CORS properly configured
- [ ] HTTPS/SSL enabled in production
- [ ] Database backups configured (if applicable)
- [ ] Logging and monitoring enabled
- [ ] Rate limiting implemented
- [ ] Security headers configured
- [ ] Full end-to-end test completed
- [ ] Team has access to deployment credentials
- [ ] Rollback procedure documented
- [ ] Uptime monitoring configured

---

## 📞 Support & Resources

- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **React Docs:** https://react.dev/
- **OpenAI API:** https://platform.openai.com/docs/
- **Azure Deployment:** https://learn.microsoft.com/en-us/azure/app-service/
- **Docker:** https://www.docker.com/get-started/

---

**Status:** ✅ Production Ready  
**Last Updated:** December 6, 2025  
**Version:** 1.0.0
