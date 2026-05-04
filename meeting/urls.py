from django.urls import path
from . import views

#urlpatterns = [
#    path('<int:pk>/', views.meeting_detail, name='meeting_detail'),
#    path('<int:pk>/pdf/', views.download_meeting_pdf, name='meeting_pdf'),
#]

from django.urls import path
from . import views

urlpatterns = [
    # This matches: /meetings/2/
    path('<int:pk>/', views.meeting_detail, name='meeting_detail'),
    # This matches: /meetings/2/pdf/
    path('<int:pk>/pdf/', views.download_meeting_pdf, name='meeting_pdf'),
]
