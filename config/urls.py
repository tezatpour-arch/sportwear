from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("", include("apps.dashboard.urls")),
    path("orders/", include("apps.orders.urls")),
    path("admin/", admin.site.urls),
]
