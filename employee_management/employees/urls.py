from django.urls import path
from .views import *

urlpatterns = [

    path('add/', add_employee),

    path('<int:id>/', get_employee),

    path('active/', get_active_employee),

    path('update/<int:id>/', update_employee),

    path('delete/<int:id>/', delete_employee),
]