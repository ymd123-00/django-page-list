from rest_framework import viewsets, filters
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from .models import Pet
from .serializers import PetSerializer

# 分页配置
class PetPagination(PageNumberPagination):
    page_size = 5  # 每页5条数据
    page_size_query_param = 'page_size'  # 允许客户端指定每页数量
    max_page_size = 10  # 最大每页数量

# 视图集（包含所有CRUD操作）
class PetViewSet(viewsets.ModelViewSet):
    queryset = Pet.objects.all()  # 查询所有数据
    serializer_class = PetSerializer  # 使用的序列化器
    pagination_class = PetPagination  # 分页配置
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['species', 'breed', 'is_available']  # 支持过滤的字段
    search_fields = ['name', 'species', 'breed', 'description']  # 支持搜索的字段