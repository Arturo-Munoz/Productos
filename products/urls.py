from rest_framework import routers
from .api import ProductoViewsets

router = routers.DefaultRouter()
router.register('api/productos', ProductoViewsets, 'producto')

urlpatterns = router.urls
