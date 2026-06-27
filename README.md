# Rivyou Product Search API

## Overview

This project is a Django REST Framework backend for the Rivyou Product Search Platform. It provides secure JWT authentication and a relevance-ranked product search API. The search engine prioritizes actual product categories over marketing tags, ensuring users receive the most relevant results.

---

## Features

* JWT Authentication

  * User Registration
  * User Login
  * User Logout

* Product Search API

  * Three-tier relevance ranking
  * Category match (Highest Priority)
  * Tag match
  * Product name/description match
  * Case-insensitive search
  * Partial keyword matching
  * Category filtering
  * Result limiting

* Product APIs

  * Get Product by ID
  * Get Products by Category
  * Create Product (Admin Only)

* PostgreSQL database

* Swagger API Documentation

* CSV data import using Django Management Command

---

## Technology Stack

* Python
* Django
* Django REST Framework
* PostgreSQL
* JWT Authentication (SimpleJWT)
* drf-spectacular (Swagger)

---

## Project Structure

```
rivyou/
│
├── users/
├── products/
├── rivyou/
├── products_data.csv
├── manage.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```
git clone <repository-url>
cd rivyou
```

Create a virtual environment

```
python -m venv venv
```

Activate the environment

Windows

```
venv\Scripts\activate
```

Linux/macOS

```
source venv/bin/activate
```

Install dependencies

```
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

```
SECRET_KEY=your_secret_key
DEBUG=True

DB_NAME=rivyou_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

---

## Database Setup

Create the PostgreSQL database.

```
CREATE DATABASE rivyou_db;
```

Run migrations.

```
python manage.py makemigrations
python manage.py migrate
```

Load the product dataset.

```
python manage.py load_products --file products_data.csv
```

Create an admin user.

```
python manage.py createsuperuser
```

Run the server.

```
python manage.py runserver
```

---

## Swagger Documentation

```
http://127.0.0.1:8000/api/docs/
```

---

## API Endpoints

### Authentication

* POST `/api/auth/register/`
* POST `/api/auth/login/`
* POST `/api/auth/logout/`

### Products

* GET `/api/products/search/`
* GET `/api/products/<id>/`
* GET `/api/products/category/<category>/`
* POST `/api/products/`

---

## Search Ranking Logic

The search algorithm uses a three-tier relevance ranking.

### Tier 1

Products whose category matches the search query.

Example:

Search: `smartphone`

Returns:

* Smartphones

### Tier 2

Products whose tags match the search query.

Example:

* Chargers tagged with "smartphone"
* Back Covers tagged with "smartphone"

### Tier 3

Products whose name or description contains the search query.

Example:

Search:

`pro`

Returns products such as:

* iPhone 15 Pro

---

## Authentication

All protected endpoints require:

```
Authorization: Bearer <JWT_TOKEN>
```

---

## Author

Nithin Y M
