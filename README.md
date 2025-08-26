# 🚗 Parking Lot System — FastAPI Project

A production-minded **Parking Lot Management System** built with **FastAPI + SQLite** (with optional Postgres/Redis/Kafka).  
Implements **smart spot allocation, ticketing, billing, and APIs** with a scalable system design.

---

## ✨ Features
- Multiple levels and spot types: `MOTORCYCLE`, `COMPACT`, `LARGE`, `EV`
- Smart spot allocation (nearest-fit based on vehicle type)
- Issue tickets on entry, compute fee on exit (base + hourly)
- Query available spots & tickets
- Mocked payment endpoint
- Idempotent operations (ticket status prevents duplication)
- Ready for **Docker** and local development

---

## 🏗️ System Design
+---------------+ +------------------+ +------------------+
| Mobile/Web | <----> | API Gateway | <----> | Parking Service |
+---------------+ +------------------+ +------------------+
|
v
+------------+
| Database |
| (SQLite/ |
| Postgres) |
+------------+
|
v
+------------+
| Cache |
| (Redis) |
+------------+

yaml
Copy
Edit

Optional async flows:
- Entry/Exit events → Kafka → Analytics/Revenue
- Payments → Queue → Reconciliation worker

---

## 📂 Project Structure
parking-lot/
├─ app/
│ ├─ main.py
│ ├─ core/
│ │ ├─ config.py
│ │ └─ db.py
│ ├─ models/
│ │ └─ entities.py
│ ├─ services/
│ │ ├─ alloc.py
│ │ └─ billing.py
│ └─ routers/
│ ├─ setup.py
│ ├─ entry_exit.py
│ ├─ spots.py
│ └─ tickets.py
├─ tests/
│ └─ test_flow.py
├─ requirements.txt
├─ Dockerfile
└─ docker-compose.yml

yaml
Copy
Edit

---

## ⚡ Quickstart (Local)

1. Clone repo & enter folder:
   ```bash
   git clone https://github.com/workforyou786/Parking-Lot-System.git
   cd Parking-Lot-System
Create virtual environment & install dependencies:

bash
Copy
Edit
python3 -m venv .venv
source .venv/bin/activate   # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
Run the server:

bash
Copy
Edit
uvicorn app.main:app --reload
Open Swagger docs: 👉 http://127.0.0.1:8000/docs

🐳 Run with Docker
bash
Copy
Edit
docker build -t parking-lot .
docker run -p 8000:8000 parking-lot
Or with Postgres (via docker-compose):

bash
Copy
Edit
docker-compose up --build
🔗 API Endpoints
POST /v1/setup/demo → seed demo lot with levels, spots, and rates

POST /v1/entry → allocate spot & issue ticket

POST /v1/exit/{ticketId} → compute fee & close ticket

GET /v1/spots → query free/occupied spots

GET /v1/tickets/{id} → fetch ticket details

POST /v1/payments/{ticketId} → mock payment

🧪 Tests
Run simple flow tests with:

bash
Copy
Edit
pytest
🚀 Next Steps
Add EV charging session metering

Reservation system with Redis TTL

Real payment gateway integration

Admin dashboard (React/Next.js)
