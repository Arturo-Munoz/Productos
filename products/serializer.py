from rest_framework import serializers

from .models import Producto

class ProyectoSerializers(serializers.ModelSerializer):
    
    class Meta:
        model = Producto
        fields = ('id', 'nombre', 'descripcion', 'precio','disponible')