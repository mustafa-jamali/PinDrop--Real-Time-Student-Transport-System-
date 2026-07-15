from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .decorators import role_required

@login_required
def dashboard_redirect(request):
    # User ki role ke mutabiq sahi view par bhejna
    if request.user.role == 'SUPER_ADMIN':
        return redirect('super_admin_dashboard')
    elif request.user.role == 'SCHOOL_ADMIN':
        return redirect('school_admin_dashboard')
    elif request.user.role == 'DRIVER':
        return redirect('driver_dashboard')
    elif request.user.role == 'PARENT':
        return redirect('parent_dashboard')
    return redirect('login')

# Role specific dashboards (Abhi sirf text return karenge testing ke liye)
@login_required
@role_required(allowed_roles=['SCHOOL_ADMIN'])
def school_admin_dashboard(request):
    return render(request, 'dashboards/school_admin.html')

@login_required
@role_required(allowed_roles=['DRIVER'])
def driver_dashboard(request):
    return render(request, 'dashboards/driver.html')