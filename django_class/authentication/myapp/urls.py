from django.urls import path
from myapp.views import *

urlpatterns = [
    path('', home, name='home'),
    path('login', login, name='login'),
    path('registration', registration, name='reg'),
]
