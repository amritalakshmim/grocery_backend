from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import Product
from .serializers import ProductSerializer


# Create your views here.
class ProductListAPIView(generics.ListAPIView):
    queryset = Product.objects.filter(is_available=True).order_by('id')
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

class ProductDetailAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.filter(is_available=True).order_by('id')
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]