# 📊 fastapi-analytics-api

A FastAPI-based microservice for collecting and querying time-series analytics data using TimescaleDB and Docker.

## 🚀 Overview

This project implements a lightweight analytics API using **FastAPI**. It allows you to:
- Ingest custom event/metric data via POST requests
- Query aggregated data over a time range
- Store data efficiently using **PostgreSQL + TimescaleDB**
- Run the API and DB in containers using **Docker Compose**

Built by following the excellent [FastAPI Analytics API tutorial](https://www.youtube.com/watch?v=tiBeLLv5GJo) by *Coding for Entrepreneurs*, with custom improvements and adjustments.

---

## 🛠️ Tech Stack

- **FastAPI** – Python web framework for building APIs
- **Pydantic** – Data validation and serialization
- **PostgreSQL** – Relational database
- **TimescaleDB** – PostgreSQL extension for time-series analytics
- **Docker + Docker Compose** – For containerized development

---

## 📂 Project Structure

```bash
.
├── nbs/ # Jupyter notebooks for testing and exploration
│ ├── 1-verify-api-event-route.ipynb
│ ├── 2-basic-data-types.ipynb
│ ├── 3-list-data-types.ipynb
│ ├── 4-send-data-to-api.ipynb
│ ├── 4t-send-data-to-the-api.ipynb
│ ├── 5-sqlmodel-queries.ipynb
│ ├── financial-assistant.ipynb # Custom work (possibly related to another project)
│ └── hello-world.ipynb
│
├── src/
│ ├── api/
│ │ ├── db/ # Database setup & queries
│ │ ├── events/ # Event route logic
│ │ ├── init.py
│ │ └── main.py # FastAPI entry point
│
├── .env # Local environment variables
├── .env.compose # Docker-specific env vars
├── analytics-api.code-workspace # VS Code workspace file
├── compose.yaml # Docker Compose file
├── Dockerfile.web # Dockerfile for FastAPI app
├── requirements.txt # Python dependencies
└── README.md
```


## 🧠 Why This Project?

I built this project to get hands-on with:

✅ Building a production-grade API with FastAPI.  
✅ Handling time-series data in TimescaleDB.    
✅ Working with Docker + .env configs.  
✅ Writing clean, modular Python backend code.  
✅ Testing API endpoints using Jupyter notebooks.   


## ❓ Questions & Answers

### 💡 Why did you build this project?

To explore how FastAPI handles real-world API design, particularly around analytics data. I wanted to:
- Learn to design clean RESTful endpoints.
- Integrate a time-series database (TimescaleDB) with a modern backend.
- Practice modular Python coding with Dockerized microservices.

---

### 🤔 What does this project demonstrate about your skills?

- I can build backend APIs from scratch using **FastAPI** and **Pydantic**.
- I'm comfortable setting up and integrating **PostgreSQL**, **Docker**, and **Jupyter Notebooks** in a full workflow.
- I understand **project structuring**, `.env` configurations, and building in a **production-like environment**.
- I think about **testing and usability** by including notebooks that simulate API usage.

---

### 🛠️ What challenges did you face?

- Structuring the app in a scalable way (not just a single-file FastAPI app).
- Managing Docker Compose with environment-specific variables.
- Working with TimescaleDB SQL extensions to optimize time-based queries.
- Designing a flexible data model for arbitrary metric events.

---

### 📈 How could this project be extended in the future?

- 🔐 Add OAuth2 or API key-based authentication.
- 📊 Build a frontend dashboard with React or Next.js to visualize analytics.
- 📉 Integrate Prometheus & Grafana for live monitoring.
- 🔁 Add background workers (Celery or FastAPI tasks) to handle heavy processing asynchronously.

---

### 👀 What should others look at first?

Start with:
- `nbs/1-verify-api-event-route.ipynb` — a gentle intro to how the API works.
- `src/api/main.py` — the entry point of the FastAPI app.
- `compose.yaml` — how the whole project runs in Docker.
