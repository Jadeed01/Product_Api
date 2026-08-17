"""
URL configuration for product_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
"""URL configuration for the product_api project.

This module defines the main URL routing for the Django application.
It includes:
- Admin panel at /admin/
- Mainapp URLs routed from the root path
"""

from django.contrib import admin
from django.urls import path, include

# URL patterns for the entire Django project
urlpatterns = [
    # Django admin interface accessible at /admin/
    path('admin/', admin.site.urls),
    
    # Include mainapp URLs at the root path (e.g., /products/ becomes just /product_list/)
    # This imports all URL patterns from mainapp.urls and prefixes them with ''
    path('', include('mainapp.urls'))
]
