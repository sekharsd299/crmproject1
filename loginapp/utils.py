# utils.py
from datetime import timedelta
from django.utils.timezone import now
from .models import Token

TOKEN_EXPIRY_TIME = timedelta(hours=1)  # Set token validity duration

def create_or_refresh_token(user):
    """
    Create a new token for the user or refresh if an existing token is expired.
    """
    if hasattr(user, 'auth_token'):
        token = user.auth_token
        if token.is_expired():
            token.token = uuid.uuid4()
            token.expires_at = now() + TOKEN_EXPIRY_TIME
            token.save()
    else:
        token = Token.objects.create(
            user=user,
            token=uuid.uuid4(),
            expires_at=now() + TOKEN_EXPIRY_TIME,
        )
    return token
