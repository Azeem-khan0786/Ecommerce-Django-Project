from django.shortcuts import render

# Create your views here.
from api.models import Product,Order,OrderItem
from api.serializer import ProductSerializer,OrderItemSerializer,OrderSerializer,UserSerializer
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from rest_framework.pagination import PageNumberPagination

# create class based api
class ProductClassBasedView(APIView):
    def get (self,resqest):
          name =self.request.GET.get('name')
          price = self.request.GET.get('price')  # can be 'asc', 'desc', or a number

          products = Product.objects.all()

          # Filter by name
          if name:
               products = products.filter(name__icontains=name)

          # Filter or sort by price
          if price:
               if price == 'asc':
                    products = products.order_by('price')  # sort ascending
               elif price == 'desc':
                    products = products.order_by('-price')  # sort descending
               else:
                    try:
                         price_value = float(price)
                         products = products.filter(price=price_value)  # exact match
                    except ValueError:
                         pass  # ignore if not a number or 'asc'/'desc

          # Pagination
          paginator = PageNumberPagination()
          paginator.page_size = 5  # You can set this dynamically if you want
          result_page = paginator.paginate_queryset(products, self.request)

          serializer = ProductSerializer(result_page, many=True)
          return paginator.get_paginated_response(serializer.data)
    
    # post method to create products
    def post(self,request):
        serializer = ProductSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

# ProductClassBasedViewDetails
# Class based view for all http methods to know details of Products

class ProductClassBasedViewDetails(APIView):
     
     # method to get instance of Product
      def get_project_object(self,pk):
          try:
              return Product.objects.get(pk=pk)
          except Product.ObjectDoesNotExist:
               raise Http404   
          
      def get(self,request,pk):
            product = self.get_project_object(pk)
            serializer = ProductSerializer(product)
            return Response(serializer.data,status =status.HTTP_200_OK)
      
      def post(self,request,pk):
           serializer  =  ProductSerializer(data = request.data)
           if serializer.is_valid():
                serializer.save()
                return Response(serializer.data , status=status.HTTP_201_CREATED)
           return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
      
      def put(self,request,pk):
           product = self.get_project_object(pk)
           serializer = ProductSerializer(product,data = request.data)
           if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_200_OK)
           return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
      
      def patch(self,request,pk):
           product = self.get_project_object(pk)
           serializer =  ProductSerializer(product,request.data,partial =True)
           if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status = status.HTTP_200_OK)
           return Response(serializer.errors,status=status.HTTP_204_NO_CONTENT)
      
      def delete(self,request,pk):
           product = self.get_project_object( pk)
           product.delete()
           return Response(status=status.HTTP_404_NOT_FOUND)
# Question      take list and filter list n%==0 return response in Json

@api_view(['POST'])      
def filter_josnlist(request):
    # get data of request
    number = request.data.get('number',[])

    if not isinstance(number,list):
         return Response({'errors' : 'The type of data is not list'},status = 400)
    filter_data = list(filter(lambda x : x%2==0,number))
    return Response({'filter_data':filter_data})

# Create an API that accepts a query parameter name and returns a greeting message.
# Request: /api/greet/?name=Azim

# Response: { "message": "Hello, Azim!" }
# 2.name = request.query_params.get('name')
@api_view(['GET'])
def hard_codeapi(request):
     name = request.query_params.get('name')

     return Response({'data':f"Hello, {name}"})

@api_view(['POST'])
def hard_codeapi(request):
     serializer = UserSerializer(data =request.data)
     if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=status.HTTP_201_CREATED)
     return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
     

