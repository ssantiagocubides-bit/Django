from django.urls import path #acceder a las urls

from . import views #acceder a las vistas

urlpatterns=[
path('',views.inicio,name='inicio'),
path('nosotros',views.nosotros, name='nosotros')
]