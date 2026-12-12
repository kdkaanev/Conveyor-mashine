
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

const chartData = ref({
  labels: [],
  datasets: [
    {
      label: 'Produced Parts / Minute',
      data: [],
      borderColor: '#4ade80',
      backgroundColor: 'rgba(74, 222, 128, 0.15)',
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
      title: {
        display: true,
        text: 'Parts / Minute',
        color: '#9ca3af',
      },
      ticks: { color: '#9ca3af', precision: 0 },
      grid: { color: '#374151' },
    },
  },
}

async function fetchProductionRate() {
  try {
    const response = await api.get('production-rate/')

    chartData.value = {
      labels: response.data.map(item =>
        new Date(item.minute).toLocaleTimeString()
      ),
      datasets: [
        {
          ...chartData.value.datasets[0],
          data: response.data.map(item => item.parts),
        },
      ],
    }
  } catch (error) {
    console.error('Production rate loading failed:', error)
  }
}

let intervalId = null

onMounted(() => {
  fetchProductionRate()
  intervalId = setInterval(fetchProductionRate, 10000)
})

onUnmounted(() => {
  clearInterval(intervalId)
})
</script>

<template>
  <section class="chart-card">
    <div class="chart-header">
      <h2>PRODUCTION RATE</h2>
      <span>Parts per minute</span>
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
