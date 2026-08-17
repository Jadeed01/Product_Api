"""Views for displaying products from external API."""
import requests
from django.shortcuts import render
from django.contrib import messages


def product_list(request):
    """Fetch and display products from DummyJSON API.
    
    This view fetches a list of products from the DummyJSON API and renders them
    in a grid layout. It includes comprehensive error handling for various failure
    scenarios such as connection errors, timeouts, and API errors.
    
    Args:
        request (HttpRequest): The HTTP request object
        
    Returns:
        HttpResponse: Rendered HTML template with products or error message
    """
    # Initialize products list and error message
    products = []
    error = None
    
    try:
        # Make a GET request to the DummyJSON API with a 5-second timeout
        # timeout=5 prevents the request from hanging indefinitely
        response = requests.get('https://dummyjson.com/products', timeout=5)
        
        # Raise an exception for HTTP error status codes (4xx, 5xx)
        response.raise_for_status()
        
        # Parse the JSON response and extract the products list
        data = response.json()
        products = data.get('products', [])  # Default to empty list if 'products' key doesn't exist
        
    # Handle connection errors (network issues, DNS resolution failures)
    except requests.exceptions.ConnectionError:
        error = 'Unable to connect to the products API. Please try again later.'
        
    # Handle timeout errors (API took too long to respond)
    except requests.exceptions.Timeout:
        error = 'The request to the products API timed out. Please try again.'
        
    # Handle HTTP error codes (4xx, 5xx responses)
    except requests.exceptions.HTTPError as e:
        error = f'API Error: {e.response.status_code}'
        
    # Handle invalid JSON response from API
    except ValueError:
        error = 'Invalid response format from API'
        
    # Catch any other unexpected exceptions
    except Exception as e:
        error = f'An unexpected error occurred: {str(e)}'
    
    # If an error occurred, add it to the Django messages framework
    # This allows the template to display the error message to the user
    if error:
        messages.error(request, error)
    
    # Prepare context data to be passed to the template
    context = {
        'products': products,  # List of products to display
        'error': error  # Error message (if any) to display in the template
    }
    
    # Render the template with the context data
    return render(request, 'mainapp/product_list.html', context)