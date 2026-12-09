from django.urls import path

from . import views

# 文章接口路由（挂载在 /api/articles/ 下）
urlpatterns = [
    # GET 列表 / POST 新增
    path("", views.article_collection),
    # GET 详情 / PUT|PATCH 修改 / DELETE 删除
    path("<int:article_id>/", views.article_detail),
]
