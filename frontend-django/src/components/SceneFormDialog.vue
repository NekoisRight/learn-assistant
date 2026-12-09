<!-- src/components/SceneFormDialog.vue -->
<script setup lang="ts">
import { reactive, ref, watch } from 'vue'
import { ElMessage, type FormInstance, type FormRules } from 'element-plus'
import type { Article } from '@/api/article'
import { sceneApi, type Scene } from '@/api/scene'

// 父组件传入要编辑的场景（null 表示新增）以及可选的文章列表
const props = defineProps<{
  scene: Scene | null
  articles: Article[]
}>()
const visible = defineModel<boolean>({ required: true })
const emit = defineEmits<{ saved: [] }>()

const formRef = ref<FormInstance>()
const submitting = ref(false)

const form = reactive<{ article_id: number | null; title: string; goal: string }>({
  article_id: null,
  title: '',
  goal: '',
})

const rules: FormRules = {
  article_id: [{ required: true, message: '请选择所属文章', trigger: 'change' }],
  title: [{ required: true, message: '请输入场景标题', trigger: 'blur' }],
  goal: [{ required: true, message: '请输入场景目标', trigger: 'blur' }],
}

// 每次打开弹窗时回填数据
watch(visible, (opened) => {
  if (!opened) return
  formRef.value?.clearValidate()
  if (props.scene) {
    form.article_id = props.scene.article_id
    form.title = props.scene.title
    form.goal = props.scene.goal
  } else {
    form.article_id = props.articles[0]?.id ?? null
    form.title = ''
    form.goal = ''
  }
})

async function handleSubmit() {
  if (!formRef.value) return
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid || !form.article_id) return

  submitting.value = true
  try {
    const payload = {
      article_id: form.article_id,
      title: form.title,
      goal: form.goal,
    }
    if (props.scene) {
      await sceneApi.update(props.scene.id, payload)
      ElMessage.success('更新成功')
    } else {
      await sceneApi.create(payload)
      ElMessage.success('创建成功')
    }
    visible.value = false
    emit('saved')
  } finally {
    submitting.value = false
  }
}
</script>

<template>
  <el-dialog
    v-model="visible"
    :title="scene ? '编辑场景' : '新增场景'"
    width="560px"
    destroy-on-close
  >
    <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
      <el-form-item label="所属文章" prop="article_id">
        <el-select
          v-model="form.article_id"
          filterable
          placeholder="请选择所属文章"
          style="width: 100%"
        >
          <el-option
            v-for="article in articles"
            :key="article.id"
            :label="article.title"
            :value="article.id"
          />
        </el-select>
      </el-form-item>
      <el-form-item label="场景标题" prop="title">
        <el-input
          v-model="form.title"
          maxlength="200"
          show-word-limit
          placeholder="例如 At the Airport"
        />
      </el-form-item>
      <el-form-item label="场景目标" prop="goal">
        <el-input
          v-model="form.goal"
          type="textarea"
          :rows="5"
          placeholder="描述该场景要练习的目标，例如 学会问路和办理登机"
        />
      </el-form-item>
    </el-form>
    <template #footer>
      <el-button @click="visible = false">取消</el-button>
      <el-button type="primary" :loading="submitting" @click="handleSubmit">保存</el-button>
    </template>
  </el-dialog>
</template>
