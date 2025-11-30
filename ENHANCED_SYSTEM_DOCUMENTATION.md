# AgriSathi Enhanced System - Technical Documentation

## Overview

The AgriSathi Enhanced System is a comprehensive RESTful API-based farming companion application that integrates AI-powered disease detection, real-time weather monitoring, agricultural calendar services, and synchronized admin/user panel management.

## System Architecture

### Backend (RESTful API)
- **Framework**: Flask with SQLAlchemy ORM
- **Database**: SQLite (development), PostgreSQL (production)
- **Authentication**: JWT-based authentication
- **AI Integration**: OpenAI GPT, Google Gemini, Local AI fallback
- **Real-time Features**: WebSocket support for live updates

### Frontend
- **User Interface**: Responsive web application with Bootstrap
- **Admin Dashboard**: Real-time analytics and management
- **API Integration**: RESTful API consumption with JavaScript
- **Offline Support**: Local storage for diagnosis history

### Database Schema

#### Core Tables
1. **Users** - User authentication and profile management
2. **Diagnoses** - Disease detection records with AI provider tracking
3. **Feedback** - User feedback and rating system
4. **CropData** - Comprehensive crop and disease information
5. **SystemMetrics** - Performance monitoring and analytics

## Key Features

### 1. Enhanced Disease Detection
- **Multi-Provider AI**: OpenAI, Google Gemini, Local AI
- **Image Analysis**: Advanced computer vision with PIL/OpenCV
- **Symptom-Based Detection**: Text-based disease identification
- **Confidence Scoring**: Improved accuracy algorithms
- **Weather Integration**: Disease risk assessment based on weather

### 2. Comprehensive Database
- **20+ Diseases**: Rice, Potato, Tomato, Maize coverage
- **Medication Database**: Chemical and organic treatments
- **Pricing Information**: Nepal Rupees (NPR) pricing
- **Usage Instructions**: Detailed application guidelines

### 3. Real-Time Admin Dashboard
- **Live Statistics**: User activity, diagnosis trends
- **Data Visualization**: Charts and graphs with Chart.js
- **User Management**: Account administration and monitoring
- **Analytics**: Advanced metrics and reporting

### 4. Synchronized Frontend/Backend
- **Real-Time Updates**: Auto-refresh every 30 seconds
- **Offline Capability**: Local storage for key data
- **Mobile Optimized**: Responsive design for all devices
- **Multi-Language**: English and Nepali support

## API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/auth/profile` - Get user profile

### Disease Detection
- `POST /api/v2/diagnose` - Enhanced AI diagnosis
- `POST /api/feedback` - Submit feedback
- `GET /api/feedback/{id}` - Get feedback for diagnosis

### Admin Panel
- `GET /api/admin/dashboard` - Dashboard statistics
- `GET /api/admin/users` - User management
- `GET /api/admin/diagnoses` - Diagnosis records
- `GET /api/admin/analytics` - Advanced analytics

### Weather & Calendar
- `GET /api/weather/current` - Current weather conditions
- `GET /api/calendar/current` - Agricultural calendar

### System
- `GET /api/health` - System health check

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip package manager
- Optional: PostgreSQL for production

### Quick Start
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run setup: `python start_enhanced_system.py`
4. Access: http://localhost:5000

### Database Setup
```bash
# Initialize database
python database_setup.py init

# Run migrations
python database_setup.py migrate

# Create backup
python database_setup.py backup

# Reset database (WARNING: Deletes all data)
python database_setup.py reset
```

### Environment Configuration
Copy `config_enhanced.env` to `.env` and configure:
- Database URL
- API keys (OpenAI, Google Gemini)
- Security keys
- External service credentials

## AI Integration

### OpenAI Integration
- **Model**: GPT-3.5-turbo
- **Usage**: Enhanced disease analysis and recommendations
- **Fallback**: Automatic fallback to local AI if unavailable

### Google Gemini Integration
- **Model**: Gemini Pro
- **Usage**: Alternative AI provider for diagnosis
- **Configuration**: Requires Google API key

### Local AI System
- **Framework**: Custom ML models with scikit-learn
- **Features**: Image analysis, symptom matching
- **Offline**: Works without internet connection

## Security Features

### Authentication
- JWT-based authentication
- Password hashing with bcrypt
- Session management

### Data Protection
- Input validation and sanitization
- SQL injection prevention
- XSS protection
- CSRF protection

### Rate Limiting
- API request limiting
- Brute force protection
- DDoS mitigation

## Performance Optimization

### Caching
- Redis-based caching for frequent requests
- Database query optimization
- Static file caching

### Database
- Connection pooling
- Query optimization
- Indexing strategies

### Frontend
- Lazy loading
- Image optimization
- Minification

## Monitoring & Analytics

### System Metrics
- Response time monitoring
- Error rate tracking
- User engagement analytics
- Performance metrics

### Logging
- Structured logging
- Error tracking
- Performance monitoring
- Security audit logs

## Testing

### Unit Tests
```bash
pytest tests/
```

### Integration Tests
```bash
pytest tests/integration/
```

### API Testing
```bash
pytest tests/api/
```

## Deployment

### Development
```bash
python start_enhanced_system.py
```

### Production
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app_enhanced:app
```

### Docker
```bash
docker build -t agrisathi-enhanced .
docker run -p 5000:5000 agrisathi-enhanced
```

## Database Schema Details

### Users Table
- `id` - Primary key
- `username` - Unique username
- `email` - User email
- `password_hash` - Hashed password
- `phone` - Phone number
- `location` - User location
- `preferred_language` - Language preference
- `user_type` - User role (farmer, admin, extension_officer)
- `created_at` - Registration date
- `is_active` - Account status

### Diagnoses Table
- `id` - Primary key
- `user_id` - Foreign key to Users
- `session_id` - Session identifier
- `crop_type` - Type of crop
- `disease` - Detected disease
- `confidence` - AI confidence score
- `severity` - Disease severity level
- `symptoms` - Reported symptoms
- `image_path` - Path to uploaded image
- `weather_conditions` - Weather data (JSON)
- `location` - Diagnosis location
- `ai_provider` - AI service used
- `diagnosis_time` - Timestamp
- `treatment_given` - Treatment recommendations
- `follow_up_needed` - Follow-up flag

### Feedback Table
- `id` - Primary key
- `user_id` - Foreign key to Users
- `diagnosis_id` - Foreign key to Diagnoses
- `rating` - Overall rating (1-5)
- `accuracy_rating` - Accuracy rating (1-5)
- `treatment_effectiveness` - Treatment rating (1-5)
- `comments` - User comments
- `feedback_time` - Timestamp

## API Response Formats

### Success Response
```json
{
  "status": "success",
  "data": {
    "disease": "brown_spot",
    "confidence": 0.85,
    "severity": "moderate",
    "treatment": {...},
    "weather_impact": {...}
  },
  "timestamp": "2025-07-16T12:00:00Z"
}
```

### Error Response
```json
{
  "status": "error",
  "error": "Invalid crop type",
  "code": 400,
  "timestamp": "2025-07-16T12:00:00Z"
}
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes with tests
4. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For technical support or questions:
- Email: support@agrisathi.com
- Documentation: https://docs.agrisathi.com
- Issues: https://github.com/agrisathi/enhanced/issues

## Changelog

### v2.0.0 (2025-07-16)
- Enhanced RESTful API architecture
- AI integration with OpenAI and Google Gemini
- Real-time admin dashboard
- Synchronized frontend/backend
- Comprehensive database schema
- Multi-language support
- Advanced analytics and reporting
- Improved security features
- Performance optimizations

### v1.0.0 (Previous)
- Basic disease detection
- Simple web interface
- Local AI only
- Basic database structure
