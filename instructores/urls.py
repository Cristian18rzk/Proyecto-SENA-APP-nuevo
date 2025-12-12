from django.urls import path
from . import views

app_name = "instructores"

urlpatterns = [
    path('', views.master, name='master'),
    path('instructores/', views.lista_instructores, name='instructores'),
    path('instructores/details/<int:id>', views.details_instructores, name='details'),
    path('instructores/crear/', views.InstructorCreateView.as_view(), name='crear_instructor'),
    path('instructores/<int:instructor_id>/editar/', views.InstructorUpdateView.as_view(), name='editar_instructor'),
    path('instructores/<int:instructor_id>/eliminar/', views.InstructorDeleteView.as_view(), name='eliminar_instructor'),
]
    