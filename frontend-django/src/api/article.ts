// src/api/article.ts
import { http } from './request'
import type { Scene } from './scene'

// 与后端 Article 模型字段保持一致
export interface Article {
  id: number
  title: string
  content: string
  level: string
  source: string
  created_at: string
  scene_count: number
  scenes?: Scene[]
}

// 新增/修改文章时提交的数据
export interface ArticlePayload {
  title: string
  content: string
  level: string
  source: string
}

// 列表查询参数
export interface ArticleQuery {
  page: number
  page_size: number
  keyword?: string
  level?: string
}

// 分页结果
export interface PageResult<T> {
  items: T[]
  total: number
  page: number
  page_size: number
}

export const articleApi = {
  list(query: ArticleQuery) {
    return http.get<PageResult<Article>>('/articles/', { ...query })
  },
  detail(id: number) {
    return http.get<Article>(`/articles/${id}/`)
  },
  create(data: ArticlePayload) {
    return http.post<Article>('/articles/', { ...data })
  },
  update(id: number, data: ArticlePayload) {
    return http.put<Article>(`/articles/${id}/`, { ...data })
  },
  remove(id: number) {
    return http.delete<null>(`/articles/${id}/`)
  },
}
