# 🧩 Code Snippet Manager (Flask + SQLAlchemy + Neon DB)

A simple yet powerful web application for saving, organizing, editing, and browsing code snippets.  
Built with **Flask**, **SQLAlchemy ORM**, and **Neon PostgreSQL**.

## 🚀 Features

- Save code snippets with title, language, and syntax-highlighted code
- Edit and delete snippets
- Filter by programming language
- Syntax highlighting using Prism.js / Highlight.js
- Responsive UI with Bootstrap
- PostgreSQL database powered by Neon
- Clipboard **Copy Code** button on snippet view
- Seed script to populate sample data

---

## 📦 Tech Stack

**Backend**
- Python 3.x  
- Flask  
- SQLAlchemy ORM  
- Neon PostgreSQL  
- python-dotenv  

**Frontend**
- Bootstrap 5  
- Prism.js (or Highlight.js) for syntax highlighting  

---

## 📁 Project Structure
```
project/
│
├── app.py # Flask app entry point
├── models.py # SQLAlchemy models
├── seed_snippets.py # Optional extra seeds
├── requirements.txt
├── .env
├── .gitignore
│
├── templates/ # Jinja2 templates
│ ├── base.html
│ ├── index.html
│ ├── add_snippet.html
│ ├── edit_snippet.html
│ └── snippet_detail.html
│
└── static/ # CSS, JS, assets
```