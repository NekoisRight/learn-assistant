<!-- src/views/ArticleListView.vue -->
<script setup lang="ts">
import { onMounted, reactive, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { articleApi, type Article } from '@/api/article'
import ArticleFormDialog from '@/components/ArticleFormDialog.vue'

const list = ref<Article[]>([])
const total = ref(0)
const loading = ref(false)

// 查询条件
const query = reactive({
  page: 1,
  page_size: 10,
  keyword: '',
  level: '',
})

const levels = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']

// 新增/编辑弹窗
const dialogVisible = ref(false)
const editingArticle = ref<Article | null>(null)

// 难度对应的标签颜色
function levelTagType(level: string): 'success' | 'warning' | 'danger' {
  if (level === 'A1' || level === 'A2') return 'success'
  if (level === 'B1' || level === 'B2') return 'warning'
  return 'danger'
}

async function fetchList() {
  loading.value = true
  try {
    const data = await articleApi.list(query)
    list.value = data.items
    total.value = data.total
  } finally {
    loading.value = false
  }
}

function handleSearch() {
  query.page = 1
  fetchList()
}

function handleReset() {
  query.keyword = ''
  query.level = ''
  handleSearch()
}

function openCreate() {
  editingArticle.value = null
  dialogVisible.value = true
}

function openEdit(row: Article) {
  editingArticle.value = row
  dialogVisible.value = true
}

async function handleDelete(row: Article) {
  try {
    await ElMessageBox.confirm(
      `确定删除文章「${row.title}」吗？其下的场景会一起删除。`,
      '删除确认',
      { type: 'warning' },
    )
  } catch {
    // 用户取消
    return
  }
  await articleApi.remove(row.id)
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

onMounted(fetchList)
</script>

<template>
  <el-card shadow="never">
    <div class="toolbar">
      <el-input
        v-model="query.keyword"
        placeholder="按标题搜索"
        clearable
        style="width: 220px"
        @keyup.enter="handleSearch"
        @clear="handleSearch"
      />
      <el-select
        v-model="query.level"
        placeholder="全部难度"
        clearable
        style="width: 140px"
        @change="handleSearch"
      >
        <el-option v-for="level in levels" :key="level" :label="level" :value="level" />
      </el-select>
      <el-button type="primary" @click="handleSearch">查询</el-button>
      <el-button @click="handleReset">重置</el-button>
      <div class="spacer" />
      <el-button type="primary" @click="openCreate">新增文章</el-button>
    </div>

    <el-table v-loading="loading" :data="list" border stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="title" label="标题" min-width="220" show-overflow-tooltip />
      <el-table-column label="难度" width="90" align="center">
        <template #default="{ row }">
          <el-tag :type="levelTagType(row.level)">{{ row.level }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="source" label="来源" width="150" show-overflow-tooltip />
      <el-table-column prop="scene_count" label="场景数" width="90" align="center" />
      <el-table-column prop="created_at" label="创建时间" width="170" />
      <el-table-column label="操作" width="150" fixed="right">
        <template #default="{ row }">
          <el-button link type="primary" @click="openEdit(row)">编辑</el-button>
          <el-button link type="danger" @click="handleDelete(row)">删除</el-button>
        </template>
      </el-table-column>
      <template #empty>
        <el-empty description="暂无文章，点击右上角「新增文章」开始" />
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

    <ArticleFormDialog v-model="dialogVisible" :article="editingArticle" @saved="handleSaved" />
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
