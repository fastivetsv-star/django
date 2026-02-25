import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookstore.settings')

django.setup()

from shop.models import Book, Category
from django.db.models import Count, Q


out_of_stock = Book.objects.filter(stock=0)
print("1. Немає в наявності:", out_of_stock)


q_books = Book.objects.filter(Q(author__icontains='Герберт') | Q(title__icontains='Python'))
print("2. Знайдено через Q-запит:", q_books)


categories = Category.objects.annotate(total=Count('books'))
print("3. Статистика категорій:")
for c in categories:
    print(f" - Категорія '{c.name}' має {c.total} книг(и)")