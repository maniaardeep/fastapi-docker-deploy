# 🚀 FastAPI Docker Deploy

A production-ready FastAPI application deployment template using Docker, Docker Compose, and GitHub Actions CI/CD.

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

---

## 📌 Project Overview

This project demonstrates how to:

- Build a FastAPI application
- Containerize with Docker
- Run services using Docker Compose
- Implement CI/CD using GitHub Actions
- Deploy production-ready APIs

---

## 🏗️ Architecture

![Architecture](https://raw.githubusercontent.com/danielcranney/readme-generator/main/public/icons/skills/docker-colored.svg)

```text
Developer
    │
    ▼
 GitHub Repo
    │
    ▼
 GitHub Actions
    │
    ▼
 Docker Build
    │
    ▼
 Docker Image
    │
    ▼
 FastAPI Container
```

---

## 📂 Project Structure

```text
fastapi-docker-deploy/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
│
└── .github/
    └── workflows/
        └── deploy.yml
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/fastapi-docker-deploy.git
cd fastapi-docker-deploy
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

---

## 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run FastAPI

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

## 🐳 Docker Build

Build Docker Image

```bash
docker build -t fastapi-app .
```

Run Container

```bash
docker run -p 8000:8000 fastapi-app
```

---

## 🐳 Docker Compose

```bash
docker-compose up --build
```

Stop Container

```bash
docker-compose down
```

---

## 🚀 GitHub Actions CI/CD

Workflow file:

```text
.github/workflows/deploy.yml
```

Automates:

- Code Checkout
- Dependency Installation
- Testing
- Docker Build
- Deployment

---

## 📊 API Documentation

FastAPI automatically generates:

### Swagger UI

```text
http://localhost:8000/docs
```

### ReDoc

```text
http://localhost:8000/redoc
```

---

## 🛠 Tech Stack

- FastAPI
- Python
- Docker
- Docker Compose
- GitHub Actions
- Uvicorn

---

## 🌟 Features

✅ FastAPI Backend

✅ Docker Containerization

✅ Docker Compose

✅ GitHub Actions CI/CD

✅ Production Ready Structure

✅ API Documentation

✅ Easy Deployment

---

## 👨‍💻 Author

Pradexa AI

Building AI, GenAI, RAG, FastAPI, and Cloud Projects.

---

## 📜 License

This project is licensed under the MIT License.
