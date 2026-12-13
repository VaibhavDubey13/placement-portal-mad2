
<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const backendMessage = ref('Connecting to backend...')
const connectionStatus = ref('loading')

onMounted(async () => {
  try {
    const response = await axios.get('http://localhost:5000/api/health')
    backendMessage.value = response.data.message
    connectionStatus.value = 'connected'
  } catch (error) {
    backendMessage.value = 'Unable to connect to Flask backend.'
    connectionStatus.value = 'error'
    console.error(error)
  }
})
</script>

<template>
  <div class="container py-5">
    <div class="text-center mb-5">
      <h1 class="fw-bold">Placement Portal</h1>
      <p class="text-secondary">MAD-2 Full Stack Application</p>
    </div>

    <div class="card shadow-sm mx-auto" style="max-width: 550px">
      <div class="card-body p-4 text-center">
        <h4 class="mb-3">System Connection Test</h4>

        <span
          class="badge mb-3"
          :class="{
            'bg-warning text-dark': connectionStatus === 'loading',
            'bg-success': connectionStatus === 'connected',
            'bg-danger': connectionStatus === 'error'
          }"
        >
          {{ connectionStatus.toUpperCase() }}
        </span>

        <p class="mb-0">{{ backendMessage }}</p>
      </div>
    </div>
  </div>
</template>
