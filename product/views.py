from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from product.models import Product, Category
from rest_framework import status

# Create your views here.


# @api_view()
# def view_specific_product(request, id):
    # try:  # Manually Try AND except Diye Error check korte pari
    #    product = Product.objects.get(pk=id)
    #    product_dict = {'id': product.id,
    #                 'name': product.name, 'price': product.price}
    #    return Response(product_dict)
   
    # except Product.DoesNotExist:
    #     return Response({'message': "Product does not Exists"}, status=status.HTTP_404_NOT_FOUND)#
    
@api_view()
def view_specific_product(request, id):   
       product = get_object_or_404(Product, pk=id)
       product_dict = {'id': product.id,
                    'name': product.name, 'price': product.price}
       return Response(product_dict)
    


@api_view()
def view_categories(request):
    return Response({'message': 'Categories'})