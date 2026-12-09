<!-- src/App.vue -->
<script setup lang="ts">
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

// 根据当前路由高亮菜单：/scenes 高亮场景，其余高亮文章
const activeMenu = computed(() => (route.path.startsWith('/scenes') ? '/scenes' : '/articles'))
</script>

<template>
  <el-container class="layout">
    <el-header class="header">
      <div class="brand" @click="router.push('/articles')">英语学习 · 数据管理</div>
      <el-menu
        mode="horizontal"
        :default-active="activeMenu"
        :ellipsis="false"
        router
        class="menu"
      >
        <el-menu-item index="/articles">文章管理</el-menu-item>
        <el-menu-item index="/scenes">场景管理</el-menu-item>
      </el-menu>
    </el-header>
    <el-main class="main">
      <router-view />
    </el-main>
  </el-container>
</template>

<style scoped>
.layout {
  min-height: 100%;
}

.header {
  display: flex;
  align-items: center;
  gap: 32px;
  background-color: #fff;
  border-bottom: 1px solid #e4e7ed;
}

.brand {
  font-size: 18px;
  font-weight: 600;
  cursor: pointer;
  white-space: nowrap;
}

.menu {
  border-bottom: none;
}

.main {
  padding: 20px;
}
</style>
