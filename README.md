# 🎭 Meme Page Management System

A full-stack web application for organizing, uploading, and browsing memes — categorized by **year** and **language**, with optimized titles for easy discovery. Built with Django and vanilla HTML/CSS/JS.

---

## 🚀 Tech Stack

| Layer      | Technology              |
|------------|-------------------------|
| Backend    | Python , Django      |
| Frontend   | HTML5, CSS3, JavaScript |
| Database   | SQLite (Django default) |
| Media      | Images & Videos         |

---

## ✨ Features

- 📁 Upload and manage memes (images & videos)
- 🗓️ Browse memes filtered by **Year**
- 🌐 Filter memes by **Language**
- 🏷️ Optimized, searchable **Titles** for each meme
- 🎞️ Supports both image and video formats
- 🔍 Search memes by title, year, or language
- 🗂️ Clean categorized gallery view

---

## 📂 Supported File Types

### 🖼️ Images
| Extension | Format |
|-----------|--------|
| `.jpg`    | JPEG   |
| `.png`    | PNG    |
| `.gif`    | GIF (animated) |

### 🎬 Videos
| Extension | Format     |
|-----------|------------|
| `.mp4`    | MPEG-4     |
| `.webm`   | WebM       |
| `.mov`    | QuickTime  |
| `.avi`    | AVI        |
| `.mkv`    | Matroska   |

---






## 📦 Requirements (`requirements.txt`)

```
Django>=4.2
Pillow>=10.0
```

> `Pillow` is required for image handling in Django's `ImageField`.

---


---

## 🌐 URL Routes

| URL                          | Description                          |
|------------------------------|--------------------------------------|
| `/`                          | Home — meme gallery                  |
| `/upload/`                   | Upload a new meme                    |
| `/meme/<id>/`                | View a single meme                   |
| `/filter/?year=&language=`   | Filter memes by year and/or language |
| `/admin/`                    | Django admin panel                   |

---

## 🔐 Admin Panel

Access the Django admin at **http://127.0.0.1:8000/admin/**

Use it to:
- Add / edit / delete memes
- Manage languages and year categories
- Moderate uploaded content

---

## 📸 How Meme Categorization Works

Each meme is tagged with:

- **Title** — A meaningful, searchable label optimized for discovery
- **Year** — The year the meme originates from or was uploaded (e.g. `2021`, `2024`)
- **Language** — The language of the meme content (e.g. `English`, `Hindi`, `Telugu`, `Tamil`)

The gallery view lets users filter by any combination of year and language for fast browsing.

---

## 🛡️ File Validation

Only the following file types are accepted on upload:

```python
ALLOWED_EXTENSIONS = ['mp4', 'webm', 'mov', 'avi', 'mkv', 'jpg', 'png', 'gif']
```

Files outside this list are rejected with a validation error on the frontend and backend both.

---



## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 👨‍💻 Author

Made with ❤️ — feel free to star ⭐ the repo if you found it useful!
