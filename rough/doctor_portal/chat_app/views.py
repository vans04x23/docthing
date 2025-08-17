from django.shortcuts import render
def chat_room(request, appointment_id): 
    return render(request, 'chat_app/chat_room.html', {'appointment_id': appointment_id}) 
# Create your views here.
