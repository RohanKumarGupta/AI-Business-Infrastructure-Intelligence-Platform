# 🚀 AI Business Infrastructure Intelligence Platform

An AI-powered SaaS platform that combines three intelligent agents to analyze market opportunities, estimate infrastructure costs, and generate comprehensive business feasibility reports.

![Platform](https://img.shields.io/badge/Platform-SaaS-blue)
![Backend](https://img.shields.io/badge/Backend-FastAPI-green)
![Frontend](https://img.shields.io/badge/Frontend-Next.js%2015-black)
![AI](https://img.shields.io/badge/AI-LangChain-orange)

## ✨ Features

- 🔍 **Market Scout Agent** — Analyzes industry trends, identifies problems, generates startup ideas
- 💰 **Cost Optimization Agent** — Estimates cloud infrastructure costs with real AWS pricing models
- 📊 **Feasibility Agent** — Calculates TAM/SAM/SOM, ROI, risk scores, growth projections
- 📄 **PDF Report Export** — Download professional business intelligence reports
- 🔐 **JWT Authentication** — Secure login/register with role-based access
- 📈 **Interactive Dashboard** — Charts and visualizations powered by Recharts
- 🔎 **Semantic Search** — ChromaDB vector store for searching analysis history
- 🐳 **Docker Ready** — Full Docker Compose setup for one-command deployment

## 🏗 Architecture

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Next.js    │────▶│   FastAPI    │────▶│  PostgreSQL  │
│   Frontend   │     │   Backend    │     │   Database   │
└──────────────┘     └──────┬───────┘     └──────────────┘
                            │
                     ┌──────┴───────┐
                     │    Celery    │──── Redis
                     │   Workers   │
                     └──────┬───────┘
                            │
              ┌─────────────┼─────────────┐
              │             │             │
        ┌─────┴─────┐ ┌────┴────┐ ┌──────┴──────┐
        │  Market   │ │  Cost   │ │ Feasibility │
        │  Scout    │ │Optimizer│ │   Agent     │
        └───────────┘ └─────────┘ └─────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- Node.js 20+
- PostgreSQL 16
- Redis 7

### Option 1: Docker Compose (Recommended)

```bash
# Clone and start everything
cd op
docker-compose up --build
```

Open http://localhost:3000 and you're ready!

### Option 2: Manual Setup

#### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Copy env config
copy ..\.env.example .env    # Windows
# cp ../.env.example .env    # macOS/Linux

# Start the server
uvicorn app.main:app --reload --port 8000
```

#### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Open http://localhost:3000

### Default Access
API Documentation: http://localhost:8000/docs

## 📁 Project Structure

```
op/
├── backend/                  # FastAPI backend
│   ├── app/
│   │   ├── agents/           # AI agent implementations
│   │   │   ├── market_scout.py
│   │   │   ├── cost_optimizer.py
│   │   │   ├── feasibility.py
│   │   │   ├── orchestrator.py
│   │   │   └── vector_store.py
│   │   ├── api/              # API routes
│   │   │   ├── deps.py
│   │   │   └── routes/
│   │   ├── core/             # Config, security, database
│   │   ├── models/           # SQLAlchemy ORM models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # PDF generator, etc.
│   │   ├── workers/          # Celery tasks
│   │   └── main.py
│   ├── schema.sql
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/                 # Next.js frontend
│   ├── src/
│   │   ├── app/              # Pages (App Router)
│   │   │   ├── dashboard/
│   │   │   ├── login/
│   │   │   ├── register/
│   │   │   ├── projects/new/
│   │   │   └── reports/[id]/
│   │   └── lib/              # API client, types
│   ├── package.json
│   └── Dockerfile
├── devops/
│   └── k8s/                  # Kubernetes manifests
├── docs/
│   └── aws-deployment-guide.md
├── .github/workflows/        # CI/CD pipeline
├── docker-compose.yml
├── .env.example
└── README.md
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/register` | Register new user |
| POST | `/api/v1/auth/login` | Login and get JWT |
| GET | `/api/v1/auth/me` | Get current user |
| GET | `/api/v1/projects/` | List user projects |
| POST | `/api/v1/projects/` | Create project |
| GET | `/api/v1/projects/{id}` | Get project details |
| DELETE | `/api/v1/projects/{id}` | Delete project |
| POST | `/api/v1/analysis/run/{id}` | Run AI analysis |
| GET | `/api/v1/reports/` | List reports |
| GET | `/api/v1/reports/{id}` | Get report |
| GET | `/api/v1/reports/{id}/pdf` | Download PDF |

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 15, React 19, TypeScript, TailwindCSS v4 |
| Backend | FastAPI, Python 3.12, SQLAlchemy, Pydantic |
| Database | PostgreSQL 16 |
| Cache | Redis 7 |
| Task Queue | Celery |
| AI/ML | LangChain, ChromaDB |
| Charts | Recharts |
| PDF | fpdf2 |
| DevOps | Docker, Kubernetes, GitHub Actions |
| Cloud | AWS (EKS, RDS, S3, CloudFront) |

## 📜 License

MIT License — see [LICENSE](LICENSE) for details.
