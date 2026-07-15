from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from students.models import Student
from routes.models import Trip
from .models import Attendance
import json

# Scanner Page ka main View
def QR_scanner_view(request):
    return render(request, 'attendance/scanner.html')

# QR Code scan hone par data accept karne ki API
@csrf_exempt
def mark_attendance_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            qr_data = data.get('qr_data')  # Expected format: "PinDrop-Student-ID: <id>"
            trip_id = data.get('trip_id')
            status_type = data.get('status') # 'PICKED' ya 'DROPPED'

            if not qr_data or not trip_id:
                return JsonResponse({'status': 'error', 'message': 'Missing data'}, status=400)

            # QR string se Student ID nikalna
            try:
                student_id = qr_data.split("PinDrop-Student-ID: ")[1].strip()
                student = Student.objects.get(id=student_id)
            except (IndexError, Student.DoesNotExist):
                return JsonResponse({'status': 'error', 'message': 'Invalid Student QR Code'}, status=400)

            # Trip fetch karna
            try:
                trip = Trip.objects.get(id=trip_id, is_active=True)
            except Trip.DoesNotExist:
                return JsonResponse({'status': 'error', 'message': 'Active Trip nahi mili'}, status=400)

            # Attendance log record karna
            attendance = Attendance.objects.create(
                student=student,
                trip=trip,
                status=status_type,
                scanned_by=request.user.username if request.user.is_authenticated else "Scanner Device"
            )

            return JsonResponse({
                'status': 'success',
                'message': f'{student.first_name} {student.last_name} ki attendance ({status_type}) mark ho gayi hai!'
            })

        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
            
    return JsonResponse({'status': 'error', 'message': 'Only POST allowed'}, status=405)