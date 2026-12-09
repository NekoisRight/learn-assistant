# apps/scenes/urls.py
# 场景接口路由（挂载在 /api/ 下）
from django.urls import path

from . import views

urlpatterns = [
    # 独立场景管理：GET 列表 / POST 新增
    path("scenes/", views.scene_collection_all),
    # 某篇文章下的场景：GET 列表 / POST 新增
    path("articles/<int:article_id>/scenes/", views.scene_collection),
    # 单个场景：PUT|PATCH 修改 / DELETE 删除
    path("scenes/<int:scene_id>/", views.scene_detail),
]
