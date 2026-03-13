from django.urls import path
from .views import get_meetings, create_meeting, meeting_detail 

urlpatterns = [
    path('meetings/', get_meetings, name='get_meetings'),
    path('create_meeting', create_meeting, name='create_meeting'),
    path('meetings/<int:pk>', meeting_detail, name='meeting_detail')
]