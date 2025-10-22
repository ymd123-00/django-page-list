from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),          # 管理面板路由
    path('api/', include('petstore.urls')),   # API路由
]