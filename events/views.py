from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Event, Registration

def event_list(request):
    """Event list page"""
    events = Event.objects.filter(status='approved').order_by('-created_at')
    return render(request, 'events/event_list.html', {'events': events})

def event_detail(request, event_id):
    """Event detail page"""
    event = get_object_or_404(Event, id=event_id, status='approved')
    is_registered = False
    if request.user.is_authenticated:
        is_registered = Registration.objects.filter(
            user=request.user, 
            event=event, 
            status='registered'
        ).exists()
    
    return render(request, 'events/event_detail.html', {
        'event': event,
        'is_registered': is_registered
    })

@login_required
def register_event(request, event_id):
    """Event registration"""
    if request.method == 'POST':
        event = get_object_or_404(Event, id=event_id, status='approved')
        registration, created = Registration.objects.get_or_create(
            user=request.user,
            event=event,
            defaults={'status': 'registered'}
        )
        
        if created:
            return JsonResponse({'success': True, 'message': 'Registration successful'})
        else:
            return JsonResponse({'success': False, 'message': 'You have already registered for this event'})
    
    return JsonResponse({'success': False, 'message': 'Invalid request'})