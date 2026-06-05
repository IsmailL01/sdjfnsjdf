
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from accounts.views import SignUpView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("kitchenstore.api_urls")),
    path("accounts/", include("django.contrib.auth.urls")),
    path("accounts/signup/", SignUpView.as_view(), name="signup"),
    path("", include("pages.urls")),
    path("", include("catalog.urls")),
    path("", include("cart.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
