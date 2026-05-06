# 🚀 FastAPI Project Setup Guide

## 📌 Overview

This project uses **FastAPI**, a modern Python web framework built on top of:

* Starlette → handles web requests, routing, async
* Pydantic → validates and parses data

FastAPI combines both to give you a fast, clean API development experience.

---

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment (venv)

```bash
python -m venv venv
```

Activate it:

* **Linux/macOS**

```bash
source venv/bin/activate
```

* **Windows**

```bash
venv\Scripts\activate
```

### ❗ Why use venv?

Without it, all packages install globally → projects clash → versions break.

With venv:

* Each project has isolated dependencies
* No conflicts between projects
* Clean and reproducible setup

---

### 2️⃣ Install Dependencies

```bash
pip install fastapi uvicorn
```

---

### 3️⃣ Run the App

```bash
uvicorn src.main:app --reload --port 5000
```

### 🔍 Meaning of command:

| Part | Meaning |
|---|---|
| `uvicorn` | ASGI server |
| `src.main` | `main.py` inside `src` folder |
| `app` | FastAPI instance (`app = FastAPI()`) |
| `--reload` | Auto restart server on code change (development only) |

---

## ⚡ What is Uvicorn?

`uvicorn` is an **ASGI server** used to run FastAPI applications.

FastAPI itself does **not** directly run your API server.

Instead:

```text
Browser / Postman
        ↓
Uvicorn (ASGI Server)
        ↓
FastAPI Application
        ↓
Response Returned
```

Without Uvicorn:

```python
app = FastAPI()
```

is only a Python object.

It becomes accessible through browser/Postman only when an ASGI server runs it.

---

## 🌐 What is ASGI?

ASGI stands for:

```text
Asynchronous Server Gateway Interface
```

It is the modern Python standard for handling web applications asynchronously.

Older Python frameworks mainly used:

```text
WSGI
```

Examples:
* Flask → WSGI
* Old Django → WSGI

FastAPI uses:

```text
ASGI
```

because it supports:

* async/await
* WebSockets
* long-lived connections
* high concurrency
* modern async programming

---

## 🔄 Request Lifecycle

When request comes:

```text
Client Request
      ↓
Uvicorn receives HTTP request
      ↓
Passes request to FastAPI
      ↓
Starlette handles routing
      ↓
Pydantic validates data
      ↓
Your function executes
      ↓
Response returned through Uvicorn
```

---

## ⚡ Why FastAPI + Uvicorn is Fast

Uvicorn is built on high-performance components like:

* `uvloop`
* `httptools`

This gives:
* fast async execution
* efficient concurrency
* high request handling performance

---

## 🔍 WSGI vs ASGI

| Feature | WSGI | ASGI |
|---|---|---|
| Flask | ✅ | ❌ |
| FastAPI | ❌ | ✅ |
| Async Support | Limited | Native |
| WebSockets | ❌ | ✅ |
| High Concurrency | Lower | Higher |

---

### 🌐 Access URLs

* API → http://127.0.0.1:8000
* Docs → http://127.0.0.1:8000/docs

---

## 📦 Managing Dependencies Properly

### ✔ requirements.txt

Instead of installing packages manually every time, use:

```bash
pip freeze > requirements.txt
```

Example:

```txt
fastapi==0.110.0
uvicorn==0.29.0
pydantic==2.6.0
```

Install everything with:

```bash
pip install -r requirements.txt
```

---

### ❗ Why requirements.txt matters

Without it:

* Your teammate installs different versions → bugs appear
* Deployment may fail
* “Works on my machine” problem

With it:

* Same versions everywhere
* Reproducible builds
* Stable deployments

---

### 📌 Version Pinning (Important)

Bad:

```txt
fastapi
```

Good:

```txt
fastapi==0.110.0
```

Why?

* New updates can break your code
* Pinning locks working versions

---

## 🧠 Core Concepts Explained

### 🔹 Pydantic (Data Validation)

Used for request/response validation.

Example:

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
```

If request comes:

```json
{ "name": "John", "age": "25" }
```

Pydantic:

* Converts `"25"` → `25`
* Throws error if invalid data

👉 Prevents bad data from entering your system.

---

### 🔹 Starlette (Web Engine)

Handles:

* Routing (`/users`, `/items`)
* Requests & responses
* Middleware
* Async support

👉 FastAPI is built on top of Starlette.

---

### 🔹 FastAPI (Wrapper)

What it adds:

* Automatic API docs
* Dependency injection
* Clean syntax
* High performance

---

## 🔄 How Everything Works Together

Flow of a request:

1. Request hits FastAPI route
2. Starlette processes HTTP layer
3. Pydantic validates incoming data
4. Your function runs
5. Response returned

---

## ⚡ Key Takeaways

* Use **venv** → avoid dependency conflicts
* Use **requirements.txt** → reproducibility
* Use **version pinning** → stability
* FastAPI requires an **ASGI server** like Uvicorn
* Understand stack:

  * Uvicorn → ASGI server
  * Starlette → backend engine
  * Pydantic → validation
  * FastAPI → developer-friendly layer

---