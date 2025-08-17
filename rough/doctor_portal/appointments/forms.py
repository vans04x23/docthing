from django import forms 
 
class AppointmentDecisionForm(forms.Form): 
    appointment_id = forms.IntegerField(widget=forms.HiddenInput()) 
    decision = forms.CharField(widget=forms.HiddenInput())