from django.urls import path
from . import views

app_name = 'cursos'

urlpatterns = [
    path('cursos/', views.lista_cursos, name='cursos'),
    path('cursos/detalles/<int:curso_id>', views.detalle_curso, name='detalles'),
    path('cursos/crear/', views.CursoCreateView.as_view(), name='agregar_curso'),
    path('cursos/<int:curso_id>/editar/', views.CursoUpdateView.as_view(), name='editar_curso'),
    path('cursos/<int:curso_id>/eliminar/', views.CursoDeleteView.as_view(), name='eliminar_curso'),
  
]