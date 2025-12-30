<script setup lang="ts">
import { ref } from 'vue'
import ImageUploader from '@/components/ImageUploader.vue'
import ResultPanel from '@/components/ResultPanel.vue'

type ExtractResult = {
  text_detected: boolean
  regions_detected: number
  extracted_text: string
}

const result = ref<ExtractResult | null>(null)
</script>

<template>
  <div class="flex flex-col gap-6">
    <ImageUploader @result="result = $event" />
    <ResultPanel v-if="result" :data="result" />
  </div>
</template>
