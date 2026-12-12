
<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { Line } from 'vue-chartjs'
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  LineElement,
  PointElement,
  CategoryScale,
  LinearScale,
} from 'chart.js'
import api from '../services/api'

ChartJS.register(
  Title,
  Tooltip,
  Legend,
  LineElement,
  PointElement,
  CategoryScale,
  LinearScale
)

const history = ref([])
let intervalId = null

const chartData = ref({
  labels: [],
  datasets: [
    {
      label: 'Produced Parts',
      data: [],
      borderColor: '#60a5fa',
      backgroundColor: 'rgba(96, 165, 250, 0.15)',
      fill: true,
      tension: 0.3,
      pointRadius: 3,
    },
  ],
})

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      labels: { color: '#e5e7eb' },
    },
  },
  scales: {
    x: {
      ticks: { color: '#9ca3af' },
      grid: { color: '#374151' },
    },
    y: {
      beginAtZero: true,
      ticks: { color: '#9ca3af' },
      grid: { color: '#374151' },
    },
  },
}

async function fetchHistory() {
  try {
    const response = await api.get('history/')
    history.value = response.data

    chartData.value = {
      labels: history.value.map(item =>
        new Date(item.timestamp).toLocaleTimeString()
      ),
      datasets: [
        {
          ...chartData.value.datasets[0],
          data: history.value.map(item => item.counter),
        },
      ],
    }
  } catch (error) {
    console.error('History loading failed:', error)
  }
}

onMounted(() => {
  fetchHistory()
  intervalId = setInterval(fetchHistory, 5000)
})

onUnmounted(() => {
  clearInterval(intervalId)
})
</script>

<template>
  <section class="chart-card">
    <div class="chart-header">
      <h2>PRODUCTION HISTORY</h2>
      <span>Last 100 records</span>
    </div>

    <div class="chart-container">
      <Line :data="chartData" :options="chartOptions" />
    </div>
  </section>
</template>

<style scoped>
.chart-card {
  margin-top: 25px;
  padding: 25px;
  background: #1f2937;
  border: 1px solid #374151;
  border-radius: 10px;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.chart-header h2 {
  font-size: 16px;
  letter-spacing: 2px;
  color: #e5e7eb;
}

.chart-header span {
  color: #9ca3af;
  font-size: 12px;
}

.chart-container {
  position: relative;
  height: 300px;
}
</style>
