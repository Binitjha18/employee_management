# Employee Management System

A backend REST API application built using Django, Django REST Framework, and PostgreSQL. This project demonstrates CRUD operations, Django ORM, JWT authentication, and role-based authorization.

## Technology Stack

- **Language:** Python
- **Backend Framework:** Django
- **API Framework:** Django REST Framework
- **Database:** PostgreSQL
- **Authentication:** JWT (JSON Web Token)
- **ORM:** Django ORM
- **API Testing:** Postman

## 1. Planned Database Models (2)

### 1. Department
Stores department information.

**Fields:**
- `id` – Primary Key
- `name` – Department name
- `description` – Department description

### 2. Employee
Stores employee information.

**Fields:**
- `id` – Primary Key
- `name` – Employee name
- `email` – Employee email
- `phone` – Contact number
- `salary` – Employee salary
- `department` – ForeignKey relationship with Department

**Note:** Django's built-in User model will be used for user authentication.

## 2. Planned REST APIs (14)

### Authentication APIs (4)

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register user |
| POST | `/api/auth/login/` | User login |
| POST | `/api/auth/token/refresh/` | Refresh JWT token |
| GET | `/api/auth/profile/` | Get user profile |

### Department APIs (5)

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/departments/` | Create department |
| GET | `/api/departments/` | Get all departments |
| GET | `/api/departments/{id}/` | Get department details |
| PUT | `/api/departments/{id}/` | Update department |
| DELETE | `/api/departments/{id}/` | Delete department |

### Employee APIs (5)

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/employees/` | Create employee |
| GET | `/api/employees/` | Get all employees |
| GET | `/api/employees/{id}/` | Get employee details |
| PUT | `/api/employees/{id}/` | Update employee |
| DELETE | `/api/employees/{id}/` | Delete employee |

## 3. Key Features

- RESTful API development using Django REST Framework.
- PostgreSQL database integration.
- JWT-based authentication.
- Role-based authorization (Admin and Normal User).
- Django ORM for all database operations.
- One-to-Many relationship using ForeignKey.
- CRUD operations for Employees and Departments.
- API testing using Postman.

## 4. Database Operations

All database operations will be performed using **Django ORM** instead of writing manual SQL queries.

ORM concepts include:
- Create, Retrieve, Update, Delete.
- Filter and exclude.
- QuerySets.
- ForeignKey relationships.
- `select_related()` and `prefetch_related()`.
- Aggregate and annotate.

## 5. Project Objective

To develop a small backend application demonstrating Django fundamentals, database management, ORM operations, CRUD functionality, authentication, authorization, and REST API development.

## 6. Project Development Plan

1. Django project setup.
2. PostgreSQL database configuration.
3. Model creation and database migrations.
4. Serializers and CRUD API development.
5. JWT authentication implementation.
6. Role-based authorization and permissions.
7. API testing using Postman.

---

**Project Status:** In Development