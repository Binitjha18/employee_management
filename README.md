# Employee Management System

A RESTful Employee Management System built using Python, Django REST Framework and PostgreSQL. It provides JWT authentication, role-based access control (RBAC), and CRUD operations for managing departments and employees.

## Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- Django ORM
- JWT Authentication (Simple JWT)
- Docker & Docker Compose

## Features

- User Registration and Login
- JWT Access and Refresh Token Authentication
- User Profile API
- Department CRUD Operations
- Employee CRUD Operations
- Role-Based Access Control (RBAC)
- Admin: Full CRUD permissions
- Normal User: Read-only permissions
- PostgreSQL Database Integration
- Dockerized Application Setup

## Project Structure

```text
employee_management/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── employees/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env
├── requirements.txt
├── manage.py
└── README.md
```

## Installation and Setup

### Prerequisites

Make sure the following tools are installed:

- Git
- Docker
- Docker Compose

### Step 1: Clone the Repository

```bash
git https://github.com/Binitjha18/employee_management
```

Navigate to the project directory:

```bash
cd employee_management
```

### Step 2: Configure Environment Variables

Create a `.env` file in the project root directory:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=employee_db
DB_USER=employee_user
DB_PASSWORD=your-database-password
DB_HOST=db
DB_PORT=5432
```

Use your own secret key and database password.

### Step 3: Build and Run the Application

Execute:

```bash
docker compose up --build -d
```

This command automatically:

- Builds the Django application image.
- Starts the PostgreSQL database.
- Creates the required Docker network and database volume.
- Waits for PostgreSQL to become healthy.
- Applies Django database migrations.
- Starts the Django application.

### Step 4: Create Admin User

```bash
docker compose exec web python manage.py createsuperuser
```

Follow the instructions to create your admin username, email and password.

### Step 5: Access the Application

| Service | URL |
|---|---|
| Django Application | http://localhost:8000/ |
| Django Admin Panel | http://localhost:8000/admin/ |

## API Endpoints

Base URL:

```text
http://localhost:8000
```

### Authentication APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register a new user |
| POST | `/api/auth/login/` | User login and JWT tokens |
| POST | `/api/auth/refresh/` | Refresh access token |
| GET | `/api/auth/profile/` | Get user profile |

### Department APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/departments/` | List departments |
| POST | `/api/departments/` | Create department |
| GET | `/api/departments/{id}/` | Retrieve department |
| PUT | `/api/departments/{id}/` | Update department |
| PATCH | `/api/departments/{id}/` | Partially update department |
| DELETE | `/api/departments/{id}/` | Delete department |

### Employee APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/employees/` | List employees |
| POST | `/api/employees/` | Create employee |
| GET | `/api/employees/{id}/` | Retrieve employee |
| PUT | `/api/employees/{id}/` | Update employee |
| PATCH | `/api/employees/{id}/` | Partially update employee |
| DELETE | `/api/employees/{id}/` | Delete employee |

## Authentication

The application uses JWT authentication.

For protected APIs, include the access token in the request header:

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Role-Based Access Control (RBAC)

| User Role | Permissions |
|---|---|
| Admin | Full CRUD access |
| Normal User | Read-only access |

Admin permissions are controlled using Django's `is_staff` property.

## Useful Docker Commands

Check running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f web
```

View database logs:

```bash
docker compose logs -f db
```

Stop the application:

```bash
docker compose down
```

Start the application again:

```bash
docker compose up -d
```

## Database Persistence

PostgreSQL data is stored in a Docker named volume.

Stopping containers with `docker compose down` does not delete the database data.

**Note:** Avoid `docker compose down -v` unless you intentionally want to delete the database volume and its data.

## Author

**Binit Kumar Jha**