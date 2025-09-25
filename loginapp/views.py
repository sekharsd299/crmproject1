from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, CustomAuthenticationForm
from django.contrib.auth import logout
from .models import Token
from django.http import JsonResponse
from django.utils.timezone import now, timedelta
import uuid
from django.utils.http import  url_has_allowed_host_and_scheme

def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            return redirect('home')  # Replace 'home' with your desired URL
    else:
        form = CustomUserCreationForm()
    return render(request, 'login/register.html', {'form': form})

def create_or_refresh_token(user):
    # Delete any existing token for the user
    Token.objects.filter(user=user).delete()
    
    # Create a new token
    token = Token.objects.create(
        user=user,
        token=str(uuid.uuid4()),
        expires_at=now() + timedelta(hours=1)  # Token expires in 1 hour
    )
    return token

def refresh_token_view(request):
    token_value = request.session.get('auth_token')
    
    if token_value:
        try:
            token = Token.objects.get(token=token_value)
            
            if token.is_expired():
                # Generate a new token and set it in session
                new_token = create_or_refresh_token(token.user)  # You can create a function for this
                request.session['auth_token'] = new_token.token
                return JsonResponse({'message': 'Token refreshed', 'new_token': new_token.token})
            else:
                return JsonResponse({'message': 'Token is still valid', 'token': token.token})
        except Token.DoesNotExist:
            return JsonResponse({'error': 'Invalid token'}, status=401)
    
    return JsonResponse({'error': 'No token found'}, status=400)
    
def login_view(request):
    if request.method == "POST":
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            email = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, email=email, password=password)

            if user is not None:
                login(request, user)
                token = create_or_refresh_token(user)
                # Store token in session or cookies as needed
                request.session['auth_token'] = token.token
                return redirect('sidebar')  # Simple redirect to test if the issue is with the URL
            else:
                return JsonResponse({'error': 'Invalid credentials'}, status=400)

    else:
        form = CustomAuthenticationForm()
    return render(request, 'login/login.html', {'form': form})

def home_view(request):
    # Optional: Retrieve token from session
    auth_token = request.session.get('auth_token', None)
    if auth_token:
        try:
            token = Token.objects.get(token=auth_token)
            if token.is_expired():
                return JsonResponse({'error': 'Token has expired'}, status=401)
        except Token.DoesNotExist:
            return JsonResponse({'error': 'Invalid token'}, status=401)
    # Pass token to the template if needed
    context = {
        'token': auth_token,
    }
    return render(request, 'login/home.html', context)


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')  # Replace 'login' with your login URL
