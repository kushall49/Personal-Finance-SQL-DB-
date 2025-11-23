# 🔧 Configuration Guide - Personal Finance Tracker

## Overview

The application now uses **environment-based configuration** to eliminate hardcoded values and support multiple deployment environments (development, testing, production).

---

## 📁 Configuration Files

### 1. **`.env`** - Environment Variables
Contains all configurable settings. This file is **NOT tracked in git** for security.

```env
# Application Settings
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_HOST=0.0.0.0
FLASK_PORT=5000

# Database Configuration
DATABASE_PATH=finance_tracker_rbac.db

# Security Settings
JWT_SECRET_KEY=your-secret-key-here
JWT_EXPIRATION_HOURS=24

# Currency Settings
DEFAULT_CURRENCY=INR
```

### 2. **`config.py`** - Python Configuration Module
Centralizes all configuration logic and reads from environment variables.

```python
from config import get_config

config = get_config()  # Auto-detects environment
print(config.get_server_url())  # http://localhost:5000
```

### 3. **`templates/config.js`** - Frontend Configuration
Automatically detects API base URL based on browser location.

```javascript
// Automatically uses correct URL
const API_BASE = AppConfig.apiBaseUrl;
```

---

## 🚀 Setup Instructions

### First Time Setup

1. **Copy the environment template:**
   ```bash
   # .env file is already created with defaults
   # Customize it for your environment
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app_rbac.py
   ```
   
   The app will automatically:
   - Load `.env` variables
   - Display current configuration
   - Start server on configured host/port

---

## 🔐 Environment-Specific Configuration

### Development (Default)
```env
FLASK_ENV=development
FLASK_DEBUG=True
JWT_SECRET_KEY=dev-secret-key-CHANGE-IN-PRODUCTION-12345678
```

### Testing
```env
FLASK_ENV=testing
FLASK_DEBUG=True
DATABASE_PATH=test_finance_tracker.db
JWT_EXPIRATION_HOURS=1
```

### Production
```env
FLASK_ENV=production
FLASK_DEBUG=False
USE_HTTPS=True
JWT_SECRET_KEY=<generate-strong-random-key>
DATABASE_PATH=/var/app/finance_tracker.db
```

**Generate a secure JWT secret:**
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

---

## 📝 Available Configuration Options

### Application Settings
| Variable | Default | Description |
|----------|---------|-------------|
| `FLASK_ENV` | `development` | Environment: development/testing/production |
| `FLASK_DEBUG` | `True` | Enable Flask debug mode |
| `FLASK_HOST` | `0.0.0.0` | Server host (0.0.0.0 = all interfaces) |
| `FLASK_PORT` | `5000` | Server port |

### Database Settings
| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_PATH` | `finance_tracker_rbac.db` | SQLite database file path |
| `DB_HOST` | `localhost` | MySQL host (if using MySQL) |
| `DB_PORT` | `3306` | MySQL port |
| `DB_USER` | `root` | MySQL username |
| `DB_PASSWORD` | `` | MySQL password |
| `DB_NAME` | `finance_tracker` | MySQL database name |

### Security Settings
| Variable | Default | Description |
|----------|---------|-------------|
| `JWT_SECRET_KEY` | `dev-secret-key-...` | **MUST CHANGE IN PRODUCTION** |
| `JWT_EXPIRATION_HOURS` | `24` | Token validity period |
| `MIN_PASSWORD_LENGTH` | `8` | Minimum password length |
| `MAX_PASSWORD_LENGTH` | `128` | Maximum password length |
| `MAX_LOGIN_ATTEMPTS` | `5` | Max login attempts before rate limit |
| `LOGIN_ATTEMPT_WINDOW` | `300` | Rate limit window (seconds) |

### API Settings
| Variable | Default | Description |
|----------|---------|-------------|
| `USE_API_VERSIONING` | `False` | Enable API versioning (/api/v1) |
| `DEFAULT_PAGE_SIZE` | `20` | Default pagination size |
| `MAX_PAGE_SIZE` | `100` | Maximum pagination size |
| `CORS_ORIGINS` | `*` | Allowed CORS origins (comma-separated) |

### Feature Flags
| Variable | Default | Description |
|----------|---------|-------------|
| `ENABLE_REGISTRATION` | `True` | Allow new user registration |
| `ENABLE_EMAIL_VERIFICATION` | `False` | Require email verification |
| `ENABLE_TWO_FACTOR_AUTH` | `False` | Enable 2FA (future feature) |

### Currency Settings
| Variable | Default | Description |
|----------|---------|-------------|
| `DEFAULT_CURRENCY` | `INR` | Default currency code |
| `SUPPORTED_CURRENCIES` | `INR,USD,EUR,GBP` | Supported currencies |

---

## 🔍 Usage Examples

### Backend (Python)

```python
from config import get_config

# Get configuration
config = get_config()  # Uses FLASK_ENV variable

# Access settings
print(config.get_server_url())      # http://localhost:5000
print(config.get_api_base_url())    # http://localhost:5000/api
print(config.DATABASE_PATH)          # finance_tracker_rbac.db
print(config.JWT_EXPIRATION_HOURS)   # 24

# Display all configuration
config.display_config()

# Validate configuration
validation = config.validate_config()
if not validation['valid']:
    for warning in validation['warnings']:
        print(warning)
```

### Frontend (JavaScript)

```javascript
// Configuration is automatically loaded
const API_BASE = AppConfig.apiBaseUrl;  // http://localhost:5000/api

// Get auth headers
const headers = {
    ...AppConfig.getAuthHeader(),
    'Content-Type': 'application/json'
};

// Make API call
fetch(AppConfig.getApiUrl('user/dashboard'), { headers })
    .then(response => response.json())
    .then(data => console.log(data));

// Log in development only
AppConfig.log('User ID:', userId);  // Only logs if enableDebugMode is true
```

### Testing Scripts

```python
import os
from dotenv import load_dotenv

load_dotenv()

# Get API URL from environment or use default
API_BASE = os.getenv('API_BASE_URL', 'http://localhost:5000')

# Run tests
response = requests.get(f"{API_BASE}/api/health")
```

---

## 🛡️ Security Best Practices

### ❌ Never Do This (Old Way)
```python
JWT_SECRET = "hardcoded-secret-123"  # BAD!
app.run(debug=True, host='0.0.0.0')  # Always debug mode!
```

### ✅ Always Do This (New Way)
```python
from config import get_config
config = get_config()

JWT_SECRET = config.JWT_SECRET_KEY  # From .env
app.run(debug=config.DEBUG, host=config.HOST, port=config.PORT)
```

### Production Checklist
- [ ] Set `FLASK_ENV=production`
- [ ] Set `FLASK_DEBUG=False`
- [ ] Generate and set strong `JWT_SECRET_KEY`
- [ ] Use HTTPS (`USE_HTTPS=True`)
- [ ] Set specific `CORS_ORIGINS` (not `*`)
- [ ] Set strong database password
- [ ] Never commit `.env` file to git

---

## 🔄 Migration from Hardcoded Values

### What Changed?

| File | Old | New |
|------|-----|-----|
| `app_rbac.py` | `DATABASE = 'finance_tracker_rbac.db'` | `DATABASE = config.DATABASE_PATH` |
| `app_rbac.py` | `app.run(debug=True, host='0.0.0.0', port=5000)` | `app.run(debug=config.DEBUG, host=config.HOST, port=config.PORT)` |
| `auth.py` | `JWT_SECRET_KEY = 'dev-secret-key...'` | `JWT_SECRET_KEY = config.JWT_SECRET_KEY` |
| `login.html` | `const API_URL = 'http://localhost:5000'` | `const API_URL = AppConfig.apiBaseUrl` |
| `user_dashboard.html` | `const API_BASE = 'http://localhost:5000/api'` | `const API_BASE = AppConfig.apiBaseUrl` |
| `test_api.py` | `BASE_URL = "http://localhost:5000"` | `BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:5000')` |

### Benefits
✅ **Environment-specific settings** - Different configs for dev/test/prod  
✅ **No hardcoded secrets** - JWT secrets in environment variables  
✅ **Easy deployment** - Change `.env` file, not code  
✅ **Security** - Sensitive data not in git  
✅ **Flexibility** - Works on any server/port/domain  
✅ **Team collaboration** - Each developer can use their own settings  

---

## 🐛 Troubleshooting

### Issue: "Config module not found"
```bash
# Make sure config.py is in the project root
ls config.py

# Reinstall if needed
pip install -r requirements.txt
```

### Issue: "Environment variable not loading"
```bash
# Check .env file exists
ls .env

# Verify python-dotenv is installed
pip show python-dotenv

# Load .env manually in Python
from dotenv import load_dotenv
load_dotenv()
import os
print(os.getenv('FLASK_PORT'))
```

### Issue: "Frontend can't connect to API"
```javascript
// Open browser console and check
console.log('API Base:', AppConfig.apiBaseUrl);

// Make sure config.js is loaded
console.log('Config loaded:', typeof AppConfig !== 'undefined');
```

### Issue: "Configuration warnings on startup"
The app will display warnings if:
- Using default JWT secret in production
- Debug mode enabled in production
- Missing database password in production

**Fix:** Update `.env` file with proper values for your environment.

---

## 📞 Support

If you encounter any configuration issues:
1. Check `.env` file is present and properly formatted
2. Verify all required variables are set
3. Run `config.py` directly: `python config.py` to see current config
4. Check console for configuration warnings

---

## 🎯 Summary

The application is now **production-ready** with:
- ✅ No hardcoded values
- ✅ Environment-based configuration
- ✅ Secure secret management
- ✅ Flexible deployment options
- ✅ Easy testing and development
- ✅ Automatic environment detection (frontend)

**Next steps:** Customize your `.env` file and deploy with confidence! 🚀
