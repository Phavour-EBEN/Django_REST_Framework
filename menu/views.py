from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import MenuItem
from .serializers import MenuItemSerializer


# Create your views here.
# def item_list(request):
#     items = MenuItem.objects.all()
#     itemslist = [
#         {
#             "name": item.name,
#             "description": item.description,
#             "price": str(item.price),
#             "available": item.available
#         } for item in items
#     ]
#     return JsonResponse({"menu-list":itemslist}, safe=False)
@api_view(['GET'])
def item_list(request):
    items = MenuItem.objects.all()
    serializer = MenuItemSerializer(items, many=True)
    return Response(serializer.data)

def item_list_serializer(request):
    items = MenuItem.objects.all()
    serializer = MenuItemSerializer(items, many=True)
    return JsonResponse(serializer.data, safe=False)


@api_view(['GET'])
def item_list_detailed(request, pk):
    item = MenuItem.objects.get(id=pk)
    serializer = MenuItemSerializer(item)
    return Response(serializer.data)