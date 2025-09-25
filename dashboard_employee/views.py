from django.shortcuts import render, redirect
from .models import LeaveData
from loginapp.models import CustomUser
from loginapp.models import Token
from django.http import JsonResponse
from datetime import  datetime,date,timedelta

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')

    user = CustomUser.objects.get(id = request.user.id)
    start_date = None
    end_date = None
    auth_token = request.session.get('auth_token', None)
    if request.method == "POST":
        # Get the date range from the form
        date_range = request.POST.get("date_range")
        
        if date_range:
            # Split the date range into start and end dates
            dates = date_range.split(" to ")
            if len(dates) == 2:
                start_date = datetime.strptime(dates[0], "%Y-%m-%d").date()
                end_date = datetime.strptime(dates[1], "%Y-%m-%d").date()
    
    if auth_token:
        try:
            token = Token.objects.get(token=auth_token)
            if token.is_expired():
                return JsonResponse({'error': 'Token has expired'}, status=401)
        except Token.DoesNotExist:
            return JsonResponse({'error': 'Invalid token'}, status=401)
    # Render the dashboard.html template
    context = {
        'user' :user,
        'token': auth_token ,
        'start_date': start_date,
        'end_date': end_date,
    }
    return render(request, 'dashboard.html',context )