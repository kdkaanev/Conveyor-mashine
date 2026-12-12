
<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import api from '../services/api'

const statistics = ref({
  total_produced: 0,
  parts_per_minute: 0,
  motor_runtime_seconds: 0,
  downtime_seconds: 0,
})

let intervalId = null

async function fetchStatistics() {
  try {
    const response = await api.get('statistics/')
    statistics.value = response.data
  } catch (error) {
    console.error('Statistics loading failed:', error)
  }
}

function formatDuration(seconds) {
  const hours = Math.floor(seconds / 3600)
  const minutes = Math.floor((seconds % 3600) / 60)

  return `${String(hours).padStart(2, '0')}:${String(minutes).padStart(2, '0')}`
}

onMounted(() => {
  fetchStatistics()
  intervalId = setInterval(fetchStatistics, 5000)
})

onUnmounted(() => {
  clearInterval(intervalId)
})
</script>

<template>
  <section class="statistics">
    <div class="stat-card">
      <span>TOTAL PRODUCED</span>
      <strong class="blue">{{ statistics.total_produced }}</strong>
      <small>Total parts</small>
    </div>

    <div class="stat-card">
      <span>PARTS / MIN</span>
      <strong class="green">{{ statistics.parts_per_minute }}</strong>
      <small>Last minute</small>
    </div>

    <div class="stat-card">
      <span>MOTOR RUNTIME</span>
      <strong>{{ formatDuration(statistics.motor_runtime_seconds) }}</strong>
      <small>Last hour</small>
    </div>

    <div class="stat-card">
      <span>DOWNTIME</span>
      <strong>{{ formatDuration(statistics.downtime_seconds) }}</strong>
      <small>Last hour</small>
    </div>
  </section>
</template>

<style scoped>
.statistics {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 15px;
  margin-top: 25px;
}

.stat-card {
  display: flex;
  flex-direction: column;
  gap: 12px;
  padding: 22px;
  background: #1f2937;
  border: 1px solid #374151;
  border-radius: 10px;
}

.stat-card span {
  color: #9ca3af;
  font-size: 11px;
  letter-spacing: 1px;
}

.stat-card strong {
  color: #e5e7eb;
  font-size: 30px;
}

.stat-card small {
  color: #9ca3af;
  font-size: 11px;
}

.stat-card .blue {
  color: #60a5fa;
}

.stat-card .green {
  color: #4ade80;
}

@media (max-width: 800px) {
  .statistics {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 450px) {
  .statistics {
    grid-template-columns: 1fr;
  }
}
</style>
