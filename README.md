# OSINT Email Intelligence API

A secure, scalable, and production-style FastAPI backend that performs automated OSINT-based risk analysis on email addresses to detect phishing, fraud, and suspicious activity.

## Features

- **Automated OSINT Checks**: Format validation, disposable email detection, MX record verification, breach lookup (simulated), domain reputation, and suspicious pattern detection.
- **Risk Scoring Engine**: Aggregates signals and generates a detailed JSON verdict (Low, Medium, or High risk).
- **Security**: JWT-based authentication for rate-limited endpoints. Admin role-based access control (RBAC).
- **Async Architecture**: Fully async FastAPI application using SQLAlchemy 2.0 and `aiosqlite`.
- **Database & Auditing**: Logs requests, signals, and verdicts into a local SQLite database for administration.

## Installation

1. Create a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Start the server using Uvicorn:
   ```bash
   uvicorn main:app --reload
   ```

2. Open your browser and navigate to the OpenAPI documentation:
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## API Usage Flow

1. **Register a User**:
   Navigate to `/api/v1/auth/register` and create an account.
   *(Note: Registering with `admin@osint.local` will grant Admin privileges).*

2. **Login for Token**:
   Use the `/api/v1/auth/token` endpoint (or the "Authorize" button in Swagger UI) to login and receive your JWT token.

3. **Analyze an Email**:
   Send a POST request to `/api/v1/analyze/` with your Bearer Token:
   ```json
   {
     "email": "test@sharklasers.com"
   }
   ```
   **Response**:
   ```json
   {
     "email": "test@sharklasers.com",
     "risk_score": 80.0,
     "verdict": "HIGH_RISK",
     "signals": {
       "format_valid": true,
       "is_disposable": true,
       "has_mx_records": true,
       "domain_reputation": "good",
       "known_breaches": 0,
       "suspicious_patterns": false,
       "blacklisted": false
     }
   }
   ```

4. **Admin Analytics**:
   Log in as an Admin (e.g., `admin@osint.local`) and use the `/api/v1/admin/stats` and `/api/v1/admin/logs` endpoints to view global usage and aggregated statistics.
