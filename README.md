# Developer Portfolio

A production-ready personal developer portfolio built with Django, PostgreSQL, and Bootstrap 5.

## Features
*   **Projects Showcase:** Dynamic project management with images, descriptions, and technology tags.
*   **Experience & Education:** Manage timeline of professional experience and education.
*   **Skills & Certifications:** Highlight technical competencies and verified credentials.
*   **Resume Download:** Easily upload and serve resume PDFs.
*   **Contact Form:** Secure email forwarding via SMTP.
*   *(Optional)* **Blog:** Integrated blogging system for technical writing.

## Technology Stack
*   **Backend:** Python 3.12+, Django 5.x
*   **Database:** SQLite (Local) / PostgreSQL (Production)
*   **Styling:** Custom CSS + Bootstrap 5 (Grid/Layout)
*   **Deployment:** Render, Gunicorn, WhiteNoise

## Local Setup

### 1. Clone & Environment
```bash
git clone <your-repo-url>
cd Portfolio
python -m venv .venv
# Activate on Windows:
.\.venv\Scripts\activate
# Activate on macOS/Linux:
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Variables
Copy the example environment file and fill in your details:
```bash
cp .env.example .env
```

### 4. Database Setup & Migrations
By default, the project uses SQLite for local development. Run migrations to initialize it:
```bash
python manage.py migrate
```

### 5. Create Superuser
Create an admin account to manage your portfolio content:
```bash
python manage.py createsuperuser
```

### 6. Run Server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000` to see the site, and `http://127.0.0.1:8000/admin` to manage content.

## Render Deployment (Blueprint)
1.  Push the repository to GitHub (ensure `.env` and `db.sqlite3` are not committed; `.gitignore` already excludes them).
2.  In the Render Dashboard, click **New +** -> **Blueprint** and connect your GitHub repository.
3.  Render will read `render.yaml` and automatically configure the PostgreSQL database (`portfolio-db`), build command (`./build.sh`), and start command (`gunicorn config.wsgi:application -c gunicorn.conf.py`).
4.  Fill in the prompted **Environment Variables**:
    *   **Cloudinary:** `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET`
    *   **Gmail SMTP:** `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` (App Password), `CONTACT_EMAIL`
    *   **Initial Admin:** `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, `DJANGO_SUPERUSER_PASSWORD`
5.  Deploy! `build.sh` will automatically collect static files, apply PostgreSQL migrations, and create your initial superuser.

## Project Structure
*   `config/`: Main Django settings and URLs.
*   `core/`: Core pages (Home, About, Contact) and shared templates.
*   `projects/`: Projects app.
*   `experience/`: Experience and Education app.
*   `resume/`: Skills, Certifications, and Resume app.
*   `blog/`: Technical blog app.
*   `templates/`: Global HTML templates.
*   `static/`: Global CSS, JavaScript, and Images.
*   `media/`: User-uploaded content (projects, resumes).
