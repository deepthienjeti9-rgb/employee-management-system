# Employee Management System

A web-based Employee Management System built using Flask, HTML, CSS, SQLite, Docker, and Docker Compose.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- SQLite
- Docker
- Docker Compose

## Features

- Add employees
- View employee details
- Edit employee details
- Delete employees
- Store employee data using SQLite

## How to Run

### Using Docker Compose

```bash
docker compose up --build
The application will be available at:

http://localhost:5000

## Project Structure

employee-management-system/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── employees.db
├── README.md
├── templates/
│   ├── index.html
│   └── edit.html
└── static/
    ├── css/
    │   └── style.css
    └── js/


## Future Improvements

- Employee search functionality
- Employee authentication
- Salary management
- Employee dashboard
- Deployment to cloud