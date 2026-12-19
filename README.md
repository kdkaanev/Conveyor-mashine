# Conveyor Automation and Monitoring System

A conveyor automation and monitoring project built with **Beckhoff TwinCAT 3**, EtherCAT I/O simulation, Python ADS communication, Django REST Framework, PostgreSQL, and Vue 3.

## 1. Project Overview

The project demonstrates an industrial conveyor control system with PLC automation, simulated EtherCAT I/O devices, real-time data acquisition, database logging, and a web-based monitoring dashboard.

### Main Features

- PLC control using Structured Text (ST).
- AUTO and MANUAL operating modes.
- Conveyor state machine: IDLE, RUNNING, WAIT_EXIT, FAULT.
- START, STOP, Emergency Stop, and Reset commands.
- Entry and exit sensor simulation.
- Motor and indicator lamp control.
- EtherCAT I/O simulation.
- Python ADS communication with TwinCAT.
- Automatic sensor simulation.
- PostgreSQL data storage.
- Django REST API.
- Vue 3 monitoring dashboard.
- Production statistics, charts, and alarm history.

## 2. System Architecture

```text
┌──────────────────────────────┐
│       TwinCAT 3 PLC          │
│                              │
│  Conveyor Control Program    │
│  Structured Text             │
└──────────────┬───────────────┘
               │
               │ EtherCAT
               ▼
┌──────────────────────────────┐
│       EtherCAT I/O           │
│                              │
│  EK1100 - Coupler            │
│  EL1008 - Digital Inputs     │
│  EL2008 - Digital Outputs    │
└──────────────┬───────────────┘
               │
               │ ADS
               ▼
┌──────────────────────────────┐
│          Python              │
│                              │
│  ADS Communication           │
│  Sensor Simulation           │
│  Database Logging            │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│         PostgreSQL           │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│    Django REST Framework     │
│          REST API            │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│          Vue 3               │
│      Monitoring Dashboard    │
│                              │
│  Charts / Statistics         │
│  Alarm History               │
└──────────────────────────────┘
```

## 3. Technologies

| Component | Technology |
|---|---|
| PLC | Beckhoff TwinCAT 3 |
| Programming Language | Structured Text (ST) |
| Fieldbus | EtherCAT |
| I/O Simulation | EK1100, EL1008, EL2008 |
| PLC Communication | ADS |
| Data Acquisition | Python, pyads |
| Backend | Django, Django REST Framework |
| Database | PostgreSQL |
| Frontend | Vue 3, Vite |
| Charts | Chart.js, vue-chartjs |

## 4. Repository Structure

```text
Conveyor-mashine/
│
├── TwinCAT Project Conveyor/
│   └── TwinCAT PLC and EtherCAT project
│
├── python_ads/
│   ├── auto_sensor_simulator.py
│   ├── check_symbols.py
│   ├── monitor_plc.py
│   ├── save_to_db.py
│   ├── simulate_sensors.py
│   ├── test_ads.py
│   ├── test_db.py
│   ├── test_ethercat_io.py
│   └── requirements.txt
│
├── backend/
│   ├── config/
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## 5. Requirements

- Windows 11
- Beckhoff TwinCAT 3
- Python
- Node.js and npm
- PostgreSQL
- Git

The project uses simulated EtherCAT I/O devices and does not require physical EtherCAT terminals for the demonstrated simulation.

## 6. Installation

### Clone the repository

```bash
git clone -b ads https://github.com/kdkaanev/Conveyor-mashine.git
cd Conveyor-mashine
```

### Python environment

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows Git Bash:

```bash
source .venv/Scripts/activate
```

Install Python dependencies:

```bash
pip install -r python_ads/requirements.txt
pip install -r backend/requirements.txt
```

### PostgreSQL

Create a PostgreSQL database and configure the connection using environment variables.

Create `backend/.env`:

```env
SECRET_KEY=your-django-secret-key

DB_NAME=conveyor_db
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

Do not commit `.env` to Git.

### Django backend

```bash
cd backend
python manage.py migrate
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/
```

### Vue frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

The development server will display the frontend URL in the terminal.

## 7. Running the ADS Integration

Start the TwinCAT PLC Runtime and activate the EtherCAT I/O simulation.

The Python ADS scripts communicate with TwinCAT.

### Database logging

In a separate terminal:

```bash
python python_ads/save_to_db.py
```

### Automatic sensor simulation

In another terminal:

```bash
python python_ads/auto_sensor_simulator.py
```

The automatic simulator toggles the simulated EL1008 inputs to demonstrate conveyor operation and generate data for the monitoring dashboard.

Stop the simulator using `Ctrl+C`.

## 8. EtherCAT Configuration

The simulated EtherCAT configuration contains:

- **EK1100** – EtherCAT Coupler
- **EL1008** – 8-channel digital input terminal
- **EL2008** – 8-channel digital output terminal

The EL1008 inputs are linked to PLC variables:

- `GVL_IO.SensorEntry`
- `GVL_IO.SensorExit`

The EL2008 output is linked to the conveyor motor control.

## 9. Data Flow

1. The PLC executes the conveyor control logic.
2. Simulated EtherCAT inputs provide sensor signals.
3. Python communicates with TwinCAT through ADS.
4. Production and status data are stored in PostgreSQL.
5. Django REST API provides data to the frontend.
6. Vue 3 displays production information, charts, statistics, and alarms.

## 10. Project Purpose

This project demonstrates the integration of industrial automation and web technologies, combining PLC programming, EtherCAT communication, Python-based data acquisition, backend development, database management, and frontend visualization.

## 🎬 Project Demonstration

Watch the Conveyor Simulator in action:

**[▶ Watch the Full Demonstration](https://youtu.be/0ifRz0NMD1g)**

The demonstration covers:

- PLC programming with Beckhoff TwinCAT 3 (Structured Text).
- Automatic and Manual operating modes.
- Sensor simulation and EtherCAT I/O.
- TwinCAT HMI visualization.
- Python-based sensor simulation using ADS.
- Real-time web monitoring dashboard.
- Production counter and performance charts.
- Fault detection and alarm monitoring.

English subtitles are available.
