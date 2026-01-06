from django.urls import path
from .views import entry_list, login

urlpatterns = [
   path('entry/', entry_list, name='entry_list'),
   path('', login, name='login'),
]
