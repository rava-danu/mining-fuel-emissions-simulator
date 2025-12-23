# Mining Fuel Cost, CO₂ Emissions, and Hauling Cycle Simulator

**IsiDuluBang** is an academic, Python-based simulation tool for estimating fuel cost,
CO₂ emissions, and hauling cycle performance in surface mining operations.

Developed during the first semester of Petroleum Engineering at ITB, this project focuses
on translating mining operation assumptions into a deterministic computational model,
rather than building a production-ready decision-support system.

---

## Project Scope

The application models a simplified loader–truck hauling system by decomposing one
operational cycle into discrete components and computing performance, cost, and
emissions metrics per cycle and per hour.

The emphasis is on **system structure and variable relationships**, not calibration
against real mine data.

---

## Core Features

### 1. Fuel Refill Logic
- Refill triggered when remaining fuel drops below 20% of tank/battery capacity
- Refilled amount computed deterministically
- Supports diesel, gasoline, and electric vehicles

### 2. Cost and Emissions Modeling
- Fuel and electricity cost calculated using fixed unit prices
- CO₂ emissions calculated using fixed emission factors
- Separate accounting for fuel-based and electric energy consumption

### 3. Hauling Cycle Simulation
A full cycle is decomposed into:
- loading (number of passes × loader cycle time)
- loaded travel
- empty travel
- dumping
- queuing delay

Total cycle time is derived by summation of all components.

### 4. Productivity Estimation
- Trips per hour derived from cycle time
- Hourly production calculated from payload × trips per hour

### 5. Output Metrics
- Cycle time (minutes)
- Trips per hour
- Hourly production
- Fuel and energy consumption per cycle
- Cost per cycle
- CO₂ emissions per cycle

---

## Implementation Overview

### Tech Stack
- **Python** — core modeling and simulation logic
- **Flask** — web framework and request handling
- **Jinja2** — server-side HTML templating
- **JavaScript (Chart.js)** — frontend visualization only
- **HTML / CSS** — presentation layer

> All engineering calculations are implemented in Python.  
> JavaScript is used exclusively for visualizing computed results.

---

## Modeling Assumptions

- Linear relationships between fuel/energy use and cost
- Linear relationships between fuel use and CO₂ emissions
- Fixed fuel prices and emission factors
- No stochastic delays or operational variability
- No calibration to site-specific mine data
- Electricity treated as zero direct emissions (no grid factor)

These assumptions are intentional and appropriate for an early-stage academic prototype.

---

## Limitations and Future Work

- Calibration using real fleet and operational data
- More detailed emissions accounting (e.g. grid emission factors)
- Inclusion of road gradient, rolling resistance, and speed variability
- Separation of core simulation into a standalone analytical module
- Improved validation, testing, and documentation

---

## Disclaimer

This project is intended for educational and exploratory purposes only.
It is not designed for operational planning or decision-making without
further validation and refinement.
