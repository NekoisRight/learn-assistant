# frontend-django

第 10 课时实验前端：Vue 3 + TypeScript + Vite + Element Plus + axios + vue-router。

## 启动

```bash
pnpm install
pnpm dev      # http://localhost:5174
```

需同时启动 Django 后端（默认 8000 端口）：

```bash
cd ../backend-django
uv run python manage.py runserver 127.0.0.1:8000
```

Vite 已配置 `server.proxy`，把 `/api` 转发到 `http://127.0.0.1:8000`，前端无需处理跨域。

## 页面

- `/articles` 文章管理：表格、搜索、难度筛选、分页、新增/编辑弹窗、删除
- `/scenes` 场景管理：按所属文章筛选、分页、新增/编辑弹窗、删除

## 构建

```bash
pnpm build
```
