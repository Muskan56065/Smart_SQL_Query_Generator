



from django.urls import path
from . import views

urlpatterns = [
    path('', views.generator_dashboard, name='generator_dashboard'),
    path('history/', views.query_history, name='query_history'),
    path('settings/', views.generator_settings, name='generator_settings'),
]
