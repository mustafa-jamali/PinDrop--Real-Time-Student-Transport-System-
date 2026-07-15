from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from routes.models import Trip
from .models import BusLocation
import json

@csrf_exempt
def update_location_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            trip_id = data.get('trip_id')
            latitude = data.get('latitude')
            longitude = data.get('longitude')
            speed = data.get('speed', 0.0)

            if not trip_id or latitude is None or longitude is None:
                return JsonResponse({'status': 'error', 'message': 'Missing fields'}, status=400)

            # Check karein ke trip active hai ya nahi
            try:
                trip = Trip.objects.get(id=trip_id, is_active=True)
            except Trip.DoesNotExist:
                return JsonResponse({'status': 'error', 'message': 'Active Trip nahi mili'}, status=404)

            # Location record insert karein
            location_record = BusLocation.objects.create(
                trip=trip,
                latitude=float(latitude),
                longitude=float(longitude),
                speed=float(speed)
            )

            return JsonResponse({
                'status': 'success', 
                'message': 'Location updated successfully!',
                'location_id': location_record.id
            })

        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)

    return JsonResponse({'status': 'error', 'message': 'Only POST allowed'}, status=405)

from django.shortcuts import render

# Driver Dashboard View
def driver_dashboard_view(request):
    # Testing ke liye abhi hum direct template return kar rahe hain
    # Baad mein isme active trip verification ka logic daal denge
    return render(request, 'tracking/driver_dashboard.html')

# Isay tracking/views.py ke top par imports mein check kar lein agar pehle se add na ho
from django.shortcuts import get_object_or_404

# Map page ko render karne ka view
def student_tracker_view(request, trip_id):
    return render(request, 'tracking/student_tracker.html', {'trip_id': trip_id})

# Latest coordinates return karne wali API
def get_latest_location_api(request, trip_id):
    # Active trip ki latest location record uthana
    location_log = BusLocation.objects.filter(trip_id=trip_id).order_set().first() if hasattr(BusLocation.objects, 'order_set') else BusLocation.objects.filter(trip_id=trip_id).first()
    
    # Standard approach handling latest entry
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