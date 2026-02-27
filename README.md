# 🔐 OSINT Email Intelligence API

A secure, scalable, and production-style FastAPI backend that performs automated OSINT-based risk analysis on email addresses to detect phishing, fraud, and suspicious activity.

This system replaces manual OSINT checks with an authenticated, programmatic, and high-performance API suitable for integration into modern security workflows.

---

## 📌 Problem Statement

Email remains the #1 attack vector for:

- Phishing
- Account takeover
- Social engineering
- Fraudulent registrations

Security teams often rely on multiple OSINT tools manually, which leads to:

- Context switching between tools
- No automation or API access
- Inconsistent validation and scoring
- Poor scalability
- No authentication or access control
- Blocking/synchronous architectures

Result:  
Developers and analysts **cannot easily integrate reliable email intelligence into applications**.

---

## 🎯 Proposed Solution

Build a **Secure OSINT Email Intelligence API** using **FastAPI** that:

- Accepts an email address
- Runs multiple OSINT checks
- Aggregates risk signals
- Generates a standardized risk score
- Returns a structured verdict
- Secures endpoints with JWT authentication
- Enforces rate limiting
- Uses async processing for high performance
- Provides OpenAPI auto documentation

---

## 🚀 Features

### Core
- Email risk analysis endpoint
- OSINT signal aggregation
- Risk scoring engine
- Structured JSON verdict

### Security
- JWT authentication
- Role-based access control (Admin/User)
- Password hashing (bcrypt)
- Rate limiting middleware

---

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

---

## 🏗 Architecture

Client → FastAPI → Validation → OSINT Services → Risk Engine → DB → Response

### Layers

- **routers/** → API endpoints
- **services/** → business logic
- **models/** → database
- **schemas/** → validation
- **core/** → security/config
- **middleware/** → rate limiting/logging

---

## 🧪 Risk Checks Performed

Examples:

- Email format validation
- Disposable email detection
- Domain reputation lookup
- MX record verification
- Known breach database match
- Suspicious pattern detection
- Blacklist checks

---

### 👨‍💻 Author
Built as a cybersecurity-focused backend engineering project demonstrating practical OSINT automation and secure API design.

### 📜 License
MIT License
