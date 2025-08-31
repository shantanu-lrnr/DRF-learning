from django.urls import path
from check import views

urlpatterns = [ 
    path('data/',views.get_data),
    path('data/<int:id>/',views.get_single_data),
    path('post_data/',views.post_data),
    path('update/<int:id>/',views.update),
    path('partial_update/<int:id>/',views.partial_update),
    path('delete/<int:id>/',views.delete),
]
