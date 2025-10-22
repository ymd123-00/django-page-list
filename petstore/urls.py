from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PetViewSet

# 注册视图集路由
router = DefaultRouter()
router.register('pets', PetViewSet)  # 所有宠物相关API路由前缀为/pets

urlpatterns = [
    path('', include(router.urls)),  # 包含自动生成的路由
]