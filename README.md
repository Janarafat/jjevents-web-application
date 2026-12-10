# J&J Events | Event Booking Web Application

## Project Overview

J&J Events is a full-stack web application designed to simplify event discovery and ticket booking. The platform allows users to browse concerts, theme parks, and sporting events through a user-friendly interface.

Developed as a collaborative academic project for CS314 – Web Application Development at the University of Prince Mugrin, Fall 2024.

## Key Features

- Event listings organized by category
- Event dates and pricing
- User registration and login
- Event booking interface
- Contact and inquiry forms
- Bootstrap-based user interface
- Django backend and database integration

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| HTML5 | Website structure |
| CSS3 | Styling and layout |
| JavaScript | Frontend interactivity |
| Bootstrap | Responsive interface components |

## Installation and Setup

### 1. Install Django

```bash
cd JJEvents-GitHub
pip install -r requirements.txt
```

### 2. Navigate to the project directory

Open the directory containing `manage.py`.

### 3. Apply database migrations

```bash
python manage.py migrate
```

### 4. Start the development server

```bash
python manage.py runserver
```

### 5. Access the application

Open `http://127.0.0.1:8000/` in your browser.

## Skills Demonstrated

- Full-stack web development
- Web application architecture
- User authentication
- Database management
- Form handling
- Frontend and backend integration
- Collaborative software development

## Project Contributors

- Jana Rafat Abdulhafeez
- Joud Serafi

Both contributors collaborated on frontend design, Django backend development, authentication, event booking, contact forms, and database management.

## Future Improvements

- Implement additional input validation
- Conduct web application vulnerability assessments
- Review authentication and session security
- Improve error handling
- Expand automated testing
- Configure secure production deployment

## Project Status

This application was developed for educational purposes. It is an academic prototype and has not undergone a formal security assessment or production-readiness review.

## Project Limitations

This is an academic development prototype, not a production-ready application. The original database and uploaded media are excluded for privacy. Sample event data must be recreated locally. The PHP contact functionality requires additional configuration, and the current repository has not been fully tested.
