# Django Blog Application

A modern blog application built with Django that focuses on clean UI, server-driven interactivity, and a proper authentication flow.  
The project avoids heavy frontend frameworks and instead uses HTMX for dynamic behavior while keeping the backend in full control.

---

## Features

### Authentication
- Login and signup functionality
- Home page accessible only to authenticated users
- Secure session-based authentication using Django
- Automatic redirection after login and logout

### Blog Feed
- Clean and minimal feed layout
- Posts displayed with author and timestamp
- Floating action button for creating new posts
- Protected access to all blog content

### Posts
- Create posts using a modal interface
- No page reloads when creating posts
- Server-side validation and persistence

### Likes
- Live like updates using HTMX
- Likes are managed on the server (client state is never trusted)

### Comments
- Add comments to posts
- View comments from different users
- Live updates without full page reloads

### Frontend
- Tailwind CSS for styling
- Custom login and signup pages
- No default Django form clutter
- Simple, clean, and modern design

---

## Tech Stack

- Backend: Django (Python)
- Frontend: Django Templates
- Styling: Tailwind CSS
- Interactivity: HTMX
- Database: SQLite (development)
- Authentication: Django built-in auth system

---

## Project Structure

```text
blogs/
├── blog/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py        # Posts, comments, likes
│   ├── urls.py
│   └── views.py
│
├── accounts/
│   ├── admin.py
│   ├── apps.py
│   ├── urls.py          # Login, logout, signup
│   └── views.py
│
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py          # Root URL configuration
│   └── wsgi.py
│
├── templates/
│   ├── accounts/
│   │   ├── login.html
│   │   └── signup.html
│   ├── partials/
│   │   ├── post_list.html
│   │   ├── like_button.html
│   │   ├── comments.html
│   │   └── create_post_modal.html
│   ├── base.html
│   └── home.html
│
├── static/
├── manage.py
└── README.md
```



---

## Authentication Flow

1. User accesses the root URL (/)
2. If not authenticated, the user is redirected to the login page
3. User can log in or sign up
4. On successful signup, user details are saved in the database and the user is logged in automatically
5. After successful authentication, the user is redirected to the blog home page
6. Only authenticated users can view or interact with blog content

---

## HTMX Usage

HTMX is used to handle:
- Modal rendering
- Creating posts without page reloads
- Live likes
- Live comments

This approach keeps the frontend lightweight and allows Django to remain the source of truth for all application state.

---

## Local Setup

1. Clone the repository

git clone https://github.com/utkmall/Blogpost.git  
cd Blogpost

2. Create and activate a virtual environment

python -m venv .venv  
source .venv/bin/activate

3. Install dependencies

pip install django

4. Run migrations

python manage.py migrate

5. Start the development server

python manage.py runserver

Access the application at:  
http://127.0.0.1:8000/

---

## Future Improvements

- Edit and delete posts with author-only permissions
- Prevent multiple likes per user
- User profile pages
- Dark mode
- Deployment to a production platform

---

## Author

Utkarshini A. Mall

---

## Notes

This project is intended as a learning-focused but production-style Django application, demonstrating clean architecture, secure authentication, and modern server-driven UI patterns.
