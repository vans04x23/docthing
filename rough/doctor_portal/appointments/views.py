from django.shortcuts import render, redirect, get_object_or_404 
from django.contrib.auth.decorators import login_required 
from datetime import date 
from .models import Appointment 
from .forms import AppointmentDecisionForm 
 
@login_required 
def doctor_dashboard(request): 
    today = date.today() 
    appointments = Appointment.objects.filter(doctor=request.user, date=today, 
status='PENDING') 
 
    if request.method == 'POST': 
        form = AppointmentDecisionForm(request.POST) 
        if form.is_valid(): 
            appt = get_object_or_404(Appointment, id=form.cleaned_data['appointment_id']) 
            appt.status = form.cleaned_data['decision'] 
            appt.save() 
            if appt.status == 'ACCEPTED': 
                return redirect(f"/chat/{appt.id}/") 
        return redirect('doctor_dashboard') 
 
    return render(request, 'appointments/doctor_dashboard.html', {'appointments': 
appointments})
# Create your views here.
