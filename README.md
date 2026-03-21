# 🎭 Meme Page Management System

A full-stack web application to **upload, organize, and browse memes** — categorized by **Year** and **Language**, with optimized titles. Supports both images and videos, automatically stored inside the `media/` folder.

---

## 🚀 Tech Stack

| Layer      | Technology                    |
|------------|-------------------------------|
| Backend    | Python 3.x, Django 4.x        |
| Frontend   | HTML5, CSS3, JavaScript (ES6) |
| Database   | SQLite (`db.sqlite3`)         |
| Storage    | Local `media/` folder         |

---

## ✨ Features

- 📤 Upload memes — images & videos
- 🖼️ Instant file preview before uploading (drag-and-drop)
- 📂 Files auto-sorted → `media/images/` or `media/videos/`
- 🗓️ Browse memes filtered by **Year**
- 🌐 Browse memes filtered by **Language**
- 🏷️ Optimized, searchable **Titles**
- 🔍 Search memes by title / year / language (`search.html`)
- 🗑️ Delete meme — removes DB record + physical file
- ⬇️ Download any meme directly
- 🛡️ File-type validation on both frontend (JS) and backend (Django)
- 🔧 Django Admin panel for full content management

---

## 📁 Supported File Types

### 🖼️ Images
| Extension | Format       |
|-----------|--------------|
| `.jpg`    | JPEG         |
| `.png`    | PNG          |
| `.gif`    | Animated GIF |

### 🎬 Videos
| Extension | Format     |
|-----------|------------|
| `.mp4`    | MPEG-4     |
| `.webm`   | WebM       |
| `.mov`    | QuickTime  |
| `.avi`    | AVI        |
| `.mkv`    | Matroska   |

---

## 🗂️ Project Structure

```
Meme-Page-Management/
│
├── manage.py                    # Django entry point
├── db.sqlite3                   # SQLite database (auto-created)
│
├── media/                       # All uploaded files stored here (auto-created)
│   ├── images/                  # jpg, png, gif uploads
│   └── videos/                  # mp4, webm, mov, avi, mkv uploads
│
├── Meme/                        # Django project configuration
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py              # MEDIA_ROOT, MEDIA_URL, INSTALLED_APPS
│   ├── urls.py                  # Project-level URLs + media serving
│   └── wsgi.py
│
└── app/                         # Main Django application
    ├── migrations/              # Database migrations
    ├── templates/               # HTML templates
    │   ├── index.html           # Homepage — meme gallery with filters
    │   └── search.html          # Search memes by title / year / language
    ├── __init__.py
    ├── admin.py                 # Meme model registered in Django Admin
    ├── apps.py
    ├── models.py                # Meme model + meme_upload_path() routing
    ├── tests.py
    ├── urls.py                  # App-level URL patterns
    └── views.py                 # upload, gallery, search, detail, delete
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/meme-page-management.git
cd meme-page-management
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin Access)

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000** in your browser.

---

## 📦 Requirements (`requirements.txt`)

```
Django>=4.2
Pillow>=10.0
```

> `Pillow` is required by Django for image field handling.

---

## 📂 How Upload → `media/` Folder Works

```
User picks / drops a file
        ↓
  JS frontend      →  client-side extension check + live preview
        ↓
  forms.py         →  server-side clean_file() validates extension
        ↓
  views.py         →  sets  file_type = 'image'  or  'video'
        ↓
  models.py        →  meme_upload_path() decides the sub-folder:
                         jpg / png / gif   →   media/images/<filename>
                         mp4 / webm / ...  →   media/videos/<filename>
        ↓
  meme.save()      →  Django writes the file to disk
        ↓
  meme.file.url    →  served as /media/images/<filename>
                                /media/videos/<filename>
```

---

## 🗃️ Database Model (`app/models.py`)

```python
class Meme(models.Model):
    title       = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    file        = models.FileField(upload_to=meme_upload_path)  # → media/images/ or media/videos/
    file_type   = models.CharField(max_length=10)               # 'image' or 'video'
    language    = models.CharField(max_length=100)              # e.g. English, Hindi, Telugu
    year        = models.IntegerField()                         # e.g. 2023, 2024
    uploaded_at = models.DateTimeField(auto_now_add=True)
```

---

## ⚙️ Media Configuration (`Meme/settings.py`)

```python
import os

# Uploaded files are stored inside the media/ folder at project root
MEDIA_URL  = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Max upload size — 50 MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 52428800
FILE_UPLOAD_MAX_MEMORY_SIZE = 52428800
```

```python
# Meme/urls.py — serve media files in development
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

> ⚠️ In **production**, configure **Nginx** or **Apache** to serve the `media/` folder directly.

---

## 🌐 URL Routes

| URL                         | Template        | Description                       |
|-----------------------------|-----------------|-----------------------------------|
| `/`                         | `index.html`    | Gallery — all memes with filters  |
| `/upload/`                  | —               | Upload a new meme                 |
| `/meme/<id>/`               | —               | Single meme detail view           |
| `/meme/<id>/delete/`        | —               | Delete meme + file                |
| `/search/`                  | `search.html`   | Search by title / year / language |
| `/?year=2024`               | `index.html`    | Filter gallery by year            |
| `/?language=Hindi`          | `index.html`    | Filter gallery by language        |
| `/admin/`                   | Django Admin    | Admin panel                       |

---

## 🔐 Django Admin Panel

Access at **http://127.0.0.1:8000/admin/**

Managed via `app/admin.py`:
- View, add, edit, delete memes
- Filter by year, language, file type
- Search by title or description
- See exact file path inside `media/`

---

## 🛡️ File Validation

Checked on **both** sides — browser and server:

```python
# app/models.py
ALLOWED_EXTENSIONS = ['mp4', 'webm', 'mov', 'avi', 'mkv', 'jpg', 'png', 'gif']
IMAGE_EXTENSIONS   = ['jpg', 'png', 'gif']
VIDEO_EXTENSIONS   = ['mp4', 'webm', 'mov', 'avi', 'mkv']
```

- Any file outside the allowed list is **rejected with a clear error**
- Backend validation is always enforced — bypassing JS doesn't help

---

## 🎯 Meme Categorization

Each uploaded meme has three category tags:

| Field        | Purpose                                         | Example             |
|--------------|-------------------------------------------------|---------------------|
| **Title**    | Searchable label optimized for discovery        | "Monday mood 2024"  |
| **Year**     | Year the meme is from or was uploaded           | `2023`, `2024`      |
| **Language** | Language of the meme content                    | `English`, `Telugu` |

`index.html` shows year and language filter links in a sidebar.  
`search.html` lets users search across title, year, and language at once.

---

## 🤝 Contributing

1. Fork the repository
2. Create your branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add some feature"`
4. Push: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 👨‍💻 Author

Made with ❤️ — star ⭐ the repo if you found it useful!
