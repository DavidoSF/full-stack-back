from django.contrib import admin
from .models import BookModel, ProductModel

# Register your models here.
# admin.site.register(ProductModel)
@admin.register(ProductModel)
class ProductModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)

@admin.register(BookModel)
class BookModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'published_date')
    search_fields = ('title', 'author')
    list_filter = ('published_date',)
