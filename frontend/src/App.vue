<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import AlarmHistory from './components/AlarmHistory.vue'
import api from './services/api'
import ProductionChart from './components/ProductionChart.vue'
import ProductionRateChart from './components/ProductionRateChart.vue'
import ProductionStatistics from './components/ProductionStatistics.vue'

const status = ref(null)
const error = ref(null)
const loading = ref(true)

let intervalId = null

async function fetchStatus() {
  try {
    const response = await api.get('status/')
    status.value = response.data
    error.value = null
  } catch (err) {
    error.value = 'Connection to PLC system failed'
    console.error(err)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchStatus()
  intervalId = setInterval(fetchStatus, 2000)
})

onUnmounted(() => {
  clearInterval(intervalId)
})
</script>

<template>
  <div class="dashboard">

    <header class="header">
      <div>
        <h1>CONVEYOR MONITORING</h1>
        <p>Industrial Control System</p>
      </div>

      <div class="connection">
        <span class="online-dot"></span>
        SYSTEM ONLINE
      </div>
    </header>

    <main>
      <div v-if="loading" class="message">
        Loading system data...
      </div>

      <div v-else-if="error" class="message error">
        {{ error }}
      </div>

      <template v-else-if="status">

        <div class="section-title">
          <h2>LIVE STATUS</h2>
          <span>Automatic refresh: 2 sec</span>
        </div>

        <section class="cards">

          <!-- Counter -->
          <article class="card">
            <div class="card-header">
              <span>PRODUCTION</span>
              <span class="icon">▦</span>
            </div>

            <div class="counter">
              {{ status.counter }}
            </div>

            <div class="card-footer">
              TOTAL PARTS PRODUCED
            </div>
          </article>

          <!-- Motor -->
          <article class="card">
            <div class="card-header">
              <span>MOTOR STATUS</span>
              <span class="icon">⚙</span>
            </div>

            <div
              class="indicator"
              :class="status.motor ? 'active' : 'inactive'"
            >
              {{ status.motor ? 'RUNNING' : 'STOPPED' }}
            </div>

            <div class="card-footer">
              <span
                class="status-dot"
                :class="status.motor ? 'green' : 'gray'"
              ></span>
              DRIVE STATUS
            </div>
          </article>

          <!-- Mode -->
          <article class="card">
            <div class="card-header">
              <span>OPERATING MODE</span>
              <span class="icon">◈</span>
            </div>

            <div class="indicator mode">
              {{ status.mode }}
            </div>

            <div class="card-footer">
              CURRENT CONTROL MODE
            </div>
          </article>

        </section>
<ProductionStatistics />
<section class="monitoring">

  <article class="card">
    <div class="card-header">
      <span>SENSORS</span>
    </div>

    <div class="sensor-row">
      <span>Entry Sensor</span>
      <strong :class="status.sensor_entry ? 'active' : 'inactive'">
        {{ status.sensor_entry ? 'DETECTED' : 'CLEAR' }}
      </strong>
    </div>

    <div class="sensor-row">
      <span>Exit Sensor</span>
      <strong :class="status.sensor_exit ? 'active' : 'inactive'">
        {{ status.sensor_exit ? 'DETECTED' : 'CLEAR' }}
      </strong>
    </div>
  </article>

  <article class="card alarm-card">
    <div class="card-header">
      <span>ALARM & DIAGNOSTICS</span>
    </div>

    <div
      class="alarm-status"
      :class="status.fault === 'NO FAULT' ? 'no-fault' : 'fault'"
    >
      {{ status.fault === 'NO FAULT' ? 'SYSTEM NORMAL' : 'FAULT DETECTED' }}
    </div>

    <div class="fault-text">
      {{ status.fault }}
    </div>
  </article>

</section>
 <ProductionChart />
 <ProductionRateChart />
 <AlarmHistory /> 
 
        <section class="system-info">
          <div>
            <span>LAST UPDATE</span>
            <strong>{{ status.timestamp }}</strong>
          </div>
        </section>

       
      </template>
    </main>

    <footer>
      Conveyor Monitoring System | TwinCAT 3 + Python + Django
    </footer>

  </div>
</template>

<style>
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background: #111827;
  color: #e5e7eb;
  font-family: Arial, sans-serif;
}

.dashboard {
  max-width: 1400px;
  min-height: 100vh;
  margin: auto;
  padding: 30px;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 25px;
  border-bottom: 1px solid #374151;
}

.header h1 {
  margin: 0;
  font-size: 24px;
  letter-spacing: 2px;
}

.header p {
  color: #9ca3af;
  margin: 8px 0 0;
}

.connection {
  color: #4ade80;
  font-size: 13px;
  font-weight: bold;
}

.online-dot,
.status-dot {
  display: inline-block;
  width: 9px;
  height: 9px;
  border-radius: 50%;
  margin-right: 8px;
}

.online-dot,
.green {
  background: #22c55e;
}

.section-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 35px 0 20px;
}

.section-title h2 {
  font-size: 16px;
  letter-spacing: 2px;
}

.section-title span {
  color: #9ca3af;
  font-size: 12px;
}

.cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

.card {
  background: #1f2937;
  border: 1px solid #374151;
  border-radius: 10px;
  padding: 25px;
  min-height: 190px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  color: #9ca3af;
  font-size: 13px;
  letter-spacing: 1px;
}

.icon {
  font-size: 22px;
  color: #60a5fa;
}

.counter {
  font-size: 48px;
  font-weight: bold;
  color: #60a5fa;
  margin: 25px 0;
}

.indicator {
  font-size: 30px;
  font-weight: bold;
  margin: 30px 0;
}

.active {
  color: #4ade80;
}

.inactive {
  color: #9ca3af;
}

.mode {
  color: #facc15;
}

.card-footer {
  color: #9ca3af;
  font-size: 11px;
  letter-spacing: 1px;
}

.gray {
  background: #9ca3af;
}

.system-info {
  margin-top: 25px;
  padding: 20px;
  background: #1f2937;
  border: 1px solid #374151;
  border-radius: 10px;
}

.system-info span {
  display: block;
  color: #9ca3af;
  font-size: 11px;
  margin-bottom: 8px;
}

.system-info strong {
  font-size: 14px;
}

.message {
  margin-top: 40px;
  text-align: center;
  color: #60a5fa;
}

.error {
  color: #f87171;
}

footer {
  margin-top: 50px;
  padding-top: 20px;
  border-top: 1px solid #374151;
  color: #6b7280;
  text-align: center;
  font-size: 12px;
}
.monitoring {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin-top: 20px;
}

.sensor-row {
  display: flex;
  justify-content: space-between;
  padding: 18px 0;
  border-bottom: 1px solid #374151;
}

.sensor-row strong {
  font-size: 12px;
}

.alarm-status {
  margin: 25px 0 12px;
  font-size: 22px;
  font-weight: bold;
}

.no-fault {
  color: #4ade80;
}

.fault {
  color: #f87171;
}

.fault-text {
  color: #9ca3af;
  font-size: 14px;
}

@media (max-width: 800px) {
  .monitoring {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 800px) {
  .cards {
    grid-template-columns: 1fr;
  }

  .header {
    align-items: flex-start;
    gap: 20px;
    flex-direction: column;
  }
}
</style>