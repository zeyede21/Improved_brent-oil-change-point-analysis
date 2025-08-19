## 📄 README.md (starter content)

# Brent Oil Change Point Analysis

## 📌 Overview
This project analyzes **Brent crude oil prices** using **Bayesian Change Point Detection** with PyMC.  
The goal is to identify structural breaks in the oil market and link them to major geopolitical and economic events.  
It also delivers an **interactive dashboard (Flask + React)** for stakeholders.

---

## 📂 Project Structure
- `data/` → Raw and processed datasets  
- `notebooks/` → Jupyter notebooks for EDA, modeling, and results  
- `src/` → Python modules for data loading, EDA, and modeling  
- `dashboard/` → Flask backend and React frontend for interactive visualization  
- `reports/` → Interim and final reports  

---
##API endpoints:

GET /api/price

GET /api/returns

GET /api/change_points

GET /api/model_summary

GET /api/events
## 🚀 Setup Instructions
1. Clone the repo:
   ```bash
   git clone https://github.com/your-username/improved_brent-oil-change-point-analysis.git
   cd brent-oil-change-point-analysis

## 2. Setup

### Backend (Flask)
```bash
python -m venv venvimproved
# activate the venv, then:
pip install -r dashboard/backend/requirements.txt
python dashboard/backend/app.py


## 3 Install dependencies:
pip install -r requirements.txt

## 4 Run Jupyter Lab for exploration:
jupyter lab

## 5 Launch Flask backend:
cd dashboard/backend
python app.py

## 6 Launch React frontend:
cd dashboard/frontend
npm install
npm start


📊 Deliverables
Bayesian Change Point Analysis (PyMC model + insights)

Interactive Dashboard (Flask backend + React frontend)

Final Report (policy, investment, operational insights)

👨‍💻 Authors
Zeyede Demsew @ 10 Academy Week 10

---
