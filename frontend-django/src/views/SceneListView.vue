<!-- src/views/SceneListView.vue -->
<script setup lang="ts">
import { onMounted, reactive, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { articleApi, type Article } from '@/api/article'
import { sceneApi, type Scene } from '@/api/scene'
import SceneFormDialog from '@/components/SceneFormDialog.vue'

const list = ref<Scene[]>([])
const total = ref(0)
const loading = ref(false)
// 文章下拉选项（用于筛选和场景表单）
const articles = ref<Article[]>([])

const query = reactive<{
  page: number
  page_size: number
  keyword: string
  article_id?: number
}>({
  page: 1,
  page_size: 10,
  keyword: '',
  article_id: undefined,
})

const dialogVisible = ref(false)
const editingScene = ref<Scene | null>(null)

async function fetchList() {
  loading.value = true
  try {
    const data = await sceneApi.list(query)
    list.value = data.items
    total.value = data.total
  } finally {
    loading.value = false
  }
}

async function fetchArticles() {
  const data = await articleApi.list({ page: 1, page_size: 100 })
  articles.value = data.items
}

function handleSearch() {
  query.page = 1
  fetchList()
}

function handleReset() {
  query.keyword = ''
  query.article_id = undefined
  handleSearch()
}

function openCreate() {
  editingScene.value = null
  dialogVisible.value = true
}

function openEdit(row: Scene) {
  editingScene.value = row
  dialogVisible.value = true
}

async function handleDelete(row: Scene) {
  try {
    await ElMessageBox.confirm(`确定删除场景「${row.title}」吗？`, '删除确认', {
      type: 'warning',
    })
  } catch {
    return
  }
  await sceneApi.remove(row.id)
  ElMessage.success('删除成功')
  // 若删掉当前页最后一条，自动回到上一页
  if (list.value.length === 1 && query.page > 1) {
    query.page -= 1
  }
  fetchList()
}

function handleSaved() {
  dialogVisible.value = false
  fetchList()
}

onMounted(() => {
  fetchList()
  fetchArticles()
})
</script>

<template>
  <el-card shadow="never">
    <div class="toolbar">
      <el-input
        v-model="query.keyword"
        placeholder="按场景标题搜索"
        clearable
        style="width: 220px"
        @keyup.enter="handleSearch"
        @clear="handleSearch"
      />
      <el-select
        v-model="query.article_id"
        placeholder="全部文章"
        clearable
        filterable
        style="width: 220px"
        @change="handleSearch"
      >
        <el-option
          v-for="article in articles"
          :key="article.id"
          :label="article.title"
          :value="article.id"
        />
      </el-select>
      <el-button type="primary" @click="handleSearch">查询</el-button>
      <el-button @click="handleReset">重置</el-button>
      <div class="spacer" />
      <el-button type="primary" :disabled="articles.length === 0" @click="openCreate">
        新增场景
      </el-button>
    </div>

    <el-table v-loading="loading" :data="list" border stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="article_title" label="所属文章" min-width="200" show-overflow-tooltip />
      <el-table-column prop="title" label="场景标题" min-width="180" show-overflow-tooltip />
      <el-table-column prop="goal" label="场景目标" min-width="260" show-overflow-tooltip />
      <el-table-column label="操作" width="150" fixed="right">
        <template #default="{ row }">
          <el-button link type="primary" @click="openEdit(row)">编辑</el-button>
          <el-button link type="danger" @click="handleDelete(row)">删除</el-button>
        </template>
      </el-table-column>
      <template #empty>
        <el-empty description="暂无场景，点击右上角「新增场景」开始" />
      </template>
    </el-table>

    <el-pagination
      v-model:current-page="query.page"
      v-model:page-size="query.page_size"
      class="pagination"
      :total="total"
      :page-sizes="[10, 20, 50]"
      layout="total, sizes, prev, pager, next, jumper"
      @current-change="fetchList"
      @size-change="handleSearch"
    />

    <SceneFormDialog
      v-model="dialogVisible"
      :scene="editingScene"
      :articles="articles"
      @saved="handleSaved"
    />
  </el-card>
</template>

<style scoped>
.toolbar {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
}

.spacer {
  flex: 1;
}

.pagination {
  margin-top: 16px;
  justify-content: flex-end;
}
</style>
