#Productivity all backend (Flask API)

#Project description

This is a Flask-based RESTful API for a productivity application where users can create and manage personal notes. The application includes full authentication using JWT and ensures that each user can only access their own data.

#Features

-User Signup
-User Login (JWT Authentication)
-Check Logged-in User (/me)
-Create Notes
-View Notes (with pagination)
-Update Notes
-Delete Notes
-Protected Routes (users can only access their own data)


#Technologies

-Python
-Flask
-Flask-SQLAlchemy
-Flask-Migrate
-Flask-Bcrypt
-Flask-JWT-Extended
-SQLite


#Installation
1.Clone the repository
2.I created a virtual environment(venv)
3.Activate the virtual environment
4.Install dependencies


#Database Setup

1.Initialize migartions
2.Seed the database

#Run the Application
Server will run on:
http://127.0.0.1:5000

#Authentication
This API uses JWT authentication.
After login, include this header in requests:
Authorization: Bearer <your_token>


#API endpoints
1.Auth Routes
-Signup
~POST /signup

-Login
~POST /login

-Get Current User
~GET /me

#Notes Routes
-Get Notes (Paginated)
~GET /notes?page=1

-Create Note
~POST /notes

-Update Note
~PATCH /notes/<id>

-Delete Note
~DELETE /notes/<id>


#Pagination

-Default: 5 notes per page
~Example:

GET /notes?page=2



#Access Control

~All note routes are protected
~Users can only:
 View their own notes
 Update their own notes
 Delete their own notes


#Author

Priscillah Kamau
