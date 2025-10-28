# Configuration settings for the application

import os

class Config:
    # API keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # Database connection settings
    VECTOR_DB_URL = os.getenv("VECTOR_DB_URL")
    VECTOR_DB_API_KEY = os.getenv("VECTOR_DB_API_KEY")
    
    # Other environment variables
    NEWS_API_URL = os.getenv("NEWS_API_URL")
    SCRAPER_TIMEOUT = int(os.getenv("SCRAPER_TIMEOUT", 10))  # Default timeout is 10 seconds
    
    # Logging configuration
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")  # Default log level is INFO

    # Application settings
    DEBUG = os.getenv("DEBUG", "False") == "True"  # Convert string to boolean
    PORT = int(os.getenv("PORT", 5000))  # Default port is 5000