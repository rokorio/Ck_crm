from django.urls import path
from . import views

urlpatterns=[
    path('',views.home,name='home'),
    path('update/',views.progress,name='progress'),
    path('portal/',views.portal,name='portal')
]