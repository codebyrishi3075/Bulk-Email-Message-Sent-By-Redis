from django.urls import path
from django.views.generic import TemplateView
from . import views

urlpatterns = [
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('csv/upload/', views.upload_csv, name='upload_csv'),
    path('csv/send_message/', views.sent_message, name='send_message'),
    path('csv/task_status/<str:task_id>/', views.task_status, name='task_status'),
]
