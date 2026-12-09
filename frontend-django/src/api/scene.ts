// src/api/scene.ts
import { http } from './request'
import type { PageResult } from './article'

// 与后端 Scene 模型字段保持一致（article_title 由后端附带返回）
export interface Scene {
  id: number
  article_id: number
  article_title: string
  title: string
  goal: string
}

// 新增/修改场景时提交的数据
export interface ScenePayload {
  article_id: number
  title: string
  goal: string
}

// 场景列表查询参数
export interface SceneQuery {
  page: number
  page_size: number
  keyword?: string
  article_id?: number
}

export const sceneApi = {
  // 独立场景列表（分页）
  list(query: SceneQuery) {
    return http.get<PageResult<Scene>>('/scenes/', { ...query })
  },
  create(data: ScenePayload) {
    return http.post<Scene>('/scenes/', { ...data })
  },
  update(id: number, data: ScenePayload) {
    return http.put<Scene>(`/scenes/${id}/`, { ...data })
  },
  remove(id: number) {
    return http.delete<null>(`/scenes/${id}/`)
  },
}
