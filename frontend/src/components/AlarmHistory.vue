
<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import api from '../services/api'

const alarms = ref([])
const loading = ref(true)
const error = ref(null)

let intervalId = null

async function fetchAlarms() {
  try {
    const response = await api.get('alarms/')
    alarms.value = response.data
    error.value = null
  } catch (err) {
    error.value = 'Failed to load alarm history'
    console.error(err)
  } finally {
    loading.value = false
  }
}

function formatDate(value) {
  return new Date(value).toLocaleString()
}

onMounted(() => {
  fetchAlarms()
  intervalId = setInterval(fetchAlarms, 5000)
})

onUnmounted(() => {
  clearInterval(intervalId)
})
</script>

<template>
  <section class="alarm-history">
    <div class="history-header">
      <h2>ALARM HISTORY</h2>
      <span>Last 50 events</span>
    </div>

    <p v-if="loading" class="empty">Loading alarms...</p>

    <p v-else-if="error" class="error">
      {{ error }}
    </p>

    <p v-else-if="alarms.length === 0" class="empty">
      No alarm events recorded
    </p>

    <div v-else class="table-wrapper">
      <table>
        <thead>
          <tr>
            <th>DATE & TIME</th>
            <th>FAULT DESCRIPTION</th>
            <th>STATUS</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="(alarm, index) in alarms" :key="index">
            <td>{{ formatDate(alarm.timestamp) }}</td>
            <td class="fault-text">{{ alarm.fault }}</td>
            <td>
              <span class="fault-badge">FAULT</span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>
</template>

<style scoped>
.alarm-history {
  margin-top: 25px;
  padding: 25px;
  background: #1f2937;
  border: 1px solid #374151;
  border-radius: 10px;
}

.history-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.history-header h2 {
  color: #e5e7eb;
  font-size: 16px;
  letter-spacing: 2px;
}

.history-header span {
  color: #9ca3af;
  font-size: 12px;
}

.table-wrapper {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
}

th {
  padding: 12px;
  color: #9ca3af;
  font-size: 11px;
  letter-spacing: 1px;
  border-bottom: 1px solid #374151;
}

td {
  padding: 14px 12px;
  color: #d1d5db;
  font-size: 13px;
  border-bottom: 1px solid #374151;
}

.fault-text {
  color: #f87171;
  font-weight: bold;
}

.fault-badge {
  padding: 5px 10px;
  border-radius: 4px;
  background: rgba(239, 68, 68, 0.15);
  color: #f87171;
  font-size: 11px;
  font-weight: bold;
}

.empty {
  color: #9ca3af;
  text-align: center;
  padding: 25px;
}

.error {
  color: #f87171;
  text-align: center;
}
</style>
