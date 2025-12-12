from django.urls import path
from . import views

app_name = 'aprendices'

urlpatterns = [
    path('', views.master, name='master'),
    path('aprendices/', views.aprendices, name='aprendices'),
    path('aprendices/details/<int:id>', views.details, name='details'),
    path('aprendices/crear/', views.AprendizCreateView.as_view(), name='agregar_aprendiz'),
    path('aprendices/<int:aprendiz_id>/editar/', views.AprendizUpdateView.as_view(), name='editar_aprendiz'),
    path('aprendices/<int:aprendiz_id>/eliminar/', views.AprendizDeleteView.as_view(), name='eliminar_aprendiz')
  
]



