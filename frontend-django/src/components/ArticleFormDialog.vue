<!-- src/components/ArticleFormDialog.vue -->
<script setup lang="ts">
import { reactive, ref, watch } from 'vue'
import { ElMessage, type FormInstance, type FormRules } from 'element-plus'
import { articleApi, type Article } from '@/api/article'

// 父组件传入要编辑的文章；为 null 表示新增
const props = defineProps<{ article: Article | null }>()
// 弹窗显示状态，支持 v-model
const visible = defineModel<boolean>({ required: true })
const emit = defineEmits<{ saved: [] }>()

const formRef = ref<FormInstance>()
const submitting = ref(false)
const levels = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']

const form = reactive({
  title: '',
  content: '',
  level: 'B1',
  source: 'user_upload',
})

const rules: FormRules = {
  title: [{ required: true, message: '请输入标题', trigger: 'blur' }],
  content: [{ required: true, message: '请输入正文', trigger: 'blur' }],
  level: [{ required: true, message: '请选择难度等级', trigger: 'change' }],
}

// 每次打开弹窗时回填数据
watch(visible, (opened) => {
  if (!opened) return
  formRef.value?.clearValidate()
  if (props.article) {
    form.title = props.article.title
    form.content = props.article.content
    form.level = props.article.level
    form.source = props.article.source
  } else {
    form.title = ''
    form.content = ''
    form.level = 'B1'
    form.source = 'user_upload'
  }
})

async function handleSubmit() {
  if (!formRef.value) return
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  submitting.value = true
  try {
    if (props.article) {
      await articleApi.update(props.article.id, { ...form })
      ElMessage.success('更新成功')
    } else {
      await articleApi.create({ ...form })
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
    :title="article ? '编辑文章' : '新增文章'"
    width="640px"
    destroy-on-close
  >
    <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
      <el-form-item label="标题" prop="title">
        <el-input
          v-model="form.title"
          maxlength="200"
          show-word-limit
          placeholder="请输入英文文章标题"
        />
      </el-form-item>
      <el-form-item label="难度" prop="level">
        <el-select v-model="form.level" style="width: 160px">
          <el-option v-for="level in levels" :key="level" :label="level" :value="level" />
        </el-select>
      </el-form-item>
      <el-form-item label="来源">
        <el-input v-model="form.source" maxlength="200" placeholder="例如 user_upload" />
      </el-form-item>
      <el-form-item label="正文" prop="content">
        <el-input
          v-model="form.content"
          type="textarea"
          :rows="10"
          placeholder="请输入英文正文"
        />
      </el-form-item>
    </el-form>
    <template #footer>
      <el-button @click="visible = false">取消</el-button>
      <el-button type="primary" :loading="submitting" @click="handleSubmit">保存</el-button>
    </template>
  </el-dialog>
</template>
