<script setup lang="ts">
import { ref } from 'vue'
import { useApi } from '@/composables/useApi'

const api = useApi()

const file = ref<File | null>(null)
const loading = ref(false)
const error = ref<string | null>(null)

const emit = defineEmits<{
  (e: 'result', value: any): void
}>()

const onFileChange = (event: Event) => {
  const target = event.target as HTMLInputElement
  if (target.files && target.files.length > 0) {
    file.value = target.files[0]
    error.value = null
  }
}

const extractText = async () => {
  if (!file.value) {
    error.value = 'Please select an image'
    return
  }

  const formData = new FormData()
  formData.append('file', file.value)

  loading.value = true
  error.value = null

  try {
    const result = await api.extractText(formData)
    emit('result', result)
  } catch (err) {
    console.error(err)
    error.value = 'Failed to extract text. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="uploader">
    <input
      type="file"
      accept="image/*"
      @change="onFileChange"
    />

    <button
      @click="extractText"
      :disabled="loading"
    >
      {{ loading ? 'Processing…' : 'Extract Text' }}
    </button>

    <p v-if="error" class="error">
      {{ error }}
    </p>
  </div>
</template>

<style scoped>
.uploader {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

button {
  padding: 10px 14px;
  background: #1f2937;
  color: #fff;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.error {
  color: #ef4444;
  font-size: 14px;
}
</style>
