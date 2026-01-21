from django.urls import path
from . import views

urlpatterns = [
    path('', views.applicant_list, name='applicant_list'),
]
