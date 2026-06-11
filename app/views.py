from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView 
from rest_framework.response import Response
from app.models import *
from app.serialization import *

class ProductView(APIView):
    def get(self, request,pid=None):
        if pid==None:
            products = Product.objects.all()
            serializer = ProductSerializer(products, many=True)
            return Response(serializer.data)
        else:
            products = Product.objects.filter(Pid=pid)
            serializer = ProductSerializer(products, many=True)
            return Response(serializer.data)
        
    
    def post(self, request,pid=None):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
        
    def put(self, request,pid=None):
        product = Product.objects.get(Pid=pid)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
    
    def patch(self, request,pid=None):
        product = Product.objects.get(Pid=pid)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
    
    def delete(self, request,pid=None):
        product = Product.objects.get(Pid=pid)
        product.delete()
        return Response("Product deleted successfully")