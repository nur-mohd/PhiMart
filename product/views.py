from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from product.models import Product, Category
from rest_framework import status
from product.serielizers import ProductSerializer, CategorySerializer
from django.db.models import Count
from rest_framework.views import APIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.viewsets import ModelViewSet

# Create your views here.

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    def destroy(self, request, *args, **kwargs):
        product = self.get_object()
        if product.stock > 10:
            return Response({'message': "Product with stock more than 10 could not be deleted"})
        self.perform_destroy(product)
        return Response(status=status.HTTP_204_NO_CONTENT)


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.annotate(
            product_count=Count('products')).all()
    serializer_class = CategorySerializer
                   
# class ViewProducts(APIView):
#     def get(self, request):
#         products = Product.objects.select_related('category').all()
#         serializer = ProductSerializer(
#             products, many=True)
#         return Response(serializer.data)
    
#     def post(self, request):
#         serializer = ProductSerializer(
#             data=request.data) #DE-serializer
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)

    
# class ProductList(ListCreateAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
    

# class ProductDetails(RetrieveUpdateDestroyAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#     lookup_field = 'id'
    
    # def delete(self, request, id):
    #     product = get_object_or_404(Product, pk=id)
    #     if product.stock > 10:
    #         return Response({'message': "Product with stock more than 10 could not be deleted"})
    #     product.delete()
    #     return Response(status=status.HTTP_204_NO_CONTENT)

    

# class ViewCategories(APIView):
#     def get(self, request):
#         categories = Category.objects.annotate(
#             product_count=Count('products')).all()
#         serializer = CategorySerializer(categories, many=True)
#         return Response(serializer.data)
        
        
#     def post(self, request):
#         serializer = CategorySerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)



# class CategoryDetails(RetrieveUpdateDestroyAPIView):
#     queryset = Category.objects.annotate(
#                 product_count=Count('products')).all()
#     serializer_class = CategorySerializer
    


# class ViewSpecificCategory(APIView):
#     def get(self, request, id):
#         category = get_object_or_404(
#             Category.objects.annotate(
#                 product_count=Count('products')).all(), 
#             pk=id
#         )
#         serializer = CategorySerializer(category)
#         return Response(serializer.data)
    
#     def put(self, request, id):
#         category = get_object_or_404(
#             Category.objects.annotate(
#                 product_count=Count('products')).all(), 
#             pk=id
#         )
#         serializer = CategorySerializer(category, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)
    
#     def delete(self, request, id):
#         category = get_object_or_404(
#             Category.objects.annotate(
#                 product_count=Count('products')).all(), 
#             pk=id
#         )
#         category.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)