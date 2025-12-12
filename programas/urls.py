from django.urls import path
from . import views

app_name = 'programas'

urlpatterns = [
    path('', views.master, name='master'),
    path('programas/', views.lista_programas, name='programas'),
    path('programas/detalles/<int:id>', views.detalle_programas, name='detalles'),
    path('programas/crear/', views.ProgramaCreateView.as_view(), name='agregar_programa'),
    path('programas/<int:programa_id>/editar/', views.ProgramaUpdateView.as_view(), name='editar_programa'),
    path('programas/<int:programa_id>/eliminar/', views.ProgramaDeleteView.as_view(), name='eliminar_programa'),
    

]