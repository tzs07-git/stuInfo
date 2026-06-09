from django.urls import path
from stuInfoApp.views import *

urlpatterns = [
    path('stupage/',stushow , name = 'stushow'),
    path('stuform/',stuform, name='stuform'),
    path('delete/<int:id>/',delete_student, name='delete_student'),
    path('update/<int:id>/',update_student, name='update_student'),
]