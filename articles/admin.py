from django.contrib import admin

from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "publication_date")
    search_fields = ("title", "text")
    list_filter = ("publication_date",)

# Register your models here.
