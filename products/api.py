from .models import Producto
from rest_framework import viewsets, permissions
from .serializer import ProyectoSerializers

class ProductoViewsets(viewsets.ModelViewSet):
    queryset = Producto .objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = ProyectoSerializers
    
