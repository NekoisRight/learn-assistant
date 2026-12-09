from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.pages.urls')),
    path('api/articles/', include('apps.articles.urls')),   # 文章接口路由
    path('api/', include('apps.scenes.urls')),              # 场景接口路由
]
