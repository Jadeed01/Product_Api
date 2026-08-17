"""URL routing for the mainapp application.

This module defines all URL patterns for the mainapp. These patterns are
included in the main project URLs, so the product_list view is accessible
at the root path (/).
"""

from django.urls import path
from .views import product_list

# URL patterns for mainapp
urlpatterns = [
    # Root path: displays the product list from DummyJSON API
    # URL: http://localhost:8000/
    # Name: 'product_list' can be used with {% url 'product_list' %} in templates
    path('', product_list, name='product_list'),
]