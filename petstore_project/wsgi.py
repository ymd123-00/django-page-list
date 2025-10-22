import os
from django.core.wsgi import get_wsgi_application

# 设置 Django 配置文件的路径
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_project.settings')

# 定义 WSGI 应用入口（必须有这个变量，否则服务器无法识别）
application = get_wsgi_application()