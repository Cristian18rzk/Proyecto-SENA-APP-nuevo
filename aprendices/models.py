from django.db import models

# Create your models here.


class Aprendiz(models.Model):
    documento_identidad = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    telefono = models.CharField(max_length=10, null=True)
    email = models.EmailField(null=True)
    fecha_nacimiento = models.DateField(max_length=50)
    ciudad = models.CharField(max_length=100, null=True)
    programa = models.CharField(max_length=100)
    
   

    def __str__(self):
        return f"{self.nombre} {self.apellido}"
    
    
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"