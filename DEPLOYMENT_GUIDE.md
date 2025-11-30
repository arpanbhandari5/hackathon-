# AgriSathi RESTful API Deployment Guide

This guide covers the complete deployment process for the AgriSathi RESTful API system with AI integration and synchronized admin/user panels.

## 🚀 Quick Start

### 1. Development Server
```bash
# Start development server
python start_restful_system.py

# Access points:
# - User Panel: http://localhost:5000
# - Admin Panel: http://localhost:5000/admin
# - Admin Dashboard: http://localhost:5000/static/admin-dashboard.html
# - Mobile Interface: http://localhost:5000/mobile
# - API Health: http://localhost:5000/api/health
```

### 2. Run Tests
```bash
# Test all endpoints and functionality
python test_restful_system.py
```

### 3. Production Deployment
```bash
# Install production dependencies
pip install gunicorn

# Start production server
gunicorn -w 4 -b 0.0.0.0:5000 wsgi:application
```

## 📋 System Requirements

### Dependencies
```bash
# Core dependencies
pip install flask flask-cors flask-limiter requests pyjwt pillow

# Optional dependencies for production
pip install gunicorn redis psycopg2-binary  # For PostgreSQL
```

### Environment Variables
```bash
# Required for production
export SECRET_KEY="your-secret-key-here"
export JWT_SECRET_KEY="your-jwt-secret-here"

# AI API Keys (optional)
export OPENAI_API_KEY="your-openai-api-key"
export GEMINI_API_KEY="your-gemini-api-key"

# Database (optional)
export DATABASE_URL="postgresql://user:pass@localhost/agrisathi"

# SMS Gateway (optional)
export SMS_GATEWAY_URL="https://api.sparrowsms.com/v2/sms/"
export SMS_GATEWAY_TOKEN="your-sms-token"

# Weather API (optional)
export WEATHER_API_KEY="your-weather-api-key"
```

## 🏗️ System Architecture

### Core Components
1. **RESTful API Server** (`app_restful_api.py`)
   - JWT authentication
   - Rate limiting (200/day, 50/hour)
   - AI enhancement service
   - Comprehensive endpoints

2. **Enhanced Database** (`src/database.py`)
   - Pagination support
   - Analytics methods
   - Admin user management

3. **Modern Admin Dashboard** (`static/admin-dashboard.html`)
   - Real-time synchronization
   - Chart.js integration
   - Bootstrap interface

4. **Enhanced Frontend** (`static/js/essential_functions_enhanced.js`)
   - API integration
   - Progress tracking
   - AI-enhanced features

### API Endpoints

#### Authentication
- `POST /api/auth/login` - Admin login
- `POST /api/auth/logout` - Admin logout

#### Core Features
- `POST /api/diagnose` - Disease diagnosis
- `POST /api/farmers/register` - Farmer registration
- `GET /api/farmers` - List farmers (paginated)
- `GET /api/farmers/{id}` - Get farmer details
- `PUT /api/farmers/{id}` - Update farmer
- `DELETE /api/farmers/{id}` - Delete farmer

#### Analytics
- `GET /api/analytics/dashboard` - Dashboard metrics
- `GET /api/analytics/disease-trends` - Disease trend analysis
- `GET /api/analytics/farmer-engagement` - Engagement metrics

#### Services
- `POST /api/sms/send` - Send SMS alerts
- `GET /api/weather/comprehensive` - Weather data
- `GET /api/calendar/enhanced` - Agricultural calendar

#### System
- `GET /api/health` - Health check
- `GET /api/admin/system/status` - System status
- `GET /api/admin/system/logs` - System logs

## 🔧 Configuration

### Development Configuration
```python
# In app_restful_api.py
app.config.update({
    'DEBUG': True,
    'SECRET_KEY': 'dev-secret-key',
    'JWT_SECRET_KEY': 'dev-jwt-secret',
    'UPLOAD_FOLDER': 'uploads',
    'MAX_CONTENT_LENGTH': 16 * 1024 * 1024
})
```

### Production Configuration
```python
# In wsgi.py
app.config.update({
    'DEBUG': False,
    'SECRET_KEY': os.environ.get('SECRET_KEY'),
    'JWT_SECRET_KEY': os.environ.get('JWT_SECRET_KEY'),
    'UPLOAD_FOLDER': 'uploads',
    'MAX_CONTENT_LENGTH': 16 * 1024 * 1024
})
```

## 🛠️ Deployment Options

### 1. Local Development
```bash
# Start development server
python start_restful_system.py

# Features:
# - Auto-reload on code changes
# - Debug mode enabled
# - Detailed error messages
# - Development logging
```

### 2. Production with Gunicorn
```bash
# Install Gunicorn
pip install gunicorn

# Start production server
gunicorn -w 4 -b 0.0.0.0:5000 wsgi:application

# Advanced configuration
gunicorn -w 4 -b 0.0.0.0:5000 \
  --access-logfile logs/access.log \
  --error-logfile logs/error.log \
  --log-level info \
  wsgi:application
```

### 3. Docker Deployment
```dockerfile
# Dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "wsgi:application"]
```

```bash
# Build and run
docker build -t agrisathi .
docker run -p 5000:5000 agrisathi
```

### 4. Cloud Deployment (Heroku)
```bash
# Install Heroku CLI
# Create Procfile
echo "web: gunicorn wsgi:application" > Procfile

# Deploy
heroku create agrisathi-app
heroku config:set SECRET_KEY="your-secret-key"
heroku config:set JWT_SECRET_KEY="your-jwt-secret"
git push heroku main
```

### 5. Cloud Deployment (AWS/Google Cloud)
```bash
# AWS Elastic Beanstalk
eb init agrisathi
eb create production
eb deploy

# Google Cloud Run
gcloud run deploy agrisathi \
  --source . \
  --platform managed \
  --region us-central1
```

## 🔐 Security Configuration

### JWT Authentication
```python
# Token expires in 24 hours
JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)

# Strong secret keys
SECRET_KEY = os.urandom(32)
JWT_SECRET_KEY = os.urandom(32)
```

### Rate Limiting
```python
# Rate limits per user
RATE_LIMIT_PER_DAY = 1000
RATE_LIMIT_PER_HOUR = 200
RATE_LIMIT_PER_MINUTE = 10
```

### File Upload Security
```python
# Allowed file types
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

# Maximum file size
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
```

## 📊 Monitoring & Logging

### Production Logging
```python
# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/agrisathi.log'),
        logging.StreamHandler()
    ]
)
```

### Health Monitoring
```bash
# Check API health
curl http://localhost:5000/api/health

# Check system status
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:5000/api/admin/system/status
```

### Performance Monitoring
```python
# Add performance metrics
@app.before_request
def before_request():
    g.start_time = time.time()

@app.after_request
def after_request(response):
    duration = time.time() - g.start_time
    logger.info(f"Request took {duration:.2f} seconds")
    return response
```

## 🧪 Testing

### Automated Testing
```bash
# Run comprehensive test suite
python test_restful_system.py

# Expected results:
# - All endpoints tested
# - Authentication verified
# - Core features validated
# - Performance benchmarks
```

### Manual Testing
```bash
# Test disease diagnosis
curl -X POST http://localhost:5000/api/diagnose \
  -H "Content-Type: application/json" \
  -d '{"farmer_id": "test", "crop_type": "rice", "symptoms": "yellow leaves"}'

# Test farmer registration
curl -X POST http://localhost:5000/api/farmers/register \
  -H "Content-Type: application/json" \
  -d '{"name": "Test Farmer", "phone": "+977-9800000000", "location": "Kathmandu"}'
```

## 🚀 Performance Optimization

### Database Optimization
```python
# Use pagination for large datasets
@app.route('/api/farmers')
def get_farmers():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    return db.get_farmers_paginated(page, per_page)
```

### Caching
```python
# Cache frequently accessed data
from functools import lru_cache

@lru_cache(maxsize=128)
def get_weather_data(location):
    return weather_service.get_weather(location)
```

### Load Balancing
```bash
# Multiple Gunicorn workers
gunicorn -w 8 -b 0.0.0.0:5000 wsgi:application

# With nginx load balancer
upstream agrisathi {
    server 127.0.0.1:5000;
    server 127.0.0.1:5001;
    server 127.0.0.1:5002;
}
```

## 📱 Mobile & Offline Support

### Progressive Web App
```javascript
// Service worker for offline support
if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/sw.js');
}
```

### SMS Integration
```python
# SMS fallback for offline users
@app.route('/api/sms/send', methods=['POST'])
def send_sms():
    # Send diagnosis results via SMS
    return sms_service.send_diagnosis_sms(
        farmer_phone, diagnosis_result
    )
```

## 🌍 Multilingual Support

### Language Configuration
```python
# Supported languages
SUPPORTED_LANGUAGES = {
    'english': 'English',
    'nepali': 'नेपाली',
    'gurung': 'गुरुङ',
    'magar': 'मगर'
}
```

### Translation System
```python
# Language-specific responses
def get_localized_response(message, language):
    translations = {
        'english': message,
        'nepali': translate_to_nepali(message),
        'gurung': translate_to_gurung(message),
        'magar': translate_to_magar(message)
    }
    return translations.get(language, message)
```

## 🔄 Backup & Recovery

### Database Backup
```bash
# SQLite backup
sqlite3 agrisathi.db ".backup agrisathi_backup.db"

# PostgreSQL backup
pg_dump -h localhost -U user agrisathi > agrisathi_backup.sql
```

### Application Backup
```bash
# Create backup script
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
tar -czf "agrisathi_backup_$DATE.tar.gz" \
  --exclude="__pycache__" \
  --exclude="*.pyc" \
  --exclude="logs/*" \
  .
```

## 🎯 Production Checklist

### Pre-Deployment
- [ ] All tests passing
- [ ] Environment variables configured
- [ ] Database migrations complete
- [ ] Security audit completed
- [ ] Performance benchmarks met

### Deployment
- [ ] Production server configured
- [ ] SSL certificate installed
- [ ] Domain name configured
- [ ] Load balancer setup
- [ ] Monitoring configured

### Post-Deployment
- [ ] Health checks passing
- [ ] Logs monitoring setup
- [ ] Backup procedures tested
- [ ] Error alerting configured
- [ ] Performance monitoring active

## 📞 Support & Maintenance

### Log Analysis
```bash
# Monitor application logs
tail -f logs/agrisathi.log

# Check error patterns
grep ERROR logs/agrisathi.log | tail -20
```

### Database Maintenance
```bash
# Vacuum SQLite database
sqlite3 agrisathi.db "VACUUM;"

# Check database size
du -h agrisathi.db
```

### System Updates
```bash
# Update dependencies
pip install --upgrade -r requirements.txt

# Restart services
sudo systemctl restart agrisathi
```

## 🔗 Integration Points

### External APIs
- OpenAI GPT API for AI enhancement
- Google Gemini API for AI enhancement
- Weather API for agricultural data
- SMS Gateway for farmer alerts

### Internal Services
- Disease detection AI model
- Weather service integration
- Calendar service for farming activities
- SMS service for notifications

## 📈 Scaling Considerations

### Horizontal Scaling
```bash
# Multiple application instances
gunicorn -w 4 -b 0.0.0.0:5000 wsgi:application &
gunicorn -w 4 -b 0.0.0.0:5001 wsgi:application &
```

### Database Scaling
```python
# Database connection pooling
from sqlalchemy.pool import QueuePool

engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=20,
    max_overflow=0
)
```

### Redis Caching
```python
# Redis for session storage and caching
REDIS_URL = os.environ.get('REDIS_URL', 'redis://localhost:6379')
app.config['SESSION_REDIS'] = redis.from_url(REDIS_URL)
```

---

This deployment guide provides comprehensive instructions for deploying the AgriSathi RESTful API system in various environments, from development to production. The system includes AI integration, synchronized admin/user panels, and comprehensive monitoring capabilities.
