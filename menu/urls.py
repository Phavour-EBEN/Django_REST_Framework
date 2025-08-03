from django.urls import path
from .views import item_list, item_list_serializer, item_list_detailed

# custom URL patterns for the menu app
urlpatterns = [
    path("", item_list, name="item_list"),
    path("drf/", item_list_serializer, name="drf_item_list"),
    path("drf/<int:pk>/", item_list_detailed, name="drf_item_list_detailed"),
]