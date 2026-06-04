# Online Voting Platform - Backend

This is the backend of the **Online Voting Platform** built with Django and Django REST Framework.  
It provides APIs for user authentication, candidate management, voting, and role-based access control.

---

## 🚀 Features
- User signup and login with JWT authentication
- Profile model with phone number and role (Admin / Voter)
- Candidate management (Admin only)
- Voting system (Voter only)
- Role-based dashboard support

---

## 🛠️ Tech Stack
- **Backend Framework:** Django, Django REST Framework
- **Authentication:** JWT (SimpleJWT)
- **Database:** SQLite (default, can be changed to PostgreSQL/MySQL)
- **Frontend:** React (separate project)

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/MKdir75/Voting-Platform-Backend.git
cd online-voting-platform-backend


2. Create virtual environment
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

3. Install dependencies
pip install -r requirements.txt

4. Run migrations
python manage.py makemigrations
python manage.py migrate

5. Create superuser
python manage.py createsuperuser

6. Run server
python manage.py runserver

🔑 API Endpoints
POST /api/signup/ → User signup
POST /api/token/ → Login (JWT token)
GET /api/candidates/ → List candidates
POST /api/vote/ → Cast vote

👥 Roles
Admin: Can manage candidates and view votes
Voter: Can cast votes

📌 Notes
Default database is SQLite (db.sqlite3).
Update .env file in frontend with backend API URL:
REACT_APP_API_URL=http://127.0.0.1:8000/api

