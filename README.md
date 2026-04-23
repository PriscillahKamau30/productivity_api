# Productivity API

## Project Overview
- This is a Flask REST API for a productivity application
- It allows users to sign up, log in, and manage personal notes
- Each user can only access their own notes
- The application uses JWT authentication for security

## Features
- User signup  
- User login  
- Get current user  
- Create notes  
- View notes with pagination  
- Update notes  
- Delete notes  
- Protected routes (users can only access their own data)  

## Tech Stack
- Python  
- Flask  
- Flask SQLAlchemy  
- Flask Migrate  
- Flask Bcrypt  
- Flask JWT Extended  
- SQLite  

## Project Structure
- app.py contains the Flask application and routes  
- models.py contains database models  
- seed.py contains sample data for testing  
- config.py contains configuration settings  
- app.db is the SQLite database file  

## Database Models

### User
- id  
- username  
- password_hash  

### Note
- id  
- title  
- content  
- user_id  

## Setup Instructions
- Clone the repository  
- Create a virtual environment  
- Activate the virtual environment  
- Install dependencies:
  - pip install -r requirements.txt  

## Database Setup
- Set Flask app:
  - export FLASK_APP=app.py  

- Initialize migrations:
  - flask db init  
  - flask db migrate -m "initial"  
  - flask db upgrade  

- Seed the database:
  - python seed.py  

## Running the Application
- Start the server:
  - python app.py  

- The server will run on:
  - http://127.0.0.1:5000  

## API Endpoints

### Auth Routes
- POST /signup  
- POST /login  
- GET /me  

### Notes Routes
- GET /notes  
- POST /notes  
- PATCH /notes/<id>  
- DELETE /notes/<id>  

## Pagination
- Default is 5 notes per page  
- Example:
  - GET /notes?page=2  

## Access Control
- All note routes are protected  
- Users can only:
  - View their own notes  
  - Update their own notes  
  - Delete their own notes  

## Seeding Data
- Run:
  - python seed.py  

## Notes
- Ensure virtual environment is activated before running commands  
- Database is stored locally using SQLite  
- Use Postman or Thunder Client to test endpoints  

## Author
- Priscillah Kamau  