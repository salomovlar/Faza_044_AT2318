from django.shortcuts import render
from .models import Book, Statistic

def home(request):
    books = Book.objects.all()
    stats = Statistic.objects.all()
    return render(request, 'books/home.html', {'books': books, 'stats': stats})
