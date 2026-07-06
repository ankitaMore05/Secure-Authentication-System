# 🔐 Secure Authentication System (Flask + JWT)

Login, Registration, Password Encryption आणि JWT Authentication असलेला complete backend project.
Flask आणि Backend Development शिकण्यासाठी उत्तम प्रोजेक्ट — अनेक कंपन्या अशा प्रकारचे प्रोजेक्ट्स पसंत करतात.

## 🚀 Features

- ✅ User Registration (Username, Email, Password validation)
- ✅ Secure Password Hashing (PBKDF2-SHA256 via Werkzeug)
- ✅ JWT Authentication (Access + Refresh tokens)
- ✅ Protected Routes (`@jwt_required`)
- ✅ Input Validation (email format, strong password policy)
- ✅ SQLite Database (SQLAlchemy ORM) — production मध्ये PostgreSQL सहज switch करता येते
- ✅ CORS enabled (Frontend integration साठी)
- ✅ Clean, modular project structure (Blueprints वापरून)

## 📁 Project Structure

```
secure-auth-system/
├── app/
│   ├── __init__.py          # App factory
│   ├── models/
│   │   └── user.py          # User model + password hashing
│   ├── routes/
│   │   ├── auth_routes.py       # /register, /login, /refresh, /logout
│   │   └── protected_routes.py  # /profile, /dashboard
│   └── utils/
│       └── validators.py    # Email/password/username validation
├── instance/                # SQLite DB इथे तयार होते
├── config.py                 # App configuration
├── run.py                    # Entry point
├── requirements.txt
├── .env.example
└── .gitignore
```

## 🛠️ Setup Instructions

### 1. Repository Clone / Download करा
```bash
git clone <your-repo-url>
cd secure-auth-system
```

### 2. Virtual Environment तयार करा
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Dependencies Install करा
```bash
pip install -r requirements.txt
```

### 4. Environment Variables Setup करा
```bash
# .env.example ची copy करून .env बनवा
cp .env.example .env
```
मग `.env` फाईल उघडून `SECRET_KEY` आणि `JWT_SECRET_KEY` तुमच्या स्वतःच्या random strings ने बदला.

### 5. Application Run करा
```bash
python run.py
```
Server `http://localhost:5000` वर सुरू होईल.

## 📡 API Endpoints

### 1️⃣ Register — `POST /api/auth/register`
```json
{
  "username": "rahul123",
  "email": "rahul@example.com",
  "password": "Rahul@123"
}
```

### 2️⃣ Login — `POST /api/auth/login`
```json
{
  "username": "rahul123",
  "password": "Rahul@123"
}
```
Response मध्ये `access_token` आणि `refresh_token` मिळतो.

### 3️⃣ Profile (Protected) — `GET /api/profile`
Header मध्ये पाठवा:
```
Authorization: Bearer <access_token>
```

### 4️⃣ Dashboard (Protected) — `GET /api/dashboard`
Header: `Authorization: Bearer <access_token>`

### 5️⃣ Refresh Token — `POST /api/auth/refresh`
Header: `Authorization: Bearer <refresh_token>`

### 6️⃣ Logout — `POST /api/auth/logout`
Header: `Authorization: Bearer <access_token>`

## 🔒 Password Policy
- किमान 8 characters
- एक uppercase letter
- एक lowercase letter
- एक digit
- एक special character (!@#$% इ.)

## 🧪 Testing with Postman / cURL

```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test1","email":"test1@mail.com","password":"Test@1234"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"test1","password":"Test@1234"}'

# Protected route (token replace करा)
curl -X GET http://localhost:5000/api/profile \
  -H "Authorization: Bearer <your_access_token>"
```

## 📌 Resume/Portfolio साठी Highlights
हा project खालील skills दाखवतो:
- RESTful API design
- Password security best practices (hashing + salting)
- JWT-based stateless authentication
- Input validation आणि error handling
- Modular Flask architecture (Blueprints, App Factory pattern)

## 🔮 Future Improvements (Optional)
- Email verification (OTP/link)
- Password reset flow
- Role-based access control (Admin/User)
- Token blocklist with Redis for proper logout
- Rate limiting (Flask-Limiter) for brute-force protection

## 📄 License
Free to use for learning and portfolio purposes.
