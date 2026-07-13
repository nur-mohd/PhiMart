from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.

@api_view()
def view_products(request):
    return Response({"message": "Okay"})

@api_view()
def view_categories(request):
    return Response({'message': 'Categories'})