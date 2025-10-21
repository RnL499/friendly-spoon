from django.shortcuts import render

from .models import Book

# Create your views here.
def index(request):
    return render(request, 'index.html')

def book_list(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'book_list.html', {'books': books})

def book_detail(request, pk):
    book = Book.objects.get(id=pk)
    return render(request, 'book.html', {'book': book})