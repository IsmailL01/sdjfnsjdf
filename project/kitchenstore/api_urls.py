from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from accounts.api import RegisterView
from cart import api as cart_api
from catalog import api

router = DefaultRouter()
router.register(r"products", api.ProductViewSet)
router.register(r"categories", api.CategoryViewSet)
router.register(r"brands", api.BrandViewSet)
router.register(r"manufacturers", api.ManufacturerViewSet)
router.register(r"materials", api.MaterialViewSet)
router.register(r"shops", api.ShopViewSet)
router.register(r"reviews", api.ReviewViewSet)
router.register(r"promos", api.PromoCampaignViewSet)
router.register(r"orders", cart_api.OrderViewSet)
router.register(r"order-items", cart_api.OrderItemViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("auth/register/", RegisterView.as_view(), name="api_register"),
    path("auth/login/", obtain_auth_token, name="api_login"),
    path("auth/token/", obtain_auth_token, name="api_token_auth"),
]
