# apps/scenes/views.py
# 场景接口：支持独立的场景管理，也保留挂在文章下新增的方式
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from apps.articles.models import Article
from apps.articles.views import fail, ok, parse_json, to_int

from .models import Scene


# 把 Scene 对象转成字典（带所属文章标题，方便场景页直接展示）
def scene_to_dict(scene):
    return {
        "id": scene.id,
        "article_id": scene.article_id,
        "article_title": scene.article.title,
        "title": scene.title,
        "goal": scene.goal,
    }


# 校验场景字段
def validate_scene(payload):
    title = str(payload.get("title") or "").strip()
    goal = str(payload.get("goal") or "").strip()

    if not title:
        return None, "场景标题不能为空"
    if not goal:
        return None, "场景目标不能为空"
    if len(title) > 200:
        return None, "场景标题长度不能超过 200 个字符"

    return {"title": title, "goal": goal}, None


# 根据请求体里的 article_id 找到所属文章
def resolve_article(payload):
    article_id = payload.get("article_id")
    if not article_id:
        return None, "请选择所属文章"
    article = Article.objects.filter(pk=article_id).first()
    if article is None:
        return None, "所属文章不存在"
    return article, None


# /api/scenes/
# GET 场景列表（分页，支持关键词、所属文章筛选） / POST 新增场景
@csrf_exempt
@require_http_methods(["GET", "POST"])
def scene_collection_all(request):
    if request.method == "GET":
        page = max(to_int(request.GET.get("page"), 1), 1)
        page_size = min(max(to_int(request.GET.get("page_size"), 10), 1), 100)
        keyword = request.GET.get("keyword", "").strip()
        article_id = request.GET.get("article_id", "").strip()

        queryset = Scene.objects.select_related("article").order_by("-id")
        if keyword:
            queryset = queryset.filter(title__icontains=keyword)
        if article_id:
            queryset = queryset.filter(article_id=to_int(article_id, 0))

        total = queryset.count()
        start = (page - 1) * page_size
        items = [scene_to_dict(scene) for scene in queryset[start:start + page_size]]

        return ok({
            "items": items,
            "total": total,
            "page": page,
            "page_size": page_size,
        })

    payload = parse_json(request)
    if payload is None:
        return fail("请求体必须是合法的 JSON")

    article, error = resolve_article(payload)
    if error:
        return fail(error)

    fields, error = validate_scene(payload)
    if error:
        return fail(error)

    scene = Scene.objects.create(article=article, **fields)
    return ok(scene_to_dict(scene), "创建成功")


# /api/articles/<article_id>/scenes/
# GET 场景列表 / POST 新增场景
@csrf_exempt
@require_http_methods(["GET", "POST"])
def scene_collection(request, article_id):
    article = Article.objects.filter(pk=article_id).first()
    if article is None:
        return fail("文章不存在", 404)

    if request.method == "GET":
        scenes = [scene_to_dict(scene) for scene in article.scenes.all()]
        return ok(scenes)

    payload = parse_json(request)
    if payload is None:
        return fail("请求体必须是合法的 JSON")

    fields, error = validate_scene(payload)
    if error:
        return fail(error)

    scene = Scene.objects.create(article=article, **fields)
    return ok(scene_to_dict(scene), "创建成功")


# /api/scenes/<scene_id>/
# PUT|PATCH 修改（可同时调整所属文章） / DELETE 删除
@csrf_exempt
@require_http_methods(["PUT", "PATCH", "DELETE"])
def scene_detail(request, scene_id):
    scene = Scene.objects.select_related("article").filter(pk=scene_id).first()
    if scene is None:
        return fail("场景不存在", 404)

    if request.method == "DELETE":
        scene.delete()
        return ok(None, "删除成功")

    payload = parse_json(request)
    if payload is None:
        return fail("请求体必须是合法的 JSON")

    fields, error = validate_scene(payload)
    if error:
        return fail(error)

    # 传了 article_id 才调整所属文章
    if "article_id" in payload:
        article, error = resolve_article(payload)
        if error:
            return fail(error)
        scene.article = article

    for name, value in fields.items():
        setattr(scene, name, value)
    scene.save()
    return ok(scene_to_dict(scene), "更新成功")
