from django.urls import path
from .views import order_list, order_create, order_edit

urlpatterns = [
    path("", order_list, name="order_list"),
    path("create/", order_create, name="order_create"),
    path("edit/<int:pk>/", order_edit, name="order_edit"),
]
