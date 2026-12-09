import json

from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .models import Article

# 允许的难度等级
LEVEL_CHOICES = ["A1", "A2", "B1", "B2", "C1", "C2"]


# 统一成功响应结构：{ code: 0, message: "ok", data: ... }
def ok(data=None, message="ok"):
    return JsonResponse({"code": 0, "message": message, "data": data})


# 统一失败响应结构
def fail(message="请求参数有误", status=400):
    return JsonResponse({"code": 1, "message": message, "data": None}, status=status)


# 解析 JSON 请求体；返回 None 表示格式不合法
def parse_json(request):
    if not request.body:
        return {}
    try:
        return json.loads(request.body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return None


# 安全地把查询参数转成整数
def to_int(value, default):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


# 把 Article 对象转成字典，with_scenes=True 时一并返回其场景
def article_to_dict(article, with_scenes=False):
    data = {
        "id": article.id,
        "title": article.title,
        "content": article.content,
        "level": article.level,
        "source": article.source,
        # 数据库存 UTC 时间，转成本地时间展示
        "created_at": timezone.localtime(article.created_at).strftime("%Y-%m-%d %H:%M:%S"),
        "scene_count": article.scenes.count(),
    }
    if with_scenes:
        data["scenes"] = [
            {"id": scene.id, "title": scene.title, "goal": scene.goal}
            for scene in article.scenes.all()
        ]
    return data


# 校验并提取文章字段
def validate_article(payload):
    title = str(payload.get("title") or "").strip()
    content = str(payload.get("content") or "").strip()
    level = str(payload.get("level") or "B1").strip()
    source = str(payload.get("source") or "user_upload").strip()

    if not title:
        return None, "标题不能为空"
    if not content:
        return None, "正文不能为空"
    if level not in LEVEL_CHOICES:
        return None, f"难度等级必须是 {', '.join(LEVEL_CHOICES)} 之一"
    if len(title) > 200:
        return None, "标题长度不能超过 200 个字符"
    if len(source) > 200:
        return None, "来源长度不能超过 200 个字符"

    return {"title": title, "content": content, "level": level, "source": source}, None


# /api/articles/
# GET 列表（支持分页、关键词、难度筛选）
# POST 新增
@csrf_exempt
@require_http_methods(["GET", "POST"])
def article_collection(request):
    if request.method == "GET":
        page = max(to_int(request.GET.get("page"), 1), 1)
        page_size = min(max(to_int(request.GET.get("page_size"), 10), 1), 100)
        keyword = request.GET.get("keyword", "").strip()
        level = request.GET.get("level", "").strip()

        queryset = Article.objects.all().order_by("-created_at")
        if keyword:
            queryset = queryset.filter(title__icontains=keyword)
        if level:
            queryset = queryset.filter(level=level)

        total = queryset.count()
        start = (page - 1) * page_size
        items = [article_to_dict(article) for article in queryset[start:start + page_size]]

        return ok({
            "items": items,
            "total": total,
            "page": page,
            "page_size": page_size,
        })

    # POST 新增文章
    payload = parse_json(request)
    if payload is None:
        return fail("请求体必须是合法的 JSON")

    fields, error = validate_article(payload)
    if error:
        return fail(error)

    article = Article.objects.create(**fields)
    return ok(article_to_dict(article, with_scenes=True), "创建成功")


# /api/articles/<article_id>/
# GET 详情（含场景） / PUT|PATCH 修改 / DELETE 删除
@csrf_exempt
@require_http_methods(["GET", "PUT", "PATCH", "DELETE"])
def article_detail(request, article_id):
    article = Article.objects.filter(pk=article_id).first()
    if article is None:
        return fail("文章不存在", 404)

    if request.method == "GET":
        return ok(article_to_dict(article, with_scenes=True))

    if request.method == "DELETE":
        article.delete()
        return ok(None, "删除成功")

    payload = parse_json(request)
    if payload is None:
        return fail("请求体必须是合法的 JSON")

    fields, error = validate_article(payload)
    if error:
        return fail(error)

    for name, value in fields.items():
        setattr(article, name, value)
    article.save()
    return ok(article_to_dict(article, with_scenes=True), "更新成功")
