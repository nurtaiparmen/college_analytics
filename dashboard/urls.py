from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='dashboard'),
    path('api/data/', views.get_analytics_data, name='api_data'),
    path('api/github-push/', views.deploy_to_github, name='github_push'),
]