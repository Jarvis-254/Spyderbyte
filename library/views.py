from rest_framework import viewsets
from .serializer import BookSerializer
from .models import Book
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
# Create your views here.
def home(request):
    return render(request, "library/index.html")

class BookViewSet(viewsets.ModelViewSet):
    queryset         = Book.objects.all()
    serializer_class = BookSerializer
    
    
@api_view(['GET'])
def external_book(request):
    url = "https://www.googleapies.com/books/v1/volumes?q=python"
    response = request.get(url)
    data     = response.json()
    return Response(data)