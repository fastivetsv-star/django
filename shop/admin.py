from django.contrib import admin
from .models import Category, Book

# інлайн". Дозволяє додавати книги відразу при створенні категорії
class BookInline(admin.TabularInline):
    model = Book
    extra = 1 # Кількість порожніх рядків для нових книг

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)} # Автоматично генерує slug з назви
    inlines = [BookInline] # Підключаємо інлайн сюди

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    # Що показувати в таблиці всіх книг
    list_display = ('title', 'author', 'category', 'price', 'stock')
    # Додаємо панель фільтрації збоку
    list_filter = ('category', 'author')
    # Додаємо рядок пошуку
    search_fields = ('title', 'author', 'description')
    # Дозволяємо змінювати ціну і залишок прямо з таблиці
    list_editable = ('price', 'stock')