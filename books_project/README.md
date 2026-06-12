# Books API

A Django REST Framework API for managing a book collection.

## Project Structure

```
books_project/
├── manage.py
├── requirements.txt
├── books_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── books/                        # Part 1: Django App
    ├── models.py                 # Part 2: Book model
    ├── serializers.py            # Part 3: BookSerializer
    ├── views.py                  # BookListView + BookDetailView
    ├── urls.py
    ├── admin.py
    └── migrations/
        └── 0001_initial.py
```

---

## API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/books/` | List all books |
| POST | `/api/books/` | Add a new book |
| GET | `/api/books/<id>/` | Retrieve one book |
| DELETE | `/api/books/<id>/` | Delete a book |

### POST /api/books/ — Request Body
```json
{
  "title": "The Pragmatic Programmer",
  "author": "David Thomas",
  "rating": 4.8,
  "is_featured": true
}
```

### Validation Rules
- `title` — cannot be blank
- `author` — cannot be blank
- `rating` — must be between 0.0 and 5.0

---

## Local Setup

```bash
git clone https://github.com/YOUR_USERNAME/books-api.git
cd books-api

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Visit: http://127.0.0.1:8000/api/books/

---

## PythonAnywhere Deployment

```bash
# In PythonAnywhere Bash console:
git clone https://github.com/YOUR_USERNAME/books-api.git
cd books-api
pip3.10 install --user django djangorestframework
python3.10 manage.py migrate
```

**WSGI file** (`/var/www/yourusername_pythonanywhere_com_wsgi.py`):
```python
import os, sys
path = '/home/YOUR_USERNAME/books-api'
if path not in sys.path:
    sys.path.insert(0, path)
os.environ['DJANGO_SETTINGS_MODULE'] = 'books_project.settings'
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Reload the web app → visit `https://YOUR_USERNAME.pythonanywhere.com/api/books/`
