# Bank Management System (JWT + MSSQL)

A full-stack bank system with:
- JWT Authentication
- Role-based access (Admin, Staff, Customer)
- Flask backend + MSSQL

---

## Setup Instructions

### 1. Install dependencies
pip install -r backend/requirements.txt

### 2. Install ODBC Driver for SQL Server

### 3. Setup Database
- Create DB: BankDB
- Run schema.sql

### 4. Create .env file in backend
DB_SERVER=localhost\SQLEXPRESS
DB_NAME=BankDB
SECRET=secret123

### 5. Run backend
cd backend
python app.py