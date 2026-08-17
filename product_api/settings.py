"""
Django settings for product_api project.

This configuration file contains all Django settings for the product_api application.
Settings are organized into logical sections and use environment variables for 
sensitive configuration values.

Key Features:
- Environment-based configuration using python-decouple
- Security-first approach with externalized secrets
- Production-ready email configuration
- SQLite database for development

For more information:
https://docs.djangoproject.com/en/6.1/topics/settings/
https://docs.djangoproject.com/en/6.1/ref/settings/
"""

from pathlib import Path
import os
from decouple import config, Csv

# ============================================================================
# PATH CONFIGURATION
# ============================================================================

# Build paths inside the project like this: BASE_DIR / 'subdir'.
# BASE_DIR will point to the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent


# ============================================================================
# SECURITY SETTINGS (Development vs Production)
# ============================================================================
# See https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/

# SECRET_KEY: Used for cryptographic signing
# CRITICAL: This value is used to sign session cookies and password reset tokens.
# In production, this MUST be a long, random, and unique string stored securely.
# Never commit actual SECRET_KEY to version control - use environment variables.
# Loading from .env file via python-decouple
SECRET_KEY = config('SECRET_KEY', default='django-insecure-dev-key-change-in-production')

# DEBUG: Controls how Django handles errors and displays information
# CRITICAL: Set to False in production to prevent exposing sensitive information.
# When DEBUG=True, Django displays full stack traces and settings in error pages.
# This should ONLY be True during development.
DEBUG = config('DEBUG', default=True, cast=bool)

# ALLOWED_HOSTS: List of allowed domain names/IP addresses
# Prevents HTTP Host header attacks by validating the request's Host header.
# In production, add your actual domain names (e.g., 'example.com', 'www.example.com')
# Load as comma-separated values from .env and convert to Python list using Csv()
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1', cast=Csv())


# ============================================================================
# APPLICATION DEFINITION
# ============================================================================

# INSTALLED_APPS: List of Django apps included in this project
# Django apps provide functionality for database models, admin interface, 
# authentication, sessions, etc.
INSTALLED_APPS = [
    # Django contrib apps (built-in Django functionality)
    'django.contrib.admin',  # Django admin interface (/admin/)
    'django.contrib.auth',  # User authentication system
    'django.contrib.contenttypes',  # Content type framework (for permissions)
    'django.contrib.sessions',  # Session framework (stores user sessions)
    'django.contrib.messages',  # Messaging framework (for flash messages)
    'django.contrib.staticfiles',  # Static files management (CSS, JS, images)
    
    # Custom apps
    'mainapp'  # Our main application for product display
]

# MIDDLEWARE: Ordered list of middleware components
# Middleware processes every request/response in the order listed.
# Think of it as layers that HTTP requests pass through before reaching views.
MIDDLEWARE = [
    # SecurityMiddleware: Adds security-related HTTP headers
    'django.middleware.security.SecurityMiddleware',
    
    # SessionMiddleware: Enables session support (user login/logout)
    'django.contrib.sessions.middleware.SessionMiddleware',
    
    # CommonMiddleware: Handles URL rewriting, encoding, and other common tasks
    'django.middleware.common.CommonMiddleware',
    
    # CsrfViewMiddleware: Protects against Cross-Site Request Forgery attacks
    'django.middleware.csrf.CsrfViewMiddleware',
    
    # AuthenticationMiddleware: Associates users with requests
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    
    # MessageMiddleware: Enables the messaging framework for flash messages
    'django.contrib.messages.middleware.MessageMiddleware',
    
    # XFrameOptionsMiddleware: Prevents clickjacking attacks by controlling X-Frame-Options header
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# ROOT_URLCONF: Points to the main URL configuration module
ROOT_URLCONF = 'product_api.urls'

# ============================================================================
# TEMPLATES CONFIGURATION
# ============================================================================

# TEMPLATES: Configuration for Django's template engine
# Defines how Django finds and renders HTML templates
TEMPLATES = [
    {
        # BACKEND: The template engine to use
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        
        # DIRS: List of directories where Django looks for templates
        # Empty list means Django only looks in app template directories
        'DIRS': [],
        
        # APP_DIRS: If True, Django looks for templates in each app's 'templates' folder
        # This allows organizing templates within each app
        'APP_DIRS': True,
        
        # OPTIONS: Additional options for the template engine
        'OPTIONS': {
            # context_processors: Functions that add variables available to all templates
            'context_processors': [
                # Adds the request object to template context
                'django.template.context_processors.request',
                
                # Adds the current authenticated user to template context
                'django.contrib.auth.context_processors.auth',
                
                # Adds the messages framework data to template context
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# WSGI_APPLICATION: Points to the WSGI application object
WSGI_APPLICATION = 'product_api.wsgi.application'


# ============================================================================
# DATABASE CONFIGURATION
# ============================================================================
# https://docs.djangoproject.com/en/6.1/ref/settings/#databases

# DATABASES: Dictionary of database configurations
# The 'default' database is used by Django ORM for model operations
DATABASES = {
    'default': {
        # ENGINE: The database backend to use
        # Options: postgresql, mysql, sqlite3, oracle
        # SQLite is suitable for development but not recommended for production
        'ENGINE': 'django.db.backends.sqlite3',
        
        # NAME: Path to the database file (for SQLite)
        # For other databases, this would be the database name
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# ============================================================================
# PASSWORD VALIDATION
# ============================================================================
# https://docs.djangoproject.com/en/6.1/ref/settings/#auth-password-validators

# AUTH_PASSWORD_VALIDATORS: List of password validation functions
# These validators are applied when users create or change passwords
# They ensure passwords meet minimum security requirements
AUTH_PASSWORD_VALIDATORS = [
    {
        # Checks if password is too similar to user's personal information
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        # Enforces minimum password length (default: 8 characters)
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        # Rejects passwords that are in Django's list of common passwords
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        # Rejects passwords that consist entirely of numbers
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# ============================================================================
# INTERNATIONALIZATION (i18n)
# ============================================================================
# https://docs.djangoproject.com/en/6.1/topics/i18n/

# LANGUAGE_CODE: Default language for the application
# Format: language-COUNTRY (e.g., 'en-us', 'es-es', 'fr-fr')
LANGUAGE_CODE = 'en-us'

# TIME_ZONE: Default timezone for the application
# Use standard timezone names from pytz (e.g., 'UTC', 'US/Eastern', 'Europe/London')
# Django will convert all times to this timezone internally
TIME_ZONE = 'UTC'

# USE_I18N: Enable internationalization support
# When True, Django will translate strings marked with gettext() function
USE_I18N = True

# USE_TZ: Enable timezone-aware datetime handling
# When True, Django stores datetimes in UTC and converts to user's timezone
USE_TZ = True


# ============================================================================
# STATIC FILES (CSS, JavaScript, Images)
# ============================================================================
# https://docs.djangoproject.com/en/6.1/howto/static-files/

# STATIC_URL: The URL prefix for serving static files
# Example: CSS files at '/static/css/style.css' are served from STATIC_ROOT/css/style.css
# To collect static files in production, run: python manage.py collectstatic
STATIC_URL = 'static/'


# ============================================================================
# EMAIL CONFIGURATION
# ============================================================================
# https://docs.djangoproject.com/en/6.1/topics/email/#topic-email-configuration

# EMAIL_BACKEND: The backend used for sending emails
# Options:
#   - django.core.mail.backends.console.EmailBackend (prints to console, development only)
#   - django.core.mail.backends.smtp.EmailBackend (sends via SMTP server, production)
#   - django.core.mail.backends.filebased.EmailBackend (saves to files)
# Default (console backend) is perfect for development as it shows emails in the console
EMAIL_BACKEND = config('EMAIL_BACKEND', default='django.core.mail.backends.console.EmailBackend')

# EMAIL_HOST: The SMTP server hostname for sending emails
# Examples:
#   - 'localhost' for local email services (Mailhog, MailCatcher)
#   - 'smtp.gmail.com' for Gmail
#   - 'smtp.sendgrid.net' for SendGrid
EMAIL_HOST = config('EMAIL_HOST', default='localhost')

# EMAIL_PORT: The SMTP server port number
# Common ports:
#   - 1025: Mailhog (local development email server)
#   - 587: Standard SMTP port with TLS (recommended for production)
#   - 465: SMTP port with SSL
#   - 25: Direct SMTP (older, less secure)
EMAIL_PORT = config('EMAIL_PORT', default=1025, cast=int)

# EMAIL_USE_TLS: Whether to use TLS (Transport Layer Security) for SMTP connections
# Should be True for production to encrypt email transmission
# False for local development servers like Mailhog
EMAIL_USE_TLS = config('EMAIL_USE_TLS', default=False, cast=bool)
