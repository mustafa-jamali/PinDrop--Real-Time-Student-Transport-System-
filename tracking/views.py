from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
import json

# Existing Models Import (Ensure correct paths)
from routes.models import Trip
from drivers.models import Driver
from .models import BusLocation

# 1. Driver Login View
def driver_login_view(request):
    if request.user.is_authenticated:
        return redirect('driver_dashboard')
        
    error_message = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            try:
                driver = Driver.objects.get(user=user)
                login(request, user)
                return redirect('driver_dashboard')
            except Driver.DoesNotExist:
                if user.is_staff:
                    login(request, user)
                    return redirect('driver_dashboard')
                error_message = "Aap ka account kisi Driver profile se linked nahi hai!"
        else:
            error_message = "Invalid Username or Password!"
            
    return render(request, 'tracking/driver_login.html', {'error': error_message})

# 2. Logout View
def driver_logout_view(request):
    logout(request)
    return redirect('driver_login')

# 3. Protected Driver Dashboard
@login_required(login_url='driver_login')
def driver_dashboard_view(request):
    driver = None
    try:
        driver = Driver.objects.get(user=request.user)
    except Driver.DoesNotExist:
        driver = Driver.objects.first()

    active_trip = None
    if driver:
        active_trip = Trip.objects.filter(driver=driver, is_active=True).first()
    
    context = {
        'driver': driver,
        'active_trip': active_trip
    }
    return render(request, 'tracking/driver_dashboard.html', context)

# 4. Map page ko render karne ka view
def student_tracker_view(request, trip_id):
    return render(request, 'tracking/student_tracker.html', {'trip_id': trip_id})

# 5. Latest coordinates return karne wali API
def get_latest_location_api(request, trip_id):
    location_log = BusLocation.objects.filter(trip_id=trip_id).order_by('-timestamp').first()

    if location_log:
        return JsonResponse({
            'status': 'success',
            'latitude': location_log.latitude,
            'longitude': location_log.longitude,
            'speed': location_log.speed,
            'timestamp': location_log.timestamp.strftime('%I:%M:%S %p')
        })
    else:
        return JsonResponse({'status': 'error', 'message': 'No location history found for this trip'}, status=404)

# 6. Location Update API (POST) for Driver App/Dashboard
@csrf_exempt
def update_location_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            trip_id = data.get('trip_id')
            latitude = data.get('latitude')
            longitude = data.get('longitude')
            speed = data.get('speed', 0.0)

            trip = get_object_or_404(Trip, id=trip_id)
            
            BusLocation.objects.create(
                trip=trip,
                latitude=latitude,
                longitude=longitude,
                speed=speed
            )
            return JsonResponse({'status': 'success', 'message': 'Location logged successfully'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Only POST method allowed'}, status=405)

# 7. Parent Login View
def parent_login_view(request):
    if request.user.is_authenticated and not hasattr(request.user, 'driver'):
        return redirect('parent_dashboard')
        
    error_message = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Yahan hum assume kar rahe hain ke Parent profile linked hai ya student ke credentials hain
            login(request, user)
            return redirect('parent_dashboard')
        else:
            error_message = "Invalid Username or Password!"
            
    return render(request, 'tracking/parent_login.html', {'error': error_message})

# 8. Parent Dashboard View
@login_required(login_url='parent_login')
def parent_dashboard_view(request):
    # Yahan hum bache ki active trip details fetch karenge
    # For now, testing ke liye hum database se pehli active trip utha lete hain
    active_trip = Trip.objects.filter(is_active=True).first()
    
    context = {
        'active_trip': active_trip,
    }
    return render(request, 'tracking/parent_dashboard.html', context)

from django.db.models import Count
from django.contrib.admin.views.decorators import staff_member_required

# 9. Central Admin Dashboard View
@staff_member_required(login_url='driver_login') # Staff/Admin users ke liye secure bypass
def admin_dashboard_view(request):
    # Total stats calculate karna analytics cards ke liye
    total_trips_count = Trip.objects.count()
    active_trips = Trip.objects.filter(is_active=True).select_related('route', 'bus', 'driver__user')
    active_trips_count = active_trips.count()
    
    # Context data pass karna template ko
    context = {
        'total_trips': total_trips_count,
        'active_trips_count': active_trips_count,
        'active_trips': active_trips,
    }
    return render(request, 'tracking/admin_dashboard.html', context)