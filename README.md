### Minimal Django Resume Site

Ultra-minimal Django project rendering a clean, print-friendly résumé. Optimized for minimal lines of code.

## Prerequisites
- Python 3.10+

## Setup & Run
```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver 0.0.0.0:8000
```
Open http://localhost:8000

## Structure (Essential files only)
```
project/
  settings.py        # Minimal config + RESUME_DATA
  urls.py            # Root routing
  wsgi.py            # WSGI entry point
  templates/base.html # Base layout
  static/css/styles.css # Minimal CSS
resume/
  views.py           # Single view function
  urls.py            # App routing
  templates/resume/resume.html # Resume template
manage.py            # Django CLI
requirements.txt     # Django==5.0.7
```

## Customize
Edit `RESUME_DATA` in `project/settings.py`. Keys: `name`, `title`, `location`, `email`, `phone`, `links`, `summary`, `skills`, `experience`, `education`, `projects`.

## Print/PDF
Browser Print → Save as PDF. CSS includes print optimizations.

## GitHub Deployment
```bash
# Initialize git repo
git init
git add .
git commit -m "Initial commit: Minimal Django resume site"

# Create GitHub repo at https://github.com/YOUR_USERNAME/resume-site
# Then push:
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/resume-site.git
git push -u origin main
```

## Optimizations Applied
- Removed admin, auth, sessions, messages apps
- Removed database config (no models)
- Removed password validators
- Removed all comments
- Minimized middleware stack
- Deleted unused files: admin.py, models.py, tests.py, apps.py, asgi.py
- Compressed templates and CSS
- Total: ~150 lines of code