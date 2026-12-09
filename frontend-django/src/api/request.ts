// src/api/request.ts
import axios from 'axios'
import { ElMessage } from 'element-plus'

// 后端统一响应结构：{ code: 0, message: "ok", data: ... }
interface ApiResponse<T> {
  code: number
  message: string
  data: T
}

const instance = axios.create({
  baseURL: '/api',
  timeout: 15000,
})

// 响应拦截：成功直接返回 data，失败统一提示
instance.interceptors.response.use(
  (response) => {
    const body = response.data as ApiResponse<unknown>
    if (body && body.code === 0) {
      return body.data as never
    }
    ElMessage.error(body?.message || '请求失败')
    return Promise.reject(new Error(body?.message || '请求失败'))
  },
  (error) => {
    const message = error.response?.data?.message || '网络请求失败，请确认后端已启动'
    ElMessage.error(message)
    return Promise.reject(error)
  },
)

// 封装常用方法，让调用方直接拿到业务数据
export const http = {
  get<T>(url: string, params?: Record<string, unknown>): Promise<T> {
    return instance.get(url, { params }) as unknown as Promise<T>
  },
  post<T>(url: string, data?: Record<string, unknown>): Promise<T> {
    return instance.post(url, data) as unknown as Promise<T>
  },
  put<T>(url: string, data?: Record<string, unknown>): Promise<T> {
    return instance.put(url, data) as unknown as Promise<T>
  },
  delete<T>(url: string): Promise<T> {
    return instance.delete(url) as unknown as Promise<T>
  },
}
