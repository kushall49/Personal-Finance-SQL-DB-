/**
 * Frontend Configuration for Personal Finance Tracker
 * Automatically detects API base URL based on window location
 * Supports development, staging, and production environments
 */

const Config = (() => {
    // Detect current environment
    const hostname = window.location.hostname;
    const protocol = window.location.protocol;
    const port = window.location.port;
    
    // Environment detection
    const isDevelopment = hostname === 'localhost' || hostname === '127.0.0.1';
    const isProduction = !isDevelopment;
    
    // Build API base URL dynamically
    const getApiBaseUrl = () => {
        // If running on same server, use relative path
        if (port === '' || port === '80' || port === '443') {
            return `${protocol}//${hostname}/api`;
        }
        
        // Development: use same host and port
        if (isDevelopment) {
            return `${protocol}//${hostname}:${port}/api`;
        }
        
        // Production: use environment-specific URL
        return `${protocol}//${hostname}/api`;
    };
    
    return {
        // Environment
        environment: isDevelopment ? 'development' : 'production',
        isDevelopment,
        isProduction,
        
        // API Configuration
        apiBaseUrl: getApiBaseUrl(),
        apiTimeout: 30000, // 30 seconds
        
        // Authentication
        tokenKey: 'authToken',
        tokenExpiry: 24 * 60 * 60 * 1000, // 24 hours in milliseconds
        
        // UI Configuration
        dateFormat: 'YYYY-MM-DD',
        currencySymbol: '₹',
        defaultCurrency: 'INR',
        
        // Pagination
        defaultPageSize: 20,
        maxPageSize: 100,
        
        // Feature Flags
        enableDebugMode: isDevelopment,
        enableConsoleLogging: isDevelopment,
        
        // Get full API endpoint URL
        getApiUrl(endpoint) {
            // Remove leading slash if present
            const cleanEndpoint = endpoint.startsWith('/') ? endpoint.slice(1) : endpoint;
            return `${this.apiBaseUrl}/${cleanEndpoint}`;
        },
        
        // Get authorization header
        getAuthHeader() {
            const token = localStorage.getItem(this.tokenKey);
            return token ? { 'Authorization': `Bearer ${token}` } : {};
        },
        
        // Log message (only in development)
        log(...args) {
            if (this.enableConsoleLogging) {
                console.log('[Config]', ...args);
            }
        },
        
        // Display current configuration
        displayConfig() {
            if (this.enableDebugMode) {
                console.log('%c Configuration ', 'background: #667eea; color: white; font-weight: bold; padding: 5px 10px;');
                console.table({
                    'Environment': this.environment,
                    'API Base URL': this.apiBaseUrl,
                    'Debug Mode': this.enableDebugMode,
                    'Currency': this.defaultCurrency,
                    'Token Key': this.tokenKey
                });
            }
        }
    };
})();

// Display configuration on load (development only)
if (Config.enableDebugMode) {
    Config.displayConfig();
}

// Export for use in other scripts
window.AppConfig = Config;
