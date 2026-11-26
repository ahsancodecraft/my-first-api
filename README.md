# FastAPI RESTful Backend Service

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.1.0-009688?style=flat-square&logo=fastapi&logoColor=white)
![OpenAPI](https://img.shields.io/badge/OpenAPI-3.1-6BA539?style=flat-square&logo=openapiinitiative&logoColor=white)
![Uvicorn](https://img.shields.io/badge/ASGI-Uvicorn-2C3E50?style=flat-square)

A lightweight, high-performance RESTful backend service built with **Python** and **FastAPI**. This repository demonstrates clean route structuring, strict type validation using **Pydantic**, path and query parameter handling, and auto-generated **OpenAPI 3.1 (Swagger UI)** documentation.

---

## Key Features

- **Asynchronous ASGI Architecture:** Powered by Uvicorn for fast, non-blocking HTTP request handling.
- **Type-Safe Routing:** Leverages Python type hints and Pydantic schemas (`HTTPValidationError`, `ValidationError`) for automatic request validation and structured error responses.
- **Path & Query Parameter Handling:** Clean separation between dynamic URL path parameters and query-string filtering endpoints.
- **Interactive API Docs:** Out-of-the-box OpenAPI 3.1 schema exposed via Swagger UI (`/docs`) and ReDoc (`/redoc`).

---

## Project Structure

```text
my-first-api/
├── assets/
│   └── swagger-ui.png       # Swagger UI preview screenshot
├── main.py                  # FastAPI application instance and route definitions
├── requirements.txt         # Pinned Python dependencies
├── .gitignore               # Ignored virtual environments and cache files
└── README.md                # Project documentation
```

---

## API Endpoints

| Method | Endpoint | Summary | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Read Root | Returns a JSON welcome message confirming the API service is active. |
| `GET` | `/hello/{name}` | Say Hello | Accepts a dynamic `name` (`string`) path parameter and returns a personalized JSON greeting. |
| `GET` | `/search` | Search Items | Handles query parameters to filter and return matching items. |

### Sample Requests & Responses

**1. Root Check (`GET /`)**
```json
{
  "message": "Welcome to my first FastAPI backend!"
}
```

**2. Path Parameter (`GET /hello/Ahsan`)**
```json
{
  "greeting": "Hello, Ahsan!",
  "status": "success"
}
```

---

## Interactive API Documentation (Swagger UI)

Once the server is running, full interactive documentation is available at `http://127.0.0.1:9000/docs`:

![FastAPI Swagger UI](assets/swagger-ui.png)

---

## Local Setup & Installation

1. **Clone the repository**
   ```bash
   git clone [https://github.com/ahsancodecraft/my-first-api.git](https://github.com/ahsancodecraft/my-first-api.git)
   cd my-first-api
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # Linux / macOS
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the development server**
   ```bash
   uvicorn main:app --reload --port 9000
   ```

5. **Explore the API**
   - **Base URL:** `http://127.0.0.1:9000`
   - **Swagger UI:** `http://127.0.0.1:9000/docs`
   - **OpenAPI Schema:** `http://127.0.0.1:9000/openapi.json`

---

## Author

**Muhammad Ahsan** — AI Backend Developer  
- GitHub: [@ahsancodecraft](https://github.com/ahsancodecraft)  
- LinkedIn: [Muhammad Ahsan](https://www.linkedin.com/in/muhammad-ahsan-4433031aa)