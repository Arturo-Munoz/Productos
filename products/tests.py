# tests.py
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import Producto

class ProductoAPITestCase(APITestCase):

    def setUp(self):
        self.producto = Producto.objects.create(
            nombre="Red cola",
            descripcion="Refresco",
            precio=5.2,
            disponible=True
        )
        self.list_url = reverse('producto-list')   
        self.detail_url = lambda pk: reverse('producto-detail', args=[pk])

    def test_listar_productos(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_crear_producto(self):
        data = {
            "nombre": "coca",
            "descripcion": "Refresco",
            "precio": 10.52,
            "disponible": True
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Producto.objects.count(), 2)

    def test_obtener_producto(self):
        url = self.detail_url(self.producto.id)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['nombre'], self.producto.nombre)

    def test_actualizar_producto(self):
        url = self.detail_url(self.producto.id)
        data = {
            "nombre": "Pepsi",
            "descripcion": "Refresco",
            "precio": 12.2,
            "disponible": False
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.nombre, "Pepsi")
        self.assertFalse(self.producto.disponible)

    def test_eliminar_producto(self):
        url = self.detail_url(self.producto.id)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Producto.objects.filter(id=self.producto.id).exists())
