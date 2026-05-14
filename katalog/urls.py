from django.urls import path
from . import views

app_name = 'katalog'

urlpatterns = [
    path('', views.index, name='index'),
    path('o-kavarne/', views.detail_kavarny, name='detail_kavarny'),
    path('napoje/', views.seznam_napoju, name='seznam_napoju'),
    path('napoj/<int:pk>/', views.detail_napoje, name='detail_napoje'),
    path('nealko/', views.seznam_nealka, name='seznam_nealka'),
    path('nealko/<int:pk>/', views.detail_nealka, name='detail_nealka'),
    path('baristi/', views.seznam_baristů, name='seznam_baristů'),
    path('barista/<int:pk>/', views.detail_baristy, name='detail_baristy'),
]
