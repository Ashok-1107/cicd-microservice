# CI/CD Pipeline for Backend Microservice

A User Profile REST API built with **FastAPI + Python**, with a fully automated **GitHub Actions CI/CD pipeline** that lints, tests, containerizes, and deploys on every push to `main`.

---

## Pipeline Overview

```
Push to main
     │
     ├── 1. Lint          → flake8 code style check
     ├── 2. Security Scan → pip-audit vulnerability scan
     ├── 3. Tests         → pytest (12 tests)
     ├── 4. Docker Build  → build + push to Docker Hub
     └── 5. Deploy        → simulated staging deployment
```

Every step must pass before the next one runs. If tests fail, Docker never builds.

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/users` | Create a user |
| GET | `/users` | List all users |
| GET | `/users/{id}` | Get user by ID |
| PUT | `/users/{id}` | Update user |
| DELETE | `/users/{id}` | Delete user |

---

## Project Structure

```
cicd-microservice/
├── .github/
│   └── workflows/
│       └── main.yml        ← CI/CD pipeline definition
├── app/
│   └── main.py             ← FastAPI application
├── tests/
│   └── test_main.py        ← 12 pytest tests
├── Dockerfile
├── requirements.txt
├── .flake8                 ← Linting config
└── README.md
```

---

## How to Set Up the CI/CD Pipeline

### Step 1 — Fork or clone this repo

```bash
git clone https://github.com/Ashok-1107/cicd-microservice.git
cd cicd-microservice
```

### Step 2 — Add Docker Hub secrets to GitHub

The pipeline needs your Docker Hub credentials to push the image.

1. Go to your GitHub repo → **Settings** → **Secrets and variables** → **Actions**
2. Click **"New repository secret"** and add:

| Secret Name | Value |
|---|---|
| `DOCKER_USERNAME` | `ashoksravan1107` |
| `DOCKER_PASSWORD` | Your Docker Hub password or access token |

> **Tip:** Use a Docker Hub Access Token instead of your password.
> Docker Hub → Account Settings → Security → New Access Token

### Step 3 — Trigger the pipeline

Push any change to `main`:

```bash
git add .
git commit -m "Trigger CI/CD pipeline"
git push origin main
```

### Step 4 — Watch it run

Go to your GitHub repo → **Actions** tab → click the latest workflow run.

You will see 5 jobs: Lint → Security → Test → Docker → Deploy — all green ✅

---

## Running Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run the API
uvicorn app.main:app --reload

# Run tests
pytest tests/ -v

# Run linter
flake8 app/ tests/
```

API available at: **http://localhost:8000**  
Swagger UI at: **http://localhost:8000/docs**

---

## Running with Docker

```bash
# Build
docker build -t cicd-microservice .

# Run
docker run -p 8000:8000 cicd-microservice
```

---

## CI/CD Pipeline Details

### Job 1 — Lint (flake8)
Checks code style and formatting. Fails the pipeline if code quality issues are found.

### Job 2 — Security Scan (pip-audit)
Scans all dependencies in `requirements.txt` for known CVEs and vulnerabilities.

### Job 3 — Tests (pytest)
Runs 12 integration tests covering all endpoints. Pipeline stops here if any test fails.

### Job 4 — Docker Build & Push
Builds the Docker image and pushes two tags to Docker Hub:
- `ashoksravan1107/cicd-microservice:latest`
- `ashoksravan1107/cicd-microservice:<git-sha>`

The SHA tag means every commit produces a unique, traceable image.

### Job 5 — Staging Deployment
Simulates a deployment to a staging environment with health checks.
In a real setup, this step would SSH into a server or run `kubectl apply`.

---

## Docker Hub Image

```
docker pull ashoksravan1107/cicd-microservice:latest
```

---

*Built by Ashok Sravan Gajjala*  
*Stack: Python 3.11 / FastAPI / Docker / GitHub Actions*  
*Date: June 2026*
