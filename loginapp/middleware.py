from django.http import JsonResponse
from django.utils import timezone
from .models import Token

class TokenExpirationMiddleware:
    """
    Middleware that checks if the user's token has expired.
    If expired, return an error response.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Get the token from the session
        token_value = request.session.get('auth_token')
        
        if token_value:
            try:
                # Get the token object from the database
                token = Token.objects.get(token=token_value)
                
                # Check if the token is expired
                if token.is_expired():
                    # Return a response indicating the token is expired
                    return JsonResponse({'error': 'Token expired'}, status=401)
            except Token.DoesNotExist:
                # Return a response indicating the token is invalid
                return JsonResponse({'error': 'Invalid token'}, status=401)
        
        # Proceed with the request if the token is valid or not present
        response = self.get_response(request)
        return response
