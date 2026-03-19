from django.test import Client, TestCase
from django.urls import reverse
from aprendices.models import Aprendiz
from aprendices.forms import AprendizForm
from django.db import IntegrityError


class AprendizTestBase(TestCase):
    

    def setUp(self):
        
        self.aprendiz = Aprendiz.objects.create(
            documento_identidad='1122636452',
            nombre='Juan',
            apellido='Perez',
            telefono='123456789',
            email='juanperez@gmail.com',
            fecha_nacimiento='1990-01-01',
            ciudad='Sogamoso',
            programa='Analisis y Desarrollo de Software',
        )
        
        self.client = Client()
        
"""" Pruebas unitarias para el modelo Aprendiz.
Verificamos campos, métodos y restricciones de la BD."""

class AprendizModelTestBase(AprendizTestBase):

    # -- Test 1: Creación Aprendiz ================================
    def test_aprendiz_se_crea_correctamente(self):

        aprendiz = Aprendiz.objects.get(documento_identidad='1122636452')
        self.assertEqual(aprendiz.nombre, 'Juan')
        self.assertEqual(aprendiz.apellido, 'Perez')
        self.assertEqual(aprendiz.ciudad, 'Sogamoso')

    # -- Test 2: Método __str__
    def test_str_retorna_nombre_y_apellido(self):
        self.assertEqual(str(self.aprendiz), 'Juan Perez')

    # -- Test 3: Método nombre_completo() ========================
    def test_nombre_completo_concatena_correctamente(self):
        self.assertEqual(self.aprendiz.nombre_completo(), 'Juan Perez')
        
        
    # -- Test 4: Unicidad del documento ========================
    def test_documento_identidad_debe_ser_unico(self):
        with self.assertRaises(IntegrityError):
            Aprendiz.objects.create(
                documento_identidad='1122636452',  # mismo documento
                nombre='Otro',
                apellido='Usuario',
                fecha_nacimiento='1995-05-20',
                programa='Sistemas'
            )

    # -- Test 5: Campos opcionales permiten null ================
    def test_campos_opcionales_aceptan_null(self):
        aprendiz_minimo = Aprendiz.objects.create(
            documento_identidad='9999999999',
            nombre='Maria',
            apellido='Gomez',
            fecha_nacimiento='2001-03-10',
            programa='Contabilidad'
        )
        self.assertIsNone(aprendiz_minimo.telefono)
        self.assertIsNone(aprendiz_minimo.email)
        self.assertIsNone(aprendiz_minimo.ciudad)
        
        
        
# --- Pruebas para el formulario AprendizForm.
# Probamos validaciones tanto positivas (datos correctos)
# como negativas (datos incorrectos que deben ser rechazados). ---"""

class AprendizFormTest(TestCase):
    def get_datos_validos(self):
        """Método auxiliar que retorna un diccionario con datos correctos."""
        return {
            'documento_identidad': '1098765432',
            'nombre': 'Laura',
            'apellido': 'Garcia',
            'telefono': '3209876543',
            'email': 'laura@sena.edu.co',
            'fecha_nacimiento': '2002-07-20',
            'ciudad': 'Medellin',
            'programa': 'Sistemas',
        }

    # --- Test 1: Formulario válido =======================================
    def test_formulario_valido_con_datos_correctos(self):
        form = AprendizForm(data=self.get_datos_validos())
        self.assertTrue(form.is_valid(), msg=f"Errores: {form.errors}")

    # --- Test 2: Documento con letras ====================================
    def test_documento_con_letras_es_invalido(self):
        datos = self.get_datos_validos()
        datos['documento_identidad'] = 'ABC123456'  # contiene letras
        form = AprendizForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('documento_identidad', form.errors)

    # --- Test 3: Teléfono con letras ====================================
    def test_telefono_con_letras_es_invalido(self):
        datos = self.get_datos_validos()
        datos['telefono'] = 'abc1234567'
        form = AprendizForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('telefono', form.errors)

    # --- Test 4: Teléfono con longitud incorrecta =======================
    def test_telefono_con_menos_de_10_digitos_es_invalido(self):
        datos = self.get_datos_validos()
        datos['telefono'] = '31012345'  # solo 8 dígitos
        form = AprendizForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('telefono', form.errors)

    # --- Test 5: Email inválido =========================================
    def test_email_invalido_es_rechazado(self):
        datos = self.get_datos_validos()
        datos['email'] = 'esto_no_es_un_correo'
        form = AprendizForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    # --- Test 6: Campos obligatorios vacíos ==============================
    def test_campos_obligatorios_vacios_invalidan_formulario(self):
        form = AprendizForm(data={})
        self.assertFalse(form.is_valid())
        self.assertIn('documento_identidad', form.errors)
        self.assertIn('nombre', form.errors)
        self.assertIn('apellido', form.errors)
        

# --- Pruebas de integración para las vistas del módulo aprendices.
# Usamos self.client para simular peticiones HTTP reales. ---"""

class AprendizViewsTest(AprendizTestBase):

    """ --- Tests de Vistas de Lectura (GET) --- """

    # --- Test 1: Lista de aprendices ====================================
    def test_lista_aprendices_responde_200(self):
        url = reverse('aprendices:aprendices')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_lista_aprendices_usa_template_correcto(self):
        url = reverse('aprendices:aprendices')
        response = self.client.get(url)
        self.assertTemplateUsed(response, 'all_aprendices.html')

    def test_lista_aprendices_contiene_el_aprendiz_creado(self):
        url = reverse('aprendices:aprendices')
        response = self.client.get(url)
        self.assertContains(response, 'Juan')
        self.assertContains(response, 'Perez')

    # --- Test 2: Detalle de aprendiz ===================================
    def test_detalle_aprendiz_existente_responde_200(self):
        url = reverse('aprendices:details', args=[self.aprendiz.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        # Verificar que la página carga correctamente
        self.assertIn(b'Details about', response.content)


    """ --- Tests de Vistas de Escritura (POST) --- """

    # --- Test 3: Crear aprendiz (POST válido) ===============================
    def test_crear_aprendiz_con_datos_validos_redirige(self):
        url = reverse('aprendices:agregar_aprendiz')
        datos = {
            'documento_identidad': '5555555555',
            'nombre': 'Carlos',
            'apellido': 'Lopez',
            'telefono': '3001112233',
            'email': 'carlos@test.com',
            'fecha_nacimiento': '1999-11-05',
            'ciudad': 'Cali',
            'programa': 'Sistemas',
        }
        response = self.client.post(url, data=datos)
        # Después de crear exitosamente, debe redirigir a la lista
        self.assertEqual(response.status_code, 302)
        # Verificamos que el aprendiz realmente se guardó en la BD
        self.assertTrue(
            Aprendiz.objects.filter(documento_identidad='5555555555').exists()
        )

    def test_crear_aprendiz_con_datos_invalidos_no_redirige(self):
        url = reverse('aprendices:agregar_aprendiz')
        datos_invalidos = {
            'documento_identidad': 'INVALIDO',  # tiene letras
            'nombre': '',  # vacío
            'apellido': 'Test',
            'fecha_nacimiento': '2000-01-01',
            'programa': 'Sistemas'
        }
        response = self.client.post(url, data=datos_invalidos)
        # No redirije: vuelve al formulario con errores
        self.assertEqual(response.status_code, 200)
        # El aprendiz NO fue creado en la BD
        self.assertFalse(
            Aprendiz.objects.filter(documento_identidad='INVALIDO').exists()
        )

    # --- Test 4: Editar aprendiz =============================================
    def test_editar_aprendiz_actualiza_datos(self):
        url = reverse('aprendices:editar_aprendiz', args=[self.aprendiz.id])
        datos_actualizados = {
            'documento_identidad': '1122636452',
            'nombre': 'Juan Carlos',  # nombre modificado
            'apellido': 'Perez',
            'telefono': '3001234567',
            'email': 'juan@test.com',
            'fecha_nacimiento': '1990-01-15',
            'ciudad': 'Bogota',  # ciudad modificada
            'programa': 'Sistemas',
        }
        response = self.client.post(url, data=datos_actualizados)
        self.assertEqual(response.status_code, 302)
        # Refrescamos el objeto desde la BD
        self.aprendiz.refresh_from_db()
        self.assertEqual(self.aprendiz.nombre, 'Juan Carlos')
        self.assertEqual(self.aprendiz.ciudad, 'Bogota')

    # --- Test 5: Eliminar aprendiz ==========================================
    def test_eliminar_aprendiz_lo_borra_de_la_bd(self):
        aprendiz_id = self.aprendiz.id
        url = reverse('aprendices:eliminar_aprendiz', args=[aprendiz_id])
        response = self.client.post(url)
        self.assertEqual(response.status_code, 302)
        # Verificamos que ya no existe en la BD
        self.assertFalse(
            Aprendiz.objects.filter(id=aprendiz_id).exists()
        )
        
""" --- Tests de las URLs --- """

class AprendizURLTest(TestCase):
    def test_url_lista_aprendices_resuelve_correctamente(self):
        url = reverse('aprendices:aprendices')
        self.assertEqual(url, '/aprendices/')

    def test_url_crear_aprendiz_resuelve_correctamente(self):
        url = reverse('aprendices:agregar_aprendiz')
        self.assertEqual(url, '/aprendices/crear/')

    def test_url_detalle_aprendiz_resuelve_correctamente(self):
        url = reverse('aprendices:details', args=[1])
        self.assertEqual(url, '/aprendices/details/1')

    def test_url_editar_aprendiz_resuelve_correctamente(self):
        url = reverse('aprendices:editar_aprendiz', args=[1])
        self.assertEqual(url, '/aprendices/1/editar/')

    def test_url_eliminar_aprendiz_resuelve_correctamente(self):
        url = reverse('aprendices:eliminar_aprendiz', args=[1])
        self.assertEqual(url, '/aprendices/1/eliminar/')

