from django.urls import path
from stuInfoApp.views import *

urlpatterns = [
    path('stupage/',stushow , name = 'stushow'),
    path('stuform/',stuform, name='stuform'),
]