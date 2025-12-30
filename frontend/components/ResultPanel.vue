<script setup lang="ts">
defineProps<{
  data: {
    text_detected: boolean
    regions_detected: number
    extracted_text: string
  }
}>()
</script>

<template>
  <div class="mt-6 p-4 rounded-lg bg-slate-900 text-slate-200">
    <h3 class="text-lg font-semibold mb-3">Extraction Result</h3>

    <div class="mb-2">
      <span class="font-medium">Text detected:</span>
      <span class="ml-2">
        {{ data.text_detected ? 'Yes' : 'No' }}
      </span>
    </div>

    <div class="mb-2">
      <span class="font-medium">Regions detected:</span>
      <span class="ml-2">
        {{ data.regions_detected }}
      </span>
    </div>

    <div class="mt-3">
      <span class="font-medium">Extracted text:</span>
      <pre class="mt-2 whitespace-pre-wrap text-sm bg-black/40 p-3 rounded">
{{ data.extracted_text || 'No readable text detected' }}
      </pre>
    </div>
  </div>
</template>
