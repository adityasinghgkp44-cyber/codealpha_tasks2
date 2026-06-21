from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()

router.register('menu', MenuViewSet)
router.register('tables', TableViewSet)
router.register('reservations', ReservationViewSet)
router.register('inventory', InventoryViewSet)
router.register('orders', OrderViewSet)

urlpatterns = router.urls