from django.http import HttpResponse
from django.template import loader
from django.urls import reverse_lazy
from .models import Instructor
from django.shortcuts import get_object_or_404

from instructores.forms import InstructorForm
from django.views import generic
from django.contrib import messages
from django.views.generic import FormView


# Create your views here.

def lista_instructores(request):
    lista_instructores = Instructor.objects.all().values()
    template = loader.get_template('all_instructores.html')
    
    context = {
        'lista_instructores': lista_instructores,
    }
    return HttpResponse(template.render(context, request))
  
  
def details_instructores(request, id):
  myinstructor = Instructor.objects.get(id=id)
  template = loader.get_template('details_instructores.html')
  context = {
    'myinstructor': myinstructor,
  }
  return HttpResponse(template.render(context, request))
  
def master(request):
  template = loader.get_template('master.html')
  return HttpResponse(template.render())

class InstructorCreateView(generic.CreateView):
    """Vista para crear un nuevo instructor"""
    model = Instructor
    form_class = InstructorForm
    template_name = 'crear_instructor.html'
    success_url = reverse_lazy('instructores:lista_instructores')
    
    def form_valid(self, form):
        messages.success(
            self.request,
            f'El instructor {form.instance.nombre_completo()} ha sido registrado exitosamente.'
        )
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Por favor, corrija los errores en el formulario.')
        return super().form_invalid(form)


class InstructorUpdateView(generic.UpdateView):
    """Vista para actualizar un instructor existente"""
    model = Instructor
    form_class = InstructorForm
    template_name = 'editar_instructor.html'
    success_url = reverse_lazy('instructores:instructores')
    pk_url_kwarg = 'instructor_id'
    
    def form_valid(self, form):
        messages.success(
            self.request,
            f'El instructor {form.instance.nombre_completo()} ha sido actualizado exitosamente.'
        )
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Por favor, corrija los errores en el formulario.')
        return super().form_invalid(form)


class InstructorDeleteView(generic.DeleteView):
    """Vista para eliminar un instructor"""
    model = Instructor
    template_name = 'eliminar_instructor.html'
    success_url = reverse_lazy('instructores:instructores')
    pk_url_kwarg = 'instructor_id'
    
    def delete(self, request, *args, **kwargs):
        instructor = self.get_object()
        messages.success(
            request,
            f'El instructor {instructor.nombre_completo()} ha sido eliminado exitosamente.'
        )
        return super().delete(request, *args, **kwargs)



