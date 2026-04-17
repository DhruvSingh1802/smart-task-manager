# 🚀 Smart Task Management System

## 📌 Overview

The **Smart Task Management System** is a full-stack web application designed to help users efficiently create, organize, and track tasks using priority-based logic and category grouping.

It demonstrates a **clean, modular architecture** with a Flask backend, React frontend, and relational database, along with automated testing and AI-assisted development.

---

## 🧱 Tech Stack

### 🔹 Backend

* Python
* Flask (Application Factory Pattern)
* SQLAlchemy (ORM)
* Marshmallow (Validation & Serialization)

### 🔹 Frontend

* React (Functional Components + Hooks)
* Tailwind CSS (Styling)

### 🔹 Database

* SQLite (Relational Database)
* In-memory SQLite for testing

### 🔹 Testing

* Pytest (25 test cases)
* pytest-html (report generation)

### 🔹 Tools & Libraries

* Uvicorn (ASGI server)
* dotenv (environment management)
* AI-assisted development (ChatGPT)

---

## 🏗️ Architecture

The system follows a **layered architecture**:

```
Frontend (React)
        ↓
REST API (Flask)
        ↓
Service Layer (Business Logic)
        ↓
Models (SQLAlchemy ORM)
        ↓
Database (SQLite)
```

### 🔹 Key Layers

| Layer    | Responsibility       |
| -------- | -------------------- |
| Routes   | Handle HTTP requests |
| Schemas  | Validate input data  |
| Services | Business logic       |
| Models   | Database structure   |
| Frontend | UI + API interaction |

---

## ✨ Features

### 📝 Task Management

* Create, update, delete tasks
* View all tasks
* Update task status (todo → in_progress → done)

### ⚡ Priority System

* Automatic priority calculation based on due date
* Manual override support
* Priority levels:

  * Low
  * Medium
  * High
  * Urgent

### 🗂️ Category Management

* Create categories
* Assign tasks to categories
* Delete categories (tasks handled safely)

### 🔍 Filtering

* Filter by:

  * Status
  * Priority
  * Category

### 📅 Due Date Handling

* ISO datetime support
* Validation to prevent past dates
* Timezone-aware handling

### 🎨 Frontend UI

* Responsive design
* Modal-based forms
* Clean dashboard layout
* Task grouping by status

---

## 🧪 Testing

### ✅ Test Coverage

* 25 automated test cases
* Covers:

  * API endpoints
  * Models
  * Priority logic
  * Validation

### ⚡ Key Feature

* Uses **in-memory SQLite database**
* Ensures:

  * Fast execution
  * No data persistence
  * Clean environment for each test

---

### ▶️ Run Tests

```bash
cd app/backend
pytest -v
```

---

### 📄 Generate Test Report

```bash
python -m pip install pytest-html
pytest --html=report.html
```

---

## 🤖 AI Usage

AI tools were actively used during development to:

* Debug backend and frontend issues
* Generate boilerplate code
* Improve architecture design
* Optimize validation logic
* Refactor UI components

### ⚠️ Important Note

All AI-generated code was:

* Manually reviewed
* Tested using pytest
* Integrated incrementally

---

## ⚠️ Challenges & Solutions

### 🔴 1. Datetime Timezone Issue

**Problem:**

* Mixing timezone-aware and naive datetime caused crashes

**Solution:**

* Standardized using:

```python
datetime.now(timezone.utc)
```

---

### 🔴 2. Frontend Rendering Issues

**Problem:**

* White screen due to incorrect imports and component structure

**Solution:**

* Fixed import paths
* Corrected component hierarchy

---

### 🔴 3. API Integration Errors

**Problem:**

* Backend URL undefined in frontend

**Solution:**

* Added fallback:

```javascript
const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "http://127.0.0.1:8001";
```

---

### 🔴 4. Missing Dependencies

**Problem:**

* pip not recognized in Windows

**Solution:**

```bash
python -m pip install <package>
```

---

## 📂 Project Structure

```
task-manager/
│
├── app/
│   ├── backend/
│   │   ├── app/
│   │   │   ├── routes/
│   │   │   ├── models/
│   │   │   ├── services/
│   │   │   ├── schemas/
│   │   │   └── config.py
│   │   ├── tests/
│   │   └── run.py
│
│   ├── frontend/
│   │   ├── src/
│   │   │   ├── components/
│   │   │   ├── api/
│   │   │   ├── utils/
│   │   │   ├── App.js
│   │   │   └── index.js
│
├── README.md
├── AI_GUIDE.md
└── WALKTHROUGH.md
```

---

## ▶️ Run Locally

### 🔹 Backend

```bash
cd app/backend
python -m uvicorn server:app --reload
```

---

### 🔹 Frontend

```bash
cd app/frontend
npm install
npm start
```

---

## 🔐 Design Decisions

* **Flask chosen** for lightweight and modular backend
* **Service Layer** used for separation of concerns
* **Marshmallow** for strict validation
* **React Hooks** for state management
* **Tailwind CSS** for fast UI development
* **SQLite** for simplicity and portability

---

## 🚀 Future Improvements

* 🔐 User authentication (JWT)
* 🧲 Drag & drop (Kanban board)
* 🌙 Dark mode
* 🔍 Search functionality
* 🐘 PostgreSQL migration
* 🔔 Notifications & reminders
* 🤖 AI-based task recommendations

---

## 💯 Conclusion

This project demonstrates:

* Clean full-stack architecture
* RESTful API design
* Strong validation & error handling
* Automated testing
* Real-world problem solving

It is designed to be **scalable, maintainable, and production-ready** with further enhancements.

---

## 👨‍💻 Author

Dhruv Singh

---

⭐ If you found this project useful, consider giving it a star!
