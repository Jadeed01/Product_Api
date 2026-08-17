# Product API Project

## 📋 Project Overview

This Django project displays a list of products fetched from the DummyJSON API in a modern, responsive grid layout. It includes robust error handling, environment-based configuration, and security best practices.

## 🏗️ Project Structure

```
Product-Api/
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (development)
├── .env.example              # Template for environment variables
├── .gitignore                # Git ignore rules
│
├── mainapp/                   # Main Django application
│   ├── __init__.py
│   ├── admin.py              # Django admin configuration
│   ├── apps.py               # App configuration
│   ├── models.py             # Database models (empty for now)
│   ├── tests.py              # Unit tests
│   ├── urls.py               # URL routing for mainapp
│   ├── views.py              # View functions and logic
│   ├── migrations/           # Database migrations
│   │   └── __init__.py
│   └── templates/
│       └── mainapp/
│           └── product_list.html  # Product listing template
│
└── product_api/              # Project configuration
    ├── __init__.py
    ├── asgi.py               # ASGI configuration for async servers
    ├── settings.py           # Django settings (database, apps, etc.)
    ├── urls.py               # Main URL routing
    └── wsgi.py               # WSGI configuration for production servers
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download the project**

2. **Create a virtual environment** (recommended)

   ```bash
   python -m venv venv

   # Activate on Windows:
   venv\Scripts\activate

   # Activate on macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   ```bash
   # Copy .env.example to .env and update as needed
   cp .env.example .env
   ```

5. **Run migrations** (creates database tables)

   ```bash
   python manage.py migrate
   ```

6. **Start the development server**

   ```bash
   python manage.py runserver
   ```

   The application will be available at `http://localhost:8000/`

## 🔧 Configuration

### Environment Variables

The project uses environment variables for configuration. Create a `.env` file in the project root:

```env
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here-change-in-production
ALLOWED_HOSTS=localhost,127.0.0.1

# Email Configuration
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=localhost
EMAIL_PORT=1025
EMAIL_USE_TLS=False
```

**Important Security Notes:**

- `DEBUG=False` in production (prevents exposing sensitive information)
- `SECRET_KEY` must be a long, random string in production
- `ALLOWED_HOSTS` must list your domain names in production

## 📚 Key Features

### Views (`mainapp/views.py`)

- **`product_list(request)`**: Fetches products from DummyJSON API and displays them
  - Implements comprehensive error handling
  - Handles connection errors, timeouts, and API errors
  - Displays user-friendly error messages
  - 5-second timeout to prevent hanging requests

### URL Routes

- `/` - Displays all products

### Templates (`mainapp/templates/mainapp/product_list.html`)

- Responsive grid layout
- Dark theme with cyan accent color
- Displays product information (image, price, rating, category)
- Error message display
- Fallback for missing product images
- Mobile-friendly design

## 🛡️ Security Features

1. **CSRF Protection**: All forms automatically include CSRF tokens
2. **XFrame Protection**: Prevents clickjacking attacks
3. **Security Middleware**: Adds security-related HTTP headers
4. **Password Validation**: Strong password requirements for authentication
5. **Environment Variables**: Sensitive data stored outside code
6. **Session Security**: Secure session handling

## 🐛 Error Handling

The application gracefully handles:

- **Connection Errors**: Network connectivity issues
- **Timeout Errors**: API requests that take too long
- **HTTP Errors**: Invalid API responses (4xx, 5xx)
- **JSON Parsing Errors**: Malformed API responses
- **General Exceptions**: Unexpected errors

All errors are displayed to the user with helpful messages.

## 📦 Dependencies

- **Django 6.1**: Web framework
- **requests 2.32.3**: HTTP client for API calls
- **python-decouple 3.8**: Environment variable management

## 💾 Database

- **SQLite** (default): Lightweight database for development
- Located at `db.sqlite3` in the project root

For production, consider using PostgreSQL or MySQL.

## 🧪 Testing

Run the test suite:

```bash
python manage.py test
```

## 📝 Code Comments

All code has been thoroughly commented with explanations:

- **Views**: Detailed docstrings and inline comments
- **Settings**: Comprehensive section headers and configuration explanations
- **URLs**: Clear documentation of routes and their purposes
- **Templates**: HTML with descriptive class names and structure

## 🚢 Deployment Checklist

Before deploying to production:

- [ ] Set `DEBUG = False` in `.env`
- [ ] Generate a secure `SECRET_KEY`
- [ ] Update `ALLOWED_HOSTS` with your domain names
- [ ] Switch to production database (PostgreSQL/MySQL)
- [ ] Use production email backend (SMTP)
- [ ] Configure static files serving (CloudFront, S3, Nginx, etc.)
- [ ] Set up HTTPS/SSL certificate
- [ ] Use a production WSGI server (Gunicorn, uWSGI, etc.)
- [ ] Set up proper logging and monitoring
- [ ] Configure database backups

## 🔗 Useful Resources

- [Django Documentation](https://docs.djangoproject.com/en/6.1/)
- [DummyJSON API](https://dummyjson.com/)
- [Python Requests Library](https://requests.readthedocs.io/)
- [Django Security](https://docs.djangoproject.com/en/6.1/topics/security/)

## 📄 License

This project is provided as-is for educational purposes.

## 👤 Author

Created as a demonstration of Django best practices and security implementations.
