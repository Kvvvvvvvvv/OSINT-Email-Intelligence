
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

## 🧠 Problem → Feature Mapping

| Problem | Solution Feature |
|--------|-----------------|
| Manual OSINT checks | Automated email analysis endpoint |
| Invalid/dirty inputs | Pydantic validation schemas |
| Blocking architecture | Async FastAPI |
| Unauthorized access | JWT authentication |
| API abuse | Rate limiting |
| No tracking | Background audit logging |
| No admin control | Admin analytics endpoints |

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

### Backend
- Async FastAPI architecture
- Pydantic validation
- SQL database logging
- Background tasks
- Modular service layer
- OpenAPI documentation

### Admin
- Request logs
- Usage analytics
- Risk statistics
- User management

---

## 🏗 Architecture

Client → FastAPI → Validation → OSINT Services → Risk Engine → DB → Response


### Layers

routers/
services/
models/
schemas/
core/
middleware/


Separation of concerns:
- Routers → API endpoints
- Services → business logic
- Models → database
- Schemas → validation
- Core → security/config
- Middleware → rate limiting/logging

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


👨‍💻 Author
Built as a cybersecurity-focused backend engineering project demonstrating practical OSINT automation and secure API design.

📜 License
MIT License

