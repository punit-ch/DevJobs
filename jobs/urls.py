from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('post-job/', views.create_job, name='create_job'),
      ]