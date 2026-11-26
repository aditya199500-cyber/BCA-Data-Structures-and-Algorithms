# Assignment 4 — Secure Connect and Communication Platform
**Student:** Aditya Shrivastava | **Roll No.:** 2501201003 | **BCA (AI & DS), K.R. Mangalam University**

Node.js, Express, MongoDB/Mongoose backend featuring bcrypt signup/login, JWT authentication, protected personal Notes CRUD, admin role-based access, EventEmitter activity logs and JWT-authenticated Socket.IO room chat.

## Run
1. Install Node.js and MongoDB.
2. In this folder run `npm install`.
3. Copy `.env.example` to `.env`; set a long random JWT_SECRET and MongoDB URI.
4. Run `npm start`; API is at http://localhost:5000.

## Endpoints
POST /api/auth/signup | POST /api/auth/login | GET /api/auth/me | POST /api/notes | GET /api/notes | GET/PUT/DELETE /api/notes/:id | GET /api/admin/users (admin) | GET /api/notes/all (admin).

Signup creates normal users only; admin role must be assigned securely in the database. Protected requests use `Authorization: Bearer TOKEN`.