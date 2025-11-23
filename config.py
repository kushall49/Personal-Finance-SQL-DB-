"""
Configuration Module for Personal Finance Tracker
Centralized configuration management using environment variables
Supports development, testing, and production environments
"""

import os
from typing import Dict, Any

class Config:
    """Base configuration class with default values"""
    
    # ============================================================
    # APPLICATION CONFIGURATION
    # ============================================================
    
    # Flask configuration
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    TESTING = False
    
    # Server configuration
    HOST = os.getenv('FLASK_HOST', '0.0.0.0')
    PORT = int(os.getenv('FLASK_PORT', '5000'))
    
    # ============================================================
    # DATABASE CONFIGURATION
    # ============================================================
    
    # SQLite database path
    DATABASE_PATH = os.getenv('DATABASE_PATH', 'finance_tracker_rbac.db')
    
    # MySQL configuration (if using MySQL instead of SQLite)
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = int(os.getenv('DB_PORT', '3306'))
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    DB_NAME = os.getenv('DB_NAME', 'finance_tracker')
    
    # ============================================================
    # SECURITY CONFIGURATION
    # ============================================================
    
    # JWT Configuration
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'dev-secret-key-CHANGE-IN-PRODUCTION')
    JWT_ALGORITHM = 'HS256'
    JWT_EXPIRATION_HOURS = int(os.getenv('JWT_EXPIRATION_HOURS', '24'))
    
    # Password requirements
    MIN_PASSWORD_LENGTH = int(os.getenv('MIN_PASSWORD_LENGTH', '8'))
    MAX_PASSWORD_LENGTH = int(os.getenv('MAX_PASSWORD_LENGTH', '128'))
    
    # Rate limiting
    MAX_LOGIN_ATTEMPTS = int(os.getenv('MAX_LOGIN_ATTEMPTS', '5'))
    LOGIN_ATTEMPT_WINDOW = int(os.getenv('LOGIN_ATTEMPT_WINDOW', '300'))  # 5 minutes
    
    # ============================================================
    # CORS CONFIGURATION
    # ============================================================
    
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*').split(',')
    CORS_ALLOW_CREDENTIALS = os.getenv('CORS_ALLOW_CREDENTIALS', 'True').lower() == 'true'
    
    # ============================================================
    # API CONFIGURATION
    # ============================================================
    
    # API versioning
    API_VERSION = 'v1'
    API_PREFIX = f'/api/{API_VERSION}' if os.getenv('USE_API_VERSIONING', 'False').lower() == 'true' else '/api'
    
    # Pagination defaults
    DEFAULT_PAGE_SIZE = int(os.getenv('DEFAULT_PAGE_SIZE', '20'))
    MAX_PAGE_SIZE = int(os.getenv('MAX_PAGE_SIZE', '100'))
    
    # ============================================================
    # LOGGING CONFIGURATION
    # ============================================================
    
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'app.log')
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # ============================================================
    # FEATURE FLAGS
    # ============================================================
    
    ENABLE_REGISTRATION = os.getenv('ENABLE_REGISTRATION', 'True').lower() == 'true'
    ENABLE_EMAIL_VERIFICATION = os.getenv('ENABLE_EMAIL_VERIFICATION', 'False').lower() == 'true'
    ENABLE_TWO_FACTOR_AUTH = os.getenv('ENABLE_TWO_FACTOR_AUTH', 'False').lower() == 'true'
    
    # ============================================================
    # CURRENCY CONFIGURATION
    # ============================================================
    
    DEFAULT_CURRENCY = os.getenv('DEFAULT_CURRENCY', 'INR')
    SUPPORTED_CURRENCIES = os.getenv('SUPPORTED_CURRENCIES', 'INR,USD,EUR,GBP').split(',')
    
    # ============================================================
    # HELPER METHODS
    # ============================================================
    
    @classmethod
    def get_database_uri(cls) -> str:
        """Get database connection URI"""
        if cls.DATABASE_PATH and cls.DATABASE_PATH.endswith('.db'):
            # SQLite
            return f'sqlite:///{cls.DATABASE_PATH}'
        else:
            # MySQL
            return f'mysql://{cls.DB_USER}:{cls.DB_PASSWORD}@{cls.DB_HOST}:{cls.DB_PORT}/{cls.DB_NAME}'
    
    @classmethod
    def get_server_url(cls) -> str:
        """Get server URL"""
        protocol = 'https' if os.getenv('USE_HTTPS', 'False').lower() == 'true' else 'http'
        host = 'localhost' if cls.HOST == '0.0.0.0' else cls.HOST
        return f'{protocol}://{host}:{cls.PORT}'
    
    @classmethod
    def get_api_base_url(cls) -> str:
        """Get API base URL"""
        return f'{cls.get_server_url()}{cls.API_PREFIX}'
    
    @classmethod
    def validate_config(cls) -> Dict[str, Any]:
        """Validate configuration and return warnings"""
        warnings = []
        
        # Check for default JWT secret in production
        if cls.FLASK_ENV == 'production' and 'dev-secret-key' in cls.JWT_SECRET_KEY:
            warnings.append('⚠️  Using default JWT secret key in production! Set JWT_SECRET_KEY environment variable.')
        
        # Check for missing database password in production
        if cls.FLASK_ENV == 'production' and not cls.DB_PASSWORD and not cls.DATABASE_PATH.endswith('.db'):
            warnings.append('⚠️  Database password not set in production!')
        
        # Check debug mode in production
        if cls.FLASK_ENV == 'production' and cls.DEBUG:
            warnings.append('⚠️  Debug mode is enabled in production! Set FLASK_DEBUG=False.')
        
        return {
            'valid': len(warnings) == 0,
            'warnings': warnings
        }
    
    @classmethod
    def display_config(cls) -> None:
        """Display current configuration (for debugging)"""
        print("\n" + "=" * 70)
        print("⚙️  CONFIGURATION")
        print("=" * 70)
        print(f"Environment: {cls.FLASK_ENV}")
        print(f"Debug Mode: {cls.DEBUG}")
        print(f"Server: {cls.get_server_url()}")
        print(f"API Base: {cls.get_api_base_url()}")
        print(f"Database: {cls.DATABASE_PATH if cls.DATABASE_PATH.endswith('.db') else f'{cls.DB_HOST}:{cls.DB_PORT}/{cls.DB_NAME}'}")
        print(f"JWT Expiration: {cls.JWT_EXPIRATION_HOURS} hours")
        print(f"Default Currency: {cls.DEFAULT_CURRENCY}")
        print("=" * 70 + "\n")
        
        # Validate and show warnings
        validation = cls.validate_config()
        if not validation['valid']:
            print("⚠️  CONFIGURATION WARNINGS:")
            for warning in validation['warnings']:
                print(f"  {warning}")
            print()


class DevelopmentConfig(Config):
    """Development environment configuration"""
    DEBUG = True
    TESTING = False
    FLASK_ENV = 'development'


class TestingConfig(Config):
    """Testing environment configuration"""
    DEBUG = True
    TESTING = True
    FLASK_ENV = 'testing'
    DATABASE_PATH = 'test_finance_tracker.db'  # Use separate test database
    JWT_EXPIRATION_HOURS = 1  # Shorter expiration for tests


class ProductionConfig(Config):
    """Production environment configuration"""
    DEBUG = False
    TESTING = False
    FLASK_ENV = 'production'
    
    # Force HTTPS in production
    @classmethod
    def get_server_url(cls) -> str:
        protocol = 'https'
        host = 'localhost' if cls.HOST == '0.0.0.0' else cls.HOST
        return f'{protocol}://{host}:{cls.PORT}'


# Configuration dictionary
config_by_name = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


def get_config(env: str = None) -> Config:
    """
    Get configuration based on environment name.
    
    Args:
        env: Environment name (development, testing, production)
             If None, uses FLASK_ENV environment variable
    
    Returns:
        Configuration class instance
    """
    if env is None:
        env = os.getenv('FLASK_ENV', 'development')
    
    return config_by_name.get(env.lower(), DevelopmentConfig)


# ============================================================
# USAGE EXAMPLE
# ============================================================

if __name__ == '__main__':
    # Display configuration
    config = get_config()
    config.display_config()
    
    # Show environment-specific configs
    print("\n📋 AVAILABLE CONFIGURATIONS:")
    for name, cfg in config_by_name.items():
        if name != 'default':
            print(f"\n{name.upper()}:")
            print(f"  Debug: {cfg.DEBUG}")
            print(f"  Testing: {cfg.TESTING}")
            print(f"  Database: {cfg.DATABASE_PATH}")
