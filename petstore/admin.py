from django.contrib import admin
from .models import Pet

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('name', 'species', 'breed', 'age', 'price', 'arrival_date', 'is_available')  # 列表显示的字段
    list_filter = ('species', 'breed', 'is_available')  # 过滤条件
    search_fields = ('name', 'species', 'breed', 'description')  # 搜索字段