# CI/CD Pipeline — User Profile Microservice

This is a simple User Profile REST API built with FastAPI. The main focus here is the GitHub Actions pipeline. it automatically runs lint checks, tests, builds a Docker image, pushes it to Docker Hub, and simulates a staging deployment on every push to `main`.

I built this to get hands-on with CI/CD automation since most backend roles expect you to know how pipelines work, not just write the application code.

---

## What the pipeline does

Every time you push to `main`, GitHub Actions runs these 5 jobs in order:

```
Push to main
     │
     ├── 1. Lint          → flake8 checks code style
     ├── 2. Security Scan → pip-audit scans dependencies for CVEs
     ├── 3. Tests         → pytest runs 12 tests
     ├── 4. Docker Build  → builds image and pushes to Docker Hub
     └── 5. Deploy        → simulates staging deployment
```

If tests fail, Docker never builds. That's the whole point — bad code doesn't make it further down the pipeline.

---

## API endpoints

| Method | Endpoint | What it does |
|---|---|---|
| GET | `/` | Health check |
| POST | `/users` | Create a user |
| GET | `/users` | List all users |
| GET | `/users/{id}` | Get user by ID |
| PUT | `/users/{id}` | Update user |
| DELETE | `/users/{id}` | Delete user |

---

## Project structure

```
cicd-microservice/
├── .github/workflows/main.yml   ← the pipeline
├── app/main.py                  ← FastAPI app
├── tests/test_main.py           ← 12 tests
├── Dockerfile
├── requirements.txt
└── .flake8
```

---

## How to run this locally

```bash
pip install -r requirements.txt

# start the server
uvicorn app.main:app --reload

# run tests
pytest tests/ -v

# check linting
flake8 app/ tests/
```

API runs at `http://localhost:8000` — Swagger UI at `http://localhost:8000/docs`

---

## How to run with Docker

```bash
docker build -t cicd-microservice .
docker run -p 8000:8000 cicd-microservice
```

---

## Setting up the pipeline on your own fork

The pipeline pushes to Docker Hub, so it needs two GitHub secrets:

1. Go to repo → **Settings** → **Secrets and variables** → **Actions**
2. Add these:

| Secret | Value |
|---|---|
| `DOCKER_USERNAME` | your Docker Hub username |
| `DOCKER_PASSWORD` | Docker Hub access token (not your password) |

To get an access token: Docker Hub → Account Settings → Security → New Access Token

Once secrets are added, push anything to `main` and check the **Actions tab** — all 5 jobs should go green.

---

## Pipeline job notes

**Lint** — flake8 with max line length 100. Keeps the code readable.

**Security scan** — pip-audit checks every dependency in requirements.txt against known CVE databases. Good habit to have in any real project.

**Tests** — 12 pytest tests covering all endpoints including edge cases like 404s and invalid input.

**Docker** — builds and pushes two tags: `latest` and the git SHA. The SHA tag is useful because you can always trace exactly which commit produced which image.

**Deploy** — simulated for now. In a real setup this would be `kubectl apply` or an SSH deploy to a staging server.

---

## Docker Hub

```bash
docker pull ashoksravan1107/cicd-microservice:latest
```

---

*Ashok Sravan Gajjala — June 2026*
