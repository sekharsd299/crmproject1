from django.shortcuts import redirect, render  
from django.utils import timezone  
from loginapp.models import Token
from django.http import JsonResponse
from loginapp.models import CustomUser
from django.utils.text import slugify

def dashboard(request):  
    if not request.user.is_authenticated:
        return redirect('login')
    
    role = request.user.role
    menu_items = []

    if role == "admin":
        menu_items = [
            {"name": "Dashboard", "url": "/dashboard", "icon": "fa fa-dashboard"},
            {"name": "Settings", "url": "/settings", "icon": "fa fa-cogs"},
            {"name": "Manage Users", "url": "/users", "icon": "fa fa-users"},
        ]
    elif role == "manager":
        menu_items = [
            {"name": "Dashboard", "url": "/dashboard", "icon": "fa fa-dashboard"},
            {"name": "Reports", "url": "/reports", "icon": "fa fa-chart-bar"},
        ]
    elif role == "employee":
        menu_items = [
            {"name": "Dashboard", "url": "/dashboard", "icon": "fa fa-dashboard"},
        ]
    login_time = timezone.now().strftime("%d - %m - %Y (%H:%M %p)")  
    auth_token = request.session.get('auth_token', None)
    user = CustomUser.objects.get(id=request.user.id)
    if auth_token:
        try:
            token = Token.objects.get(token=auth_token)
            if token.is_expired():
                return JsonResponse({'error': 'Token has expired'}, status=401)
        except Token.DoesNotExist:
            return JsonResponse({'error': 'Invalid token'}, status=401)
    # Pass token to the template if needed
    context = {
        'token': auth_token ,
        'login_time': login_time ,
        'user':user ,
        'menu_items' :menu_items,
    }
    return render(request, 'sidebar.html',  context)
