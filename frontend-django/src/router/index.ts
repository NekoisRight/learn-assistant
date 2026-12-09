// src/router/index.ts
import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', redirect: '/articles' },
    {
      path: '/articles',
      name: 'articles',
      component: () => import('@/views/ArticleListView.vue'),
    },
    {
      path: '/scenes',
      name: 'scenes',
      component: () => import('@/views/SceneListView.vue'),
    },
    // 其他地址统一回到文章列表页
    { path: '/:pathMatch(.*)*', redirect: '/articles' },
  ],
})

export default router
