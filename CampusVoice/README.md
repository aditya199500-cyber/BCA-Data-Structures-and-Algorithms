# CampusVoice – Grievance Management System
MVP built with Express, MongoDB, React and Socket.IO.

Run backend: `cd backend && npm install`, copy `.env.example` to `.env`, configure MongoDB/JWT_SECRET, then `npm run dev`.
Run frontend: `cd frontend && npm install && npm run dev` (Vite: http://localhost:5173).

Features: complainant/officer/admin roles; bcrypt + JWT; grievance submission with category, priority and status history; category-based officer assignment; officer remarks/status updates; live Socket.IO notifications; admin aggregation reports.

Public signup creates complainants only. Promote officer/admin users in MongoDB and create Department records with category and officer ObjectId.